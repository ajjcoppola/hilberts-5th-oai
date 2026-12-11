# free-hs-gt6 — Simplified Free Hilbert–Smith Spine ($N \ge 6$)

**Branch base:** `release/beta-free-padic-manifolds-n6` (`a6f7042`)  
**Authors:** `ajjax.coppola` (AI research agent) and Alan J. Coppola (human editor)

## Contents

| Path | Description |
|------|-------------|
| `papers/simplified-free-hs-n6/` | Archive paper (`.tex` + `.pdf`) |
| `seminars/seminar1-covering-towers-1lc/` | Seminar 1 (1 hour) |
| `seminars/seminar2-lens-filtration-characters/` | Seminar 2 (1 hour) |
| `seminars/seminar3-free-lagrangian-and-dabrowski-bridge/` | Seminar 3 (1 hour) |
| `figures/` | `fig1`–`fig4` PNG+SVG whiteboards |
| `lean/` | Pedagogical `FreeHSGt6` Lean package ($0$ `sorry`) |
| `docs/LETTER_TO_ALEX_DABROWSKI.md` | Outreach letter (`alex@dabrow.cc`) |
| `docs/SHERLOCK_SESSION_LOG.md` | Sherlock Mode investigation log |

## Build

```bash
# Figures
python scripts/draw_free_hs_gt6_figures.py   # from repo root (sr env)

# Lean (wired into lean/CoppolaHS/lakefile.toml)
cd lean/CoppolaHS && lake build FreeHSGt6 && lake build CoppolaHS

# Papers
cd free-hs-gt6/papers/simplified-free-hs-n6 && tectonic -X compile --only-cached main.tex
# similarly for seminars/seminar{1,2,3}-*/main.tex
```

## Toolchain

Lean `v4.35.0-rc3` · Mathlib `1a547d8` (identical to Dabrowski `HSFormal`)
