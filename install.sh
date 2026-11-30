#!/bin/bash
# install.sh - One-command binary installer for Unified Gateway

set -euo pipefail

REPO="AzalMH/freeAIModels"
BINARY_NAME="unifiedgateway"
INSTALL_DIR="${INSTALL_DIR:-/usr/local/bin}"
GITHUB_API="https://api.github.com/repos/${REPO}"

echo "🚀 Unified Gateway - Binary Installer"
echo "====================================="

# Detect architecture
ARCH=$(uname -m)
case $ARCH in
    x86_64) ARCH="amd64" ;;
    aarch64|arm64) ARCH="arm64" ;;
    *) echo "❌ Unsupported architecture: $ARCH"; exit 1 ;;
esac

# Get latest release
echo "🔍 Fetching latest release..."
RELEASE_INFO=$(curl -sf "https://api.github.com/repos/AzalMH/freeAIModels/releases/latest")
if [[ -z "$RELEASE_INFO" ]]; then
    echo "❌ Failed to fetch release info"
    exit 1
fi

# Find asset
ASSET_URL=$(echo "$RELEASE_INFO" | grep -o '"browser_download_url": *"[^"]*unifiedgateway"' | cut -d'"' -f4)
if [[ -z "$ASSET_URL" ]]; then
    echo "❌ Binary not found in latest release"
    exit 1
fi

echo "📥 Downloading binary..."
curl -sL -o "/tmp/${BINARY_NAME}" "$ASSET_URL"
chmod +x "/tmp/${BINARY_NAME}"

# Verify binary works
echo "🧪 Verifying binary..."
if [[ ! -s "/tmp/${BINARY_NAME}" || ! -x "/tmp/${BINARY_NAME}" ]]; then
    echo "❌ Binary verification failed"
    exit 1
fi

# Install
echo "📦 Installing to ${INSTALL_DIR}..."
sudo install -m 755 "/tmp/${BINARY_NAME}" "${INSTALL_DIR}/${BINARY_NAME}"

# Install dependencies (Tor + Chrome)
echo "🔧 Installing dependencies (Tor + Chromium)..."
if command -v apt-get >/dev/null; then
    sudo apt-get update -qq && sudo apt-get install -y -qq tor chromium-browser
elif command -v dnf >/dev/null; then
    sudo dnf install -y tor chromium
elif command -v pacman >/dev/null; then
    sudo pacman -S --noconfirm tor chromium
else
    echo "⚠️  Please install Tor and Chromium manually for your distro"
fi

# Start Tor
sudo systemctl enable --now tor 2>/dev/null || service tor start

# Create systemd service (optional, only when interactive)
if [[ -t 0 ]]; then
    read -p "Create systemd service for auto-start? [y/N] " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        sudo tee /etc/systemd/system/unified-gateway.service >/dev/null <<EOF
[Unit]
Description=Unified Gateway
After=network.target tor.service

[Service]
Type=simple
Environment=GATEKEY=${GATEKEY:-changeme}
Environment=GATEHOST=0.0.0.0
Environment=GATEPORT=8200
ExecStart=/usr/local/bin/unifiedgateway
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF
        sudo systemctl daemon-reload
        sudo systemctl enable --now unified-gateway
        echo "✅ Systemd service created and started"
    fi
fi

echo ""
echo "✅ Installation complete!"
echo ""
echo "🚀 Usage:"
echo "  unifiedgateway          # Run in foreground"
echo "  systemctl start unified-gateway  # If service created"
echo ""
echo "🧪 Test:"
echo "  curl -H \"Authorization: Bearer your-key\" http://localhost:8200/v1/models"
echo ""
echo "📖 Docs: https://github.com/AzalMH/freeAIModels"