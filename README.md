# Unified Gateway

White-labeled OpenAI-compatible gateway. One port, one key, many providers.

BY: @S5BB5
Channel: @ABYWQ

## Layout

- `core/` gateway server, registry, backends, rotation, keys, sanitize, watermark
- `engine/` provider engine (providers visible)
- `providers/` provider modules (re-exported from engine)
- `build/` SHA256, SBOM
- `preflight.py` checks tor, chrome, node, venv and offers to install

## Preflight

```
python preflight.py
```

## Run

```
GATEKEY=... /path/venv/bin/python core/server.py
```

## Verify

```
sha256sum -c SHA256SUMS
```

## License

Functional Source License (FSL). See LICENSE.