#!/bin/bash
# verify.sh - التحقق من سلامة الثنائي

set -euo pipefail

BINARY="${1:-unifiedgateway}"
EXPECTED_HASH="${2:-}"

echo "🔍 Verifying: $BINARY"

# 1. Check binary exists
if [[ ! -f "$BINARY" ]]; then
    echo "❌ Binary not found: $BINARY"
    exit 1
fi

# 2. Check SHA256 if provided
if [[ -n "$EXPECTED_HASH" ]]; then
    ACTUAL=$(sha256sum "$BINARY" | cut -d' ' -f1)
    if [[ "$ACTUAL" != "$EXPECTED_HASH" ]]; then
        echo "❌ Hash mismatch!"
        echo "  Expected: $EXPECTED_HASH"
        echo "  Actual:   $ACTUAL"
        exit 1
    fi
    echo "✅ SHA256 matches: $ACTUAL"
fi

# 3. Quick smoke test (timeout 10s)
echo "🧪 Running smoke test..."
timeout 10 ./"$BINARY" -c "print('Binary runs OK')" 2>&1 | grep -q "Binary runs OK" || {
    echo "❌ Smoke test failed"
    exit 1
}
echo "✅ Smoke test passed"

echo "✅ All checks passed"