import os
import sys
import json
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    pkgs = ["fastapi", "uvicorn", "primp", "curl_cffi", "cryptography", "litprinter", "requests"]
    data = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.4",
        "components": [{"type": "library", "name": p} for p in pkgs],
        "metadata": {
            "tools": [{"vendor": "S5BB5", "name": "unifiedgateway", "version": "1.0"}],
            "hashes": {},
        },
    }
    for name in ("core/server.py", "core/registry.py", "core/watermark.py"):
        p = os.path.join(ROOT, name)
        if os.path.exists(p):
            data["metadata"]["hashes"][name] = sha(p)
    out = os.path.join(ROOT, "SBOM.spdx")
    open(out, "w").write(json.dumps(data, indent=2))
    print("wrote", out)


if __name__ == "__main__":
    main()