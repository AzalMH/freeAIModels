import sys

WORKING = [
    "TypliAI",
    "Gemini",
    "GptFree",
    "WiseCat",
    "Toolbaz",
    "NoteGPT",
    "Netwrck",
    "Liquid",
    "K2Think",
    "ChatJimmy",
    "ChatBotChatApp",
    "AskMeAI",
    "AkashGPT",
    "IBM",
]


def loadproviders():
    sys.path.insert(0, "/opt/unified-gateway")
    from engine.server.providers import initialize_provider_map
    from engine.server.config import AppConfig
    initialize_provider_map()
    out = {}
    for name, obj in AppConfig.provider_map.items():
        if "/" in name:
            continue
        if obj.__name__ in WORKING:
            out[obj.__name__] = obj
    return out


def buildregistry(clients):
    reg = {}
    backends = {}
    for cname, cfg in clients.items():
        backends[cname] = {"url": cfg["url"], "key": cfg["key"]}
        for mid, up in cfg["models"].items():
            reg[mid] = {"kind": "backend", "backend": cname, "model": up}

    provs = loadproviders()
    idx = 0
    for cls, obj in provs.items():
        inst = obj()
        models = inst.models.list()
        if not models:
            models = [cls]
        for m in models:
            idx += 1
            reg["modelset" + str(idx)] = {"kind": "provider", "provider": cls, "model": m}
    return reg, backends, provs