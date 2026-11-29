#!/bin/bash
# run.sh - Run Unified Gateway from source (no binary needed)

set -euo pipefail

echo "🐍 Unified Gateway - Source Runner"
echo "=================================="

# Check Python
if ! command -v python3 >/dev/null; then
    echo "❌ Python 3.12+ required"
    exit 1
fi

PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
if [[ $(echo "$PYTHON_VERSION < 3.10" | bc -l) -eq 1 ]]; then
    echo "❌ Python 3.10+ required (found $PYTHON_VERSION)"
    exit 1
fi

echo "✅ Python $PYTHON_VERSION found"

# Setup venv
if [[ ! -d "venv" ]]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

echo "📦 Installing dependencies..."
./venv/bin/pip install --upgrade pip setuptools wheel -q
./venv/bin/pip install -r requirements.txt -q

# Install system dependencies
echo "🔧 Checking system dependencies..."
if command -v apt-get >/dev/null; then
    sudo apt-get update -qq && sudo apt-get install -y -qq tor chromium-browser 2>/dev/null || true
fi

# Start Tor
sudo systemctl start tor 2>/dev/null || service tor start 2>/dev/null || true

# Run
echo ""
echo "🚀 Starting Unified Gateway from source..."
echo "   Press Ctrl+C to stop"
echo ""

./venv/bin/python -m core.server