# Pass 3/5 — Reproduce Lean & Python (Sherlock)

**Date:** 2026-12-17 (PT)  
**Branch:** `audit/free-hs-2026-12-18`  
**Evidence:** [`../evidence/`](../evidence/)

## Step 1 — Reflect (7 risks)

1. Lean build fails or contains `sorry`.
2. Theorem types weaker than marketing claims.
3. Classical axioms beyond `propext` / `Quot.sound`.
4. Python checks pass vacuously / don’t stress p=2.
5. Perturbations fail to document claim limits.
6. Mathlib companion silently unbuilt but cited as checked.
7. Workbook solutions diverge from spine.

## Step 2 — Distill (top 3)

| Rank | Check |
|---:|---|
| 1 | Clean `lake build` + `#print axioms` on master theorem |
| 2 | All three `free-hs/checks/verify_*.py` |
| 3 | Document Mathlib companion as **unverified** if no lakefile |

## Step 3 — Direct checks

### Lean spine (`free-hs/lean-spine`)
- `lake build`: **PASS** (“Build completed successfully.”) — log: `evidence/lean_spine_build.log` (via terminal capture).
- Source `sorry`: only in comments (“Zero `sorry`”); **0** operational `sorry`.
- `#print axioms` (log: `evidence/lean_axioms.log`):

| Constant | Axioms |
|---|---|
| `no_free_padic_manifold_action` | `propext`, `Quot.sound` |
| `pow_prime_dvd_signature_of_Qi_restriction` | `propext`, `Quot.sound` |
| `finite_stage_collision` | `propext` |
| `not_pow_lensExponent_dvd_two` | `propext`, `Quot.sound` |
| `sheet_peeling_nilpotent` | none |
| `yangPatchData_nonempty` | none |
| `SplitReflectionData.B_tot_iota_zero` | none |
| `SplitReflectionData.mem_orthogonal_iff_mem_range_iota` | none |

- Master theorem type: `GeomPoincareTailSpec p → False` given `IsPrime p` — **conditional**, matches paper Interface packaging; does **not** construct Haar maps.

### Lean study workbook (`free-hs/lean-study`)
- `lake build`: **PASS**.

### Mathlib companion (`free-hs/lean-mathlib/U1Nowhere1LC.lean`)
- **UNVERIFIED** this pass: single `.lean` file, **no** `lakefile` in tree; not built. Record as unverified, never passed.

### Python checks (`free-hs/checks/`)
All three passed (`evidence/py_all.log`):
1. `verify_subcover_avg.py` — Depth-4 Qi / cyclotomic telescoping including **p=2, k=2**.
2. `verify_transfer.py` — Depth-2 transfer + sheet-peeling filtrations.
3. `verify_witt_geometry.py` — Depth-3 Witt / 4×2 Lagrangian + AS defect on ℂP² linear actions.

### Perturbations (`evidence/py_perturbations.log`)
| Test | Result | Limit documented |
|---|---|---|
| A: p=2, k=1 Qi-restriction | Still forces `2\|σ` | Germ collision vacuous at k=1 (`2\|2`); paper needs `k(2)=2` |
| B2: drop off-Qi vanishing | Found `σ=8` not divisible by 3 | Divisibility **not** forced without hypothesis |
| C: `2%2==0`, `2%4==2` | Confirms | `lensExponent(2)=2` necessary for master arithmetic |

## Step 4 — Analysis

Machine-checked algebraic skeleton is real and reproducible under standard Lean axioms. Python checks are faithful numerical witnesses of the **same algebraic claims**, not proofs of Interface 7.1 or Haar geometry. Marketing that attributes pullback / manifold topology to `lean-spine` remains false (Pass 1 C1).

## Step 5 — Suggested tests (→ Pass 4)

- Diff Substack/README Bucket 1 vs Medium (safe).
- Portal `index.html` Manim count vs shipped MP4s.
- SHA256SUMS vs release assets; builder/gate dry logic.
- Social character counts / embed cues.

## Step 6 — Cleanup

Temporary `/tmp/print_axioms*.lean` only; no repo diagnostics left.

## Decision after Pass 3

Verification **supports** conditional Lean claims. Does **not** clear Pass 1 publication HOLD.
