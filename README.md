# Unified Gateway

White-labeled OpenAI-compatible gateway. One port, one key, many providers.

BY: @S5BB5
Channel: @ABYWQ

## Layout

- `core/` gateway server, registry, rotation, keys, sanitize, watermark
- `engine/` provider engine (providers visible, client names removed)
- `providers/` provider modules (re-exported from engine)
- `build/` reproducible build, SHA256, SBOM, optional Cython
- `preflight.py` verifies tor, chrome, node, venv
- `clients.conf.bin` encrypted client config (distributed separately, never in repo)

## Preflight

```
python preflight.py
```

## Run

```
UNIFIEDKEY=... GATEKEY=... /path/venv/bin/python core/server.py
```

## Verify

```
sha256sum -c SHA256SUMS
```

## License

Functional Source License (FSL). See LICENSE.