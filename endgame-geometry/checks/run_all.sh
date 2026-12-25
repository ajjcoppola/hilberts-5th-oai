#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/../.."
for script in endgame-geometry/checks/*.py; do
    echo "RUN $script"
    python3 -B "$script" || { echo "FAIL $script"; exit 1; }
done
echo "PASS all endgame checks"
