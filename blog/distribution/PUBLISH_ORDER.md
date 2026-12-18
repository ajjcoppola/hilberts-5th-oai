# Publish order — Substack → X → LinkedIn

Use corrected copy on branch `audit/free-hs-2026-12-18` (or `main` after merge). Do **not** send from the pre-audit Bucket 1 wording.

## 0. Before any public post (once)

1. Merge `audit/free-hs-2026-12-18` → `main` (PR or local merge + push).
2. On `main`: `bash scripts/release_gate.sh` (must stay GREEN).
3. Republish Pages: `python3 scripts/publish_gh_pages.py --publish-public` (or your usual public flip).
4. Spot-check portal honesty banner: Lean list must **exclude** Haar / Fourier–Haar pullback; Manim line says 6 in-repo / 3 in portal.
5. Keep tag `v1.0-free-hs-launch` as-is unless you intentionally cut a new release line.

## 1. Substack first

**Source:** [`substack_launch_article.md`](substack_launch_article.md)

1. New Substack post → paste body (Unicode math; no `$…$`).
2. At each `[EMBED WHITEBOARD …]` marker, upload:
   - `whiteboards/wb00_hilberts5th_launch.jpg`
   - `whiteboards/wb01_roadmap_comparing_paths.jpg`
   - `whiteboards/wb05_witt_cobordism_3cylinders.jpg`
   - `whiteboards/wb07_three_line_qi_fourier_collision.jpg`
3. Link-check: portal, GitHub, rollup summary.
4. **Publish** (or schedule) → **copy the public URL**.
5. Paste that URL into:
   - X Post 5/6
   - LinkedIn post
   - Medium footer (optional, after social)

## 2. X thread second

**Source:** [`social_posts_launch.md`](social_posts_launch.md) §1

| Post | Media |
|---:|---|
| 1/6 | `wb00_hilberts5th_launch.jpg` |
| 2/6 | `wb01_roadmap_comparing_paths.jpg` |
| 3/6 | `CharacterWheelCollapse.mp4` (or `wb07_…jpg`) |
| 4/6 | `wb08_six_gates_and_open_frontier.jpg` |
| 5/6 | none required — **must include live Substack URL** |
| 6/6 | optional |

Post as a connected thread. Post 4 already states Haar/pullback is not Lean-checked.

## 3. LinkedIn third

**Source:** [`social_posts_launch.md`](social_posts_launch.md) §2

1. Paste the LinkedIn block.
2. Attach `wb00` (or carousel `wb00`, `wb01`, `wb05`, `wb07`).
3. Replace `[INSERT SUBSTACK URL after publishing]` with the live Substack URL.
4. Publish.

## After (optional)

- Medium: import/cross-post from [`medium_launch_article.md`](medium_launch_article.md) with Substack as canonical.
- Mathstodon / Bluesky: §3 of the social kit.
- Do **not** widen Bucket 1 again when editing drafts in the Substack UI.
