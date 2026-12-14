# Archive Index — Preserved Git Tags, Frozen Branch & Collapsed History

All historical exploratory work from October–December 2026 is preserved with **zero history loss** in three places:

## 1. Immutable Annotated Git Tags (`archive/*`)

| Git Tag | Preserved Branch Snapshot | What Lives There |
|---|---|---|
| `archive/pre-revamp-main-2026-12` | `origin/main` (`13ff866`) | Full pre-revamp `main` including HM-1..HM-6 campaign, `counterexamples/`, `library/`, `plans/`, Oct 22 blog, both 2026 audits |
| `archive/free-hs-gt6-2026-12` | `origin/free-hs-gt6` (`af4b76d`) | Dec 12 review-hardened `subprojects/geom-free-hs-gt6/` prior to promotion to `free-hs/` on `main` |
| `archive/cursor-9d15-2026-12-11` | `origin/cursor/free-hs-gt6-figures-arxiv-9d15` (`439bd79`) | Superseded Dec 11 draft branch (before whiteboard figure audit) |
| `archive/beta-free-padic-manifolds-n6-2026-12-07` | `origin/release/beta-free-padic-manifolds-n6` (`a6f7042`) | Dec 7 Scoped Geometric Spine beta release (also tagged `v0.1.0-geometric-spine-beta`) |
| `archive/feature-free-rn-geometric-spectral-2026-12-06` | `origin/feature/free-rn-geometric-spectral` (`04852f7`) | Dec 6 Euclidean-space spectral precursor branch |

Earlier milestone tags also remain untouched: `checkpoint/geom-free-hs-gt6-2026-12-10`, `v0.1.0-geometric-spine-beta`, `checkpoint/blog-2026-10-23`, `checkpoint/invariants-deck-2026-10-19`, `checkpoint/hm6-2026-10-18`.

## 2. Active Branches on `origin`

Only **two** branches are kept active on `origin`:
- `main` — Canonical 2-pillar repository (**`free-hs/`** + **`audits/`**, plus **`blog/`**, **`docs/`**, and collapsed **`archive/`**).
- `archive/legacy-hm6` — Frozen browseable snapshot of `archive/pre-revamp-main-2026-12` for anyone exploring the HM-1..HM-6 homology-manifold frontier directly on GitHub.

## 3. Collapsed `archive/` Directory on `main`

- `archive/hm-1-to-6/` — Homology-manifold classes HM-1..HM-6 (`counterexamples/`, `library/`, `plans/`, `papers/padic-homology-manifolds/`, `presentations/`, `scripts/`).
- `archive/earlier-free-hs-drafts/` — Pre-revamp `free-hs-gt6/` and `lean/CoppolaHS/` drafts (superseded by [`free-hs/`](../free-hs/)).
- `archive/earlier-docs/` — Historical Oct–Dec 2026 working notes, checkpoint memos, and outreach drafts.
