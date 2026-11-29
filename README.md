# Unified Gateway

> **Unified OpenAI-compatible gateway with 66 models (4 backends + 40 free providers + 22 TypliAI models).**

[![Release](https://img.shields.io/github/v/release/AzalMH/freeAIModels?include_prereleases)](https://github.com/AzalMH/freeAIModels/releases)
[![SHA256](https://img.shields.io/badge/SHA256-verified-green)](SHA256SUMS)
[![License](https://img.shields.io/badge/License-PolyForm--Strict--1.0.0-blue)](LICENSE)

---

## 🚀 Two Ways to Run

| Mode | For | Command | Requirements |
|------|-----|---------|--------------|
| **📦 Binary (Recommended)** | Quick install, no build, no deps | `curl -sSL .../install.sh \| bash` | None (self-contained) |
| **🐍 Source** | Developers, customization | `./run.sh` | Python 3.10+, Tor, Chromium |

---

## 📦 Option 1: Binary Install (One Command)

```bash
# One-liner install (downloads binary, installs deps, optional systemd)
curl -sSL https://raw.githubusercontent.com/AzalMH/freeAIModels/main/install.sh | bash
```

**What it does:**
- Downloads latest `unifiedgateway` binary (37MB) from GitHub Releases
- Installs to `/usr/local/bin/unifiedgateway`
- Installs Tor + Chromium automatically
- Optionally creates systemd service for auto-start

**After install:**
```bash
# Run in foreground
unifiedgateway

# Or as service (if created)
sudo systemctl start unified-gateway

# Test
curl -H "Authorization: Bearer your-key" http://localhost:8200/v1/models
```

---

## 🐍 Option 2: Run from Source

```bash
git clone https://github.com/AzalMH/freeAIModels
cd freeAIModels
chmod +x run.sh
./run.sh
```

**What it does:**
- Creates Python venv
- Installs Python dependencies from `requirements.txt`
- Starts Tor
- Runs gateway from source via `./venv/bin/python -m core.server`

**Requirements:**
- Python 3.10+
- Tor (`sudo apt install tor`)
- Chromium (`sudo apt install chromium-browser`)

---

## 🔐 Verify Binary Integrity

```bash
# Download verification script
curl -sSL https://raw.githubusercontent.com/AzalMH/freeAIModels/main/verify.sh -o verify.sh
chmod +x verify.sh

# Verify with hash from release
./verify.sh unifiedgateway EXPECTED_SHA256_FROM_RELEASE
```

---

## 📊 Models Available (66 Total)

| Category | Count | Examples |
|----------|-------|----------|
| **Backends** | 4 | GPT-6, GPT-6-mini, Nemotron-3-Ultra, Nemotron-3.5-Lightning |
| **Free Providers** | 40 | Gemini, GptFree, Toolbaz, IBM, Netwrck, ChatJimmy, K2Think, WiseCat, Netwrck, NoteGPT |
| **TypliAI** | 22 | GPT-4o-mini, GPT-5.4-pro, Gemini, Claude, Deepseek, Qwen, Kimi, Nemotron |
| **Total** | **66** | |

---

## 🔧 Configuration

| Env Var | Default | Description |
|---------|---------|-------------|
| `GATEKEY` | `sk-gw-...` | API key for gateway |
| `GATEHOST` | `0.0.0.0` | Bind host |
| `GATEPORT` | `8200` | Port |

```bash
export GATEKEY=my-secret-key
export GATEPORT=8200
unifiedgateway
```

---

## 🔐 Verify Binary Integrity

```bash
# Download verification script
curl -sSL https://raw.githubusercontent.com/AzalMH/freeAIModels/main/verify.sh -o verify.sh
chmod +x verify.sh

# Verify with hash from release
./verify.sh unifiedgateway EXPECTED_SHA256_FROM_RELEASE
```

---

## 🔐 Reproducible Build

Build from source and get identical binary:

```bash
git clone https://github.com/AzalMH/freeAIModels
cd freeAIModels
git checkout v1.0.0  # specific tag

python3 -m venv venv
./venv/bin/pip install -r requirements.txt
./venv/bin/pip install pyinstaller
./venv/bin/pyinstaller unifiedgateway.spec --noconfirm --clean

# Verify
sha256sum dist/unifiedgateway
# Must match SHA256SUMS from release
```

---

## 📁 Project Structure

```
.
├── core/                    # Gateway server, registry, rotation, keys
├── freeAIModels/            # Provider engine (renamed from engine)
│   ├── llm/                 # 14 working providers + TypliAI
│   ├── browser_requests/    # HTTP client with Tor support
│   └── server/              # Provider initialization
├── build/                   # Build scripts (fingerprint, etc.)
├── hooks/                   # PyInstaller hooks
├── install.sh               # Binary installer
├── run.sh                   # Source runner
├── verify.sh                # Binary verification
├── requirements.txt         # Python deps for source mode
├── unifiedgateway.spec      # PyInstaller spec
└── LICENSE                  # PolyForm Strict 1.0.0
```

---

## 📜 License

**PolyForm Strict License 1.0.0** - See [LICENSE](LICENSE)

---

## 🤝 Contributing

1. Fork the repo
2. Create feature branch
3. Submit PR

---

## 📞 Support

- Issues: [GitHub Issues](https://github.com/AzalMH/freeAIModels/issues)
- Developer: [@S5BB5](https://t.me/S5BB5)
- Channel: [@ABYWQ](https://t.me/ABYWQ)

---

**Built with ❤️ for open AI access**