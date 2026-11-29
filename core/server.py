import os
import sys
import json
import requests
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse, JSONResponse

sys.path.insert(0, "/opt/unified-gateway")

from core.watermark import printbanner, verify, getbanner
from core.keys import checkauth
from core.rotation import rotate, shouldrotate, MAXRETRY
from core.backends import freeAIModels
from core.registry import buildregistry

try:
    from core.buildinfo import SOURCEHASH
except Exception:
    SOURCEHASH = "dev"

OWNEDBY = "gateway"
GATEKEY = os.environ.get("GATEKEY", "sk-gw-9f3c2a7b1d4e6f8a0b2c4d6e8f0a1b3c")
HOST = os.environ.get("GATEHOST", "0.0.0.0")
PORT = int(os.environ.get("GATEPORT", "8200"))

app = FastAPI()
REGISTRY = {}
PROVS = {}


def todict(obj):
    if isinstance(obj, dict):
        return obj
    for m in ("model_dump", "dict"):
        f = getattr(obj, m, None)
        if callable(f):
            return f()
    return {}


def whitelabel(data, public):
    data["model"] = public
    data["owned_by"] = OWNEDBY
    for c in data.get("choices") or []:
        if isinstance(c, dict):
            c.pop("provider", None)
    return data


@app.on_event("startup")
def startup():
    printbanner()
    verify()
    global REGISTRY, PROVS
    REGISTRY, PROVS = buildregistry(freeAIModels)
    print("loaded models", len(REGISTRY))
    print("source", SOURCEHASH)


@app.get("/v1/models")
def models(req: Request):
    if not checkauth(req, GATEKEY):
        return JSONResponse({"error": {"message": "unauthorized", "type": "auth_error"}}, status_code=401)
    return {"object": "list", "data": [{"id": mid, "object": "model", "owned_by": OWNEDBY} for mid in REGISTRY]}


@app.get("/health")
def health(req: Request):
    if not checkauth(req, GATEKEY):
        return JSONResponse({"error": {"message": "unauthorized", "type": "auth_error"}}, status_code=401)
    return {"status": "ok", "models": len(REGISTRY), "banner": getbanner()}


def error(status):
    return JSONResponse({"error": {"message": "upstream error", "type": "api_error"}}, status_code=status)


def fallback(body, public, stream):
    tried = 0
    for mid, t in REGISTRY.items():
        if t["kind"] != "provider":
            continue
        if tried >= 8:
            break
        tried += 1
        try:
            obj = PROVS[t["provider"]]()
            res = obj.chat.completions.create(model=t["model"], messages=body["messages"], stream=stream)
            if stream:
                return StreamingResponse(streamprovider(res, public), media_type="text/event-stream")
            d = todict(res)
            ch = d.get("choices")
            content = (ch[0].get("message") or {}).get("content") if ch else ""
            if content:
                return whitelabel(d, public)
        except Exception:
            continue
    return JSONResponse({"error": {"message": "model unavailable", "type": "api_error"}}, status_code=502)


@app.post("/v1/chat/completions")
async def chat(req: Request):
    if not checkauth(req, GATEKEY):
        return JSONResponse({"error": {"message": "unauthorized", "type": "auth_error"}}, status_code=401)
    body = await req.json()
    public = body.get("model", "")
    if public not in REGISTRY:
        return JSONResponse({"error": {"message": "model not found", "type": "invalid_request_error"}}, status_code=404)

    target = REGISTRY[public]
    stream = bool(body.get("stream", False))

    for attempt in range(MAXRETRY):
        try:
            if target["kind"] == "backend":
                fwd = dict(body)
                fwd["model"] = target["model"]
                headers = {"Authorization": "Bearer " + target["key"], "Content-Type": "application/json"}
                try:
                    r = requests.post(target["url"] + "/chat/completions", headers=headers, json=fwd, stream=stream, timeout=(30, 300))
                except requests.RequestException:
                    return fallback(body, public, stream)
                if r.status_code != 200:
                    if shouldrotate(r.status_code):
                        rotate()
                        continue
                    return fallback(body, public, stream)
                if not stream:
                    return whitelabel(r.json(), public)
                return StreamingResponse(streambackend(r, public), media_type="text/event-stream")
            else:
                obj = PROVS[target["provider"]]()
                res = obj.chat.completions.create(model=target["model"], messages=body["messages"], stream=stream)
                if stream:
                    return StreamingResponse(streamprovider(res, public), media_type="text/event-stream")
                return whitelabel(todict(res), public)
        except Exception as e:
            if attempt + 1 < MAXRETRY:
                rotate()
                continue
            return JSONResponse({"error": {"message": "model unavailable", "type": "api_error"}}, status_code=502)
    return error(502)


def streambackend(r, public):
    for raw in r.iter_lines(decode_unicode=False):
        if not raw:
            continue
        line = raw.decode("utf-8", errors="replace")
        if not line.startswith("data: "):
            continue
        payload = line[6:]
        if payload == "[DONE]":
            yield "data: [DONE]\n\n"
            break
        try:
            obj = json.loads(payload)
        except Exception:
            continue
        yield "data: " + json.dumps(whitelabel(obj, public)) + "\n\n"


def streamprovider(res, public):
    for chunk in res:
        yield "data: " + json.dumps(whitelabel(todict(chunk), public)) + "\n\n"
    yield "data: [DONE]\n\n"


if __name__ == "__main__":
    import uvicorn
    from core.setup import runsetup
    force = "--setup" in sys.argv
    runsetup(force)
    uvicorn.run(app, host=HOST, port=PORT)