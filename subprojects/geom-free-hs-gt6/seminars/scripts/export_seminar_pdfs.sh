#!/usr/bin/env bash
# Export all 4 geom-free-hs-gt6 Reveal.js seminar decks to 1920x1080 PDFs.
# Authorship: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
set -euo pipefail

SEM_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PORT="${SLIDES_PORT:-18879}"
SIZE="${SLIDES_SIZE:-1920x1080}"

if [[ -x "/usr/local/bin/google-chrome" ]]; then
  CHROME="/usr/local/bin/google-chrome"
elif [[ -x "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ]]; then
  CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
elif command -v google-chrome >/dev/null 2>&1; then
  CHROME="$(command -v google-chrome)"
else
  echo "Google Chrome not found" >&2
  exit 1
fi

python3 -m http.server "$PORT" --bind 127.0.0.1 \
  --directory "$SEM_DIR" </dev/null >/tmp/geom-sem-http.log 2>&1 &
SERVER_PID=$!
cleanup() { kill "$SERVER_PID" 2>/dev/null || true; }
trap cleanup EXIT

for _ in 1 2 3 4 5 6 7 8 9 10; do
  if curl -sf -o /dev/null "http://127.0.0.1:${PORT}/seminar1-paths-and-covering-tower/index.html"; then
    break
  fi
  sleep 0.3
done

export_one() {
  local rel="$1"
  local out="$2"
  local url="http://127.0.0.1:${PORT}/${rel}"
  echo "Exporting $url -> $out"
  npx --yes decktape@3.14.0 \
    --chrome-path "$CHROME" \
    --chrome-arg=--no-sandbox \
    --chrome-arg=--disable-dev-shm-usage \
    -s "$SIZE" \
    --load-pause 2500 \
    reveal "$url" "$out"
}

export_one \
  "seminar1-paths-and-covering-tower/index.html" \
  "$SEM_DIR/seminar1-paths-and-covering-tower/seminar1-paths-and-covering-tower.pdf"

export_one \
  "seminar2-pullback-lens-and-sheet-peeling/index.html" \
  "$SEM_DIR/seminar2-pullback-lens-and-sheet-peeling/seminar2-pullback-lens-and-sheet-peeling.pdf"

export_one \
  "seminar3-witt-cobordism-and-3cylinders/index.html" \
  "$SEM_DIR/seminar3-witt-cobordism-and-3cylinders/seminar3-witt-cobordism-and-3cylinders.pdf"

export_one \
  "seminar4-dual-limits-qi-fourier-and-gates/index.html" \
  "$SEM_DIR/seminar4-dual-limits-qi-fourier-and-gates/seminar4-dual-limits-qi-fourier-and-gates.pdf"

echo "All 4 seminar PDFs exported."
