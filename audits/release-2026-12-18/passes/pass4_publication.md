# Pass 4/5 — What a reader gets (Sherlock)

**Date:** 2026-12-17 (PT)  
**Branch:** `audit/free-hs-2026-12-18`  
**Evidence:** [`../evidence/pass4_inventory.log`](../evidence/pass4_inventory.log), [`../evidence/release_gate.log`](../evidence/release_gate.log)

## Step 1 — Reflect (7 risks)

1. Bucket 1 Lean/Haar overclaim in reader-facing HTML/MD.
2. Manim “6 rendered” vs 3 packaged MP4s.
3. PDF / checksum drift.
4. Social placeholders / length issues.
5. Portal honesty callout softer than Lean README.
6. Release gate false green on C1.
7. Summaries 01–09 drift from sources.

## Step 2 — Distill (top 3)

| Rank | Finding |
|---:|---|
| 1 | C1 still live in Substack/ANNOUNCEMENT/README/portal announcement HTML |
| 2 | Portal card: “6 rendered Manim”; bundle ships 3 |
| 3 | `release_gate.sh` GREEN does **not** catch C1 |

## Step 3 — Direct checks

- **PDFs:** Source `free-hs/arxiv/main.pdf` and `free-hs/paper/main.pdf` byte-match release copies; `SHA256SUMS.txt` verifies **all** listed artifacts OK.
- **Whiteboards:** 6 JPG in `blog/distribution/whiteboards/` and in release pack.
- **Manim:** 6 MP4 under `free-hs/seminars/animations/rendered/`; release ships `CantorSliceLift`, `CharacterWheelCollapse`, `SheetPeelingBalls` only.
- **Summaries:** all nine `docs/summaries/01–09` present.
- **Social:** X thread blockquotes mostly ≤280; LinkedIn ~2.9k chars; Mathstodon ~1k. Medium keeps safe Bucket 1; Substack does not. Medium still has `[Insert Substack URL after publishing]` placeholder (OK pre-send).
- **Portal `index.html`:** honesty banner mentions “5 geometric/algebraic moves checked in lean-spine” — overbroad (includes Haar move). Seminars card: “6 rendered … Manim animations.”
- **`scripts/release_gate.sh`:** rebuilt bundle locally, lean+python+links+SHA+Pages dry-run all green — **false confidence** relative to C1.

## Step 4 — Analysis

Repository inventory (Lean builds, Python, PDFs, whiteboards) is healthy. **What ships to a Substack reader / portal skimmer** still overclaims Lean coverage of Fourier–Haar. Gate automation does not encode the Lean-exclusion list from `lean-spine/README.md`.

Distinguish: **repo truth** (6 Manim exist; Lean algebraic lemmas check) vs **portal package** (3 clips; Bucket 1 text wrong).

## Step 5 — Blocker fixes for Pass 5

1. Narrow Bucket 1 in `README.md`, `blog/ANNOUNCEMENT_2026_12_REPO_LAUNCH.md`, `blog/distribution/substack_launch_article.md`, `blog/VIDEO_PILOT_EP1_EP7.md` to Medium-style / claim-ledger safe wording; clarify Yang as abstract schema.
2. Clarify Manim “6 in repo / 3 in portal package” in `docs/summaries/08_video_and_manim-summary.md` and builder portal copy if present.
3. Rebuild release on this branch; re-run gate; **do not** publish Pages / retag.
4. Optional hardening (non-blocker): teach `release_gate.sh` to fail if Bucket 1 mentions Haar/pullback as machine-checked.

## Step 6 — Cleanup

Gate rebuilt `releases/v1.0-free-hs-launch/` during Pass 4 — expected on audit branch; will be regenerated again after wording fixes.

## Decision after Pass 4

**HOLD** live distribution wording. Corrected candidate can be **GO** after Pass 5 source fixes + local rebuild.
