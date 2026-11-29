import sys
import os

# Remove source paths that might conflict with bundled modules
source_paths = [
    '/opt/unified-gateway',
    '/opt/unified-gateway/freeAIModels',
    '/opt/unified-gateway/core',
]

for p in source_paths:
    while p in sys.path:
        sys.path.remove(p)

# Ensure the bundled modules take priority
# The bootloader should have added the _MEI path first
print(f"[RTHOOK] sys.path after fix: {[p for p in sys.path if 'freeAIModels' in p or 'opt' in p]}")
