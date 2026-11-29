# Unified Gateway

White-labeled OpenAI-compatible gateway. One port, one key, many providers.

BY: @S5BB5
Channel: @ABYWQ

## Layout

- `core/` gateway server, registry, backends, rotation, keys, sanitize, watermark
- `engine/` provider engine (providers visible)
- `providers/` provider modules (re-exported from engine)
- `build/` fingerprint + reproducible build (PyInstaller)
- `dist/unifiedgateway` the binary that runs (code not readable)
- `SOURCEHASH` published source fingerprint
- `verify.py` proves the binary matches this source
- `preflight.py` checks tor, chrome, node, venv and offers to install

## Preflight

```
python preflight.py
```

## Setup wizard

On first run the binary shows a setup wizard: it lists missing optional
components (Tor, Chrome, Node) with download and installed sizes, and asks
`Install all (a) / choose one by one (c) / skip (s)`. Choosing `a` shows the
total download size before installing. Re-run it anytime with:

```
./dist/unifiedgateway --setup
```

## Build (reproducible)

```
venv/bin/python build/build.py
```

Produces `dist/unifiedgateway` and embeds the source fingerprint.

## Verify (clear and standard)

Anyone can confirm the running binary is built from this exact source:

```
venv/bin/python verify.py
```

It prints the source fingerprint, the published `SOURCEHASH`, the fingerprint
embedded in the binary, and the binary sha256, then prints `OK source matches`.
A mismatch prints `FAIL` and exits non-zero. The method is a reproducible build:
same source always yields the same fingerprint, so the binary cannot come from
different source.

## Verify

```
sha256sum -c SHA256SUMS
```

## License

Functional Source License (FSL). See LICENSE.