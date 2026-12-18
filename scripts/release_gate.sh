#!/usr/bin/env bash
# Automated Release Gate for hilberts-5th-oai v1.0-free-hs-launch (TopoSpine form).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

fail() { echo "FAIL: $*" >&2; exit 1; }
ok() { echo "OK: $*"; }

echo "=== hilberts-5th-oai v1.0-free-hs-launch release gate ==="

# 1. Stale pre-reorg path hygiene in user-facing READMEs & guides
STALE_FILES=(
  "README.md"
  "docs/AI_DISCLAIMER.md"
  "free-hs/lean-spine/README.md"
  "free-hs/seminars/README.md"
  "free-hs/seminars/animations/README.md"
  "free-hs/seminars/AI_VIDEO_PRODUCTION_GUIDE.md"
  "blog/ANNOUNCEMENT_2026_12_REPO_LAUNCH.md"
  "blog/01_why_free_actions_dim6_reveal_the_geometry.md"
)
for f in "${STALE_FILES[@]}"; do
  if grep -qE 'subprojects/geom-free-hs-gt6|dabrowski/paper|CoppolaHS' "$f"; then
    fail "Stale pre-reorg path found in $f"
  fi
done
ok "Stale-path hygiene clean across user-facing docs"

# 2. Honesty-boundary lint across Substack/Medium/Social launch kit
for f in \
  "blog/distribution/substack_launch_article.md" \
  "blog/distribution/medium_launch_article.md" \
  "blog/distribution/social_posts_launch.md"; do
  grep -q 'GeomPoincareTailSpec' "$f" || fail "Missing Interface 7.1 / GeomPoincareTailSpec honesty note in $f"
  # Substack & Medium must not contain raw LaTeX dollar-sign math
  if [[ "$f" != *"social_posts_launch.md" ]]; then
    if grep -q '\$' "$f"; then
      fail "Raw LaTeX dollar sign found in Substack/Medium draft $f"
    fi
  fi
done
ok "Honesty-boundary & Unicode-math lint green"

# 2b. Forbid attributing Haar / Fourier–Haar pullback to lean-spine machine-checks
python3 - <<'PY' || fail "Lean/Haar Bucket-1 overclaim lint"
from pathlib import Path
import re
files = [
    Path("README.md"),
    Path("blog/ANNOUNCEMENT_2026_12_REPO_LAUNCH.md"),
    Path("blog/distribution/substack_launch_article.md"),
    Path("blog/distribution/medium_launch_article.md"),
    Path("blog/VIDEO_PILOT_EP1_EP7.md"),
]
# Historical overclaim: "machine-checked … Fourier–Haar pullback onto" as a positive Lean claim.
# Allow explicit negations ("Not machine-checked", "not formalized", "not Lean-checked").
pat = re.compile(
    r"machine-checked.{0,500}Fourier[–-]Haar pullback onto",
    re.IGNORECASE | re.DOTALL,
)
neg = re.compile(
    r"(?i)(not\s+machine-checked|not\s+formalized|not\s+Lean-checked|"
    r"\*\*Not\*\*\s+machine-checked|\*Not\*\s+Lean-checked)"
)
bad = []
for f in files:
    text = f.read_text()
    for m in pat.finditer(text):
        window = m.group(0)
        if neg.search(window):
            continue
        bad.append(f"{f}: positive Haar/pullback attribution inside machine-checked window")
if bad:
    print("LEAN/HAAR OVERCLAIM:", *bad, sep="\n  ", flush=True)
    raise SystemExit(1)
print("Lean/Haar Bucket-1 overclaim lint clean")
PY
ok "Lean/Haar Bucket-1 overclaim lint green"

# 3. Lean 4 verification (lean-spine + lean-study, zero sorry)
if command -v lake >/dev/null 2>&1; then
  SPINE_OUT="$(cd "$ROOT/free-hs/lean-spine" && lake build 2>&1)" || fail "free-hs/lean-spine lake build"
  echo "$SPINE_OUT" | grep -q "declaration uses 'sorry'" && fail "Lean compiler reported sorry in free-hs/lean-spine"
  ok "free-hs/lean-spine lake build (0 sorry)"

  STUDY_OUT="$(cd "$ROOT/free-hs/lean-study" && lake build LeanStudy.Solutions 2>&1)" || fail "free-hs/lean-study Solutions lake build"
  echo "$STUDY_OUT" | grep -q "declaration uses 'sorry'" && fail "Lean compiler reported sorry in LeanStudy.Solutions"
  ok "free-hs/lean-study Solutions lake build (0 sorry)"
else
  echo "WARN: lake not found on PATH; skipping Lean build"
fi

# 4. Python numerical checks
PY_BIN="${PYTHON:-python3}"
if ! "$PY_BIN" -c "import numpy" >/dev/null 2>&1 && [[ -x "$HOME/miniconda3/envs/sr/bin/python3" ]]; then
  PY_BIN="$HOME/miniconda3/envs/sr/bin/python3"
fi
(cd "$ROOT/free-hs/checks" \
  && "$PY_BIN" verify_transfer.py >/dev/null \
  && "$PY_BIN" verify_witt_geometry.py >/dev/null \
  && "$PY_BIN" verify_subcover_avg.py >/dev/null) || fail "free-hs/checks Python verification failed"
ok "All 3 Python numerical verification scripts passed"

# 5. Build deterministic launch release bundle
python3 "$ROOT/scripts/build_launch_release.py" || fail "build_launch_release.py failed"
ok "Built releases/v1.0-free-hs-launch/"

# 6. Verify 100% local HTML link & media integrity inside release bundle
python3 - <<'PY'
import re, sys
from pathlib import Path

rel = Path("releases/v1.0-free-hs-launch")
broken = []
html_files = sorted(rel.rglob("*.html"))
for hf in html_files:
    text = hf.read_text()
    for attr, target in re.findall(r'(href|src)="([^"]+)"', text):
        if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        clean = target.split("#", 1)[0].split("?", 1)[0]
        if not clean:
            continue
        resolved = (hf.parent / clean).resolve()
        if not resolved.exists():
            broken.append((hf.relative_to(rel).as_posix(), attr, target))

if broken:
    print("BROKEN LOCAL LINKS IN RELEASE BUNDLE:", file=sys.stderr)
    for src, attr, tgt in broken:
        print(f"  {src}: {attr}=\"{tgt}\"", file=sys.stderr)
    sys.exit(1)
print(f"Verified {len(html_files)} HTML pages: 0 broken local href/src links")
PY
ok "HTML link & media integrity check passed"

# 7. Verify SHA-256 checksums + dry-run GitHub Pages staging
(cd "$ROOT/releases/v1.0-free-hs-launch" && shasum -a 256 -c SHA256SUMS.txt >/dev/null) || fail "SHA256SUMS verification failed"
ok "SHA256SUMS.txt verified cleanly"

python3 "$ROOT/scripts/publish_gh_pages.py" --dry-run || fail "publish_gh_pages.py --dry-run failed"
ok "GitHub Pages preview dry-run green"

echo "=== hilberts-5th-oai release gate GREEN ==="
