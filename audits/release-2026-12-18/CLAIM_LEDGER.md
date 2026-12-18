# Claim ledger — morning triage (Pass 1)

**Verdict for current live wording:** **HOLD** Substack / X / LinkedIn / Medium until Bucket-1 Lean list is narrowed.

| ID | Claim (paraphrase) | Where it appears | Evidence | Grade | Action |
|---|---|---|---|---|---|
| C1 | Fourier–Haar pullback is machine-checked in `lean-spine/` | [README.md:36–37](../../README.md), [ANNOUNCEMENT:38](../../blog/ANNOUNCEMENT_2026_12_REPO_LAUNCH.md), [substack:61](../../blog/distribution/substack_launch_article.md), [VIDEO_PILOT](../../blog/VIDEO_PILOT_EP1_EP7.md), portal announcement HTML | Lean table in [arxiv/main.tex:468–478](../../free-hs/arxiv/main.tex) has **no** pullback module; [lean-spine/README.md:14](../../free-hs/lean-spine/README.md) explicitly excludes Haar / Fourier–Haar maps | **FAIL** | **HOLD** — remove from Bucket 1 list |
| C2 | “Yang dimension contradiction” is machine-checked as Yang’s theorem | README Bucket 1; Substack Bucket 1 | [CoveringTower.lean:91–111](../../free-hs/lean-spine/GeomFreeHS/CoveringTower.lean): `YangPatchData` **assumes** `yang_dimZ_eq : dimZ_U = N+2` and proves modus tollens | **WEAK / FAIL as stated** | Rephrase: “abstract covering-tower / Yang-patch modus tollens schema (`YangPatchData`), not a formalization of Yang 1960” |
| C3 | Sheet-peeling nilpotence + off-`Q_i` vanishing are fully machine-checked | Bucket 1 lists | Lean proves abstract `sheet_peeling_nilpotent` / `off_Qi_trace_eq_zero`; paper Prop. 4.1(2) requires Sign intertwining from Interface 7.1 ([main.tex:239–243](../../free-hs/arxiv/main.tex)) | **WEAK** | Say “algebraic filtration / character-sum skeleton”; keep Witt-trace well-definedness in Bucket 2 |
| C4 | `no_free_padic_manifold_action` proves free ℤₚ exclusion | Implied by marketing | [MasterExclusion.lean:119–132](../../free-hs/lean-spine/GeomFreeHS/MasterExclusion.lean): proves `GeomPoincareTailSpec p → False` given IsPrime | **PASS if scoped** | Keep: “conditional arithmetic contradiction from Interface 7.1” |
| C5 | Interface 7.1 not formalized in `lean-spine/` | README Bucket 2; paper §8 | Matches structure fields + paper honesty paragraph | **PASS** | Keep |
| C6 | Portal / summaries claim “6 rendered Manim clips” as shipped | [docs/summaries/08…](../../docs/summaries/08_video_and_manim-summary.md), [index.html:143](../../releases/v1.0-free-hs-launch/index.html) | Repo has **6** MP4s under `free-hs/seminars/animations/rendered/`; launch bundle ships **3** (`CantorSliceLift`, `CharacterWheelCollapse`, `SheetPeelingBalls`) | **WEAK** | Clarify “6 in repo; 3 in portal package” or add the other 3 to the bundle |
| C7 | Medium draft’s Bucket 1 list | [medium_launch_article.md:37](../../blog/distribution/medium_launch_article.md) | Lists algebraic/filtration/Lagrangian/Qᵢ/germ only — **no** Haar pullback | **PASS** | Prefer this wording for Substack rewrite |
| C8 | Social posts name Fourier–Haar as a geometric move (not Lean-checked) | X thread Post 2 | OK as geometry narrative if not tied to Lean | **PASS** | Keep if Bucket 1 is fixed |

## Safe replacement wording (Bucket 1)

> **Proved unconditionally & machine-checked in `free-hs/lean-spine/` (zero `sorry`, ~2s build):** the abstract covering-tower / Yang-patch modus tollens schema (`YangPatchData`, with non-vacuity witness), ball-by-ball filtration nilpotence and off-`Q_i` character-trace vanishing as algebraic lemmas, the equivariant reflection `J = 2E − 1` with the explicit three-cylinder `4 × 2` free-module Lagrangian, the three-line `Q_i`-subcover Fourier divisibility lemma, and the finite-stage collision `p^{k(p)} ∤ 2`.  
> **Not** machine-checked there: Haar integration, the Fourier–Haar classifying map / pullback square, Edwards–Kirby isotopies, manifold topology, or well-definedness of `Sign_{G_i}` on the controlled Witt group (those sit in Interface 7.1 / classical geometry).

## Initial SEND / HOLD list

| Channel | Status |
|---|---|
| Substack launch article (current draft) | **HOLD** |
| X / LinkedIn (if quoting Bucket 1 Lean list from Substack/README) | **HOLD** until rewrite |
| Medium draft | **GO after sync** with safe wording (already closer) |
| Static portal HTML | **HOLD republish** until sources fixed and bundle rebuilt on this branch |
| GitHub tag / release assets | Leave live; promote corrected candidate only after morning GO |
