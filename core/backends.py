BACKENDS = {
    "Aurora": {
        "url": "http://127.0.0.1:8185/v1",
        "key": "5e6071f8c1a1ab33e6121057454885d7d4e19fd4f3194525",
        "models": {
            "GPT-6": "chatgpt-gpt5",
            "GPT-6-mini": "chatgpt-gpt5-mini",
        },
    },
    "Nimbus": {
        "url": "http://127.0.0.1:28180/v1",
        "key": "freeflow",
        "models": {
            "Nemotron-3-Ultra": "nvidia/nemotron-3-ultra-550b-a55b:free",
            "Nemotron-3.5-Lightning": "nvidia/nemotron-3.5-lightning:free",
            "models-free": "kilo-auto/free",
        },
    },
    "Cascade": {
        "url": "http://127.0.0.1:8183/v1",
        "key": "374c4dca660eb206fdb76047da83b4756b092ee24888d54b",
        "models": {
            "models-deepseek": "deepseek-chat",
        },
    },
}