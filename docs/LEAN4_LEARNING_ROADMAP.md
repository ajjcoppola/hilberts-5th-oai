# Geometric Topologist's Lean 4 Learning Roadmap (For Controlled-Topology & Hilbert–Smith Proofs)

**Author:** **Alan J. Coppola** *(with AI-assisted curriculum design via Grok Build)*  
**Goal:** Learn Lean 4 efficiently to **read, audit, modify, and extend** proofs of the controlled-topology / Hilbert–Smith family—moving smoothly from a 6-file zero-dependency algebraic skeleton (`free-hs/lean-spine/`) through Mathlib point-set topology (`U1Nowhere1LC.lean`) to auditing a real 239-module Mathlib certificate (`adbrw/HS_proof/HSFormal/`).

---

## Why a Specialized Ladder Beats Generic Tutorials

Standard Lean tutorials (*Natural Number Game*, *Functional Programming in Lean*) teach useful basics, but controlled-topology proofs rely heavily on four specific patterns:
1. **Interface `structure` records & non-vacuity checks** (verifying that a theorem's hypotheses can actually be inhabited, as in `YangPatchData` + `yangPatchData_nonempty`, so no theorem is vacuously true).
2. **Finite sums, quotients, and periodicity** (`intSum`, `Finset.sum`, `ZMod`, character sums).
3. **Topological typeclasses** (`TopologicalSpace`, `CompactSpace`, `T2Space`, `MulAction`, quotient maps, filters).
4. **Statement-fidelity auditing** (checking `Challenge.lean` definitions, `#print axioms`, and `SafeVerify` without needing to read 100+ internal plumbing files first).

---

## The 3-Rung Ladder

### Rung 1 — Kernel & Algebraic Skeleton (`free-hs/lean-spine/` + `free-hs/lean-study/`)
- **Toolchain:** Lean `4.16.0`, **zero Mathlib**, builds in ~2 seconds.
- **Core concepts:** `structure`, `def`, `theorem`, tactic proofs (`intro`, `rcases`, `induction`, `omega`, `simp`, `rw`), dependent types, `#check`, `#print axioms`.
- **Reading order (6 files, ~550 LOC total):**
  1. `CoveringTower.lean` — `AbstractProfiniteTower`, `YangPatchData`, and non-vacuity witness `yangPatchData_nonempty`.
  2. `SheetPeeling.lean` — abstract $s$-step filtration nilpotence `sheet_peeling_nilpotent` and `off_Qi_trace_eq_zero`.
  3. `ThreeCylinderLagrangian.lean` — `SplitReflectionData`, reflection $J = 2E - 1$, $4 \times 2$ Lagrangian $\iota$, isotropy `B_tot_iota_zero`, and maximality `mem_orthogonal_iff_mem_range_iota`.
  4. `QiSubcoverFourier.lean` — 3-line periodic-sum divisibility `pow_prime_dvd_signature_of_Qi_restriction`.
  5. `ScaleZeroGerm.lean` — eventually-equal sequence germs `GermEq` and `finite_stage_collision`.
  6. `MasterExclusion.lean` — `lensExponent`, `not_pow_lensExponent_dvd_two`, `GeomPoincareTailSpec`, `no_free_padic_manifold_action`.
- **Hands-on practice:** Open [`../free-hs/lean-study/README.md`](../free-hs/lean-study/README.md) and complete **Exercises A–D** in `LeanStudy/Exercises.lean` (compare with the `0 sorry` reference solutions in `LeanStudy/Solutions.lean`).

### Rung 2 — Mathlib Topology & Algebra (`free-hs/lean-mathlib/U1Nowhere1LC.lean`)
- **Toolchain:** Lean `v4.35.0-rc3` + Mathlib (same toolchain as `adbrw/HS_proof`).
- **Core concepts:** Typeclass synthesis (`[TopologicalSpace X]`, `[CompactSpace G]`, `[T2Space X]`), `MulAction.isClosedMap_quotient`, Cantor nested compactness, `Finset.sum`, `ZMod (p^a)`.
- **Target milestone:**
  1. Read `free-hs/lean-mathlib/U1Nowhere1LC.lean` line-by-line to see how Proposition 2.1 (continuity and closed embedding of the Cantor slice $s_\infty$) is proved in Mathlib.
  2. Upgrade `QiSubcoverFourier.lean` from `Nat → Int` to Mathlib `ZMod (p^a)` + `Finset.univ` sums + character orthogonality over `ℂ` (confirming that Hermitian eigenspace signatures $m_j$ are honest integers).

### Rung 3 — Auditing Real Certificates (`adbrw/HS_proof/HSFormal/` + `tail_signatures_expanded.pdf`)
- **Core habit:** **Audit the statement before reading the proof.**
  1. Inspect `Challenge.lean` and `FCChallenge.lean` in `adbrw/HS_proof` line-by-line: verify every definition (topological manifold, locally compact group, faithful continuous action, Lie group conclusion) and confirm no custom axioms sneak in (`#print axioms HSFormal.hilbertSmith` must print only `[propext, Classical.choice, Quot.sound]`).
  2. Use **Section 17.2** of [`../audits/dabrowski-2026-10/tail_signatures_expanded.pdf`](../audits/dabrowski-2026-10/tail_signatures_expanded.pdf) together with [`../audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md`](../audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md) to read the **8 highest-leverage root files** of `HSFormal/` before ever opening `HSFormal/LTheory/` (104 files) or `HSFormal/Cubical/` (41 files):

| Geometric Step in `free-hs/` | Primary `HSFormal/` File(s) to Read | Matching Section in `tail_signatures_expanded.pdf` |
|---|---|---|
| Covering tower & displacement | `PadicSubgroups.lean`, `PadicDisplacement.lean`, `FreePoint.lean` | §2 (pp. 4–7) |
| Ball-by-ball sheet-peeling $\nu^s = 0$ | `MVNilpotence.lean`, `TensorTriviality.lean` | §7.1–7.3 (pp. 19–20) |
| Equivariant signature & Witt invariance | `EquivariantSignature.lean`, `CharacterDetector.lean` | §6.1–6.2 (pp. 17–18) |
| Reflection / idempotent corner | `CornerClass.lean`, `AsymptoticKaroubi.lean` | §12.1–12.4 (pp. 33–35) |
| Scale-$0^+$ germ & master contradiction | `Germ.lean`, `HilbertSmithNegK.lean` | §6.3, §16, §17.1 (pp. 18, 42–45) |

---

## Companion Reference Books (Use as Lookup Only)
- **Avigad, Massot, *Mathematics in Lean*** — Ch. 2–3 (tactics), Ch. 7 (algebraic hierarchies/structures), Ch. 9 (topology & filters).
- **Avigad, de Moura, Kong, Ullrich, *Theorem Proving in Lean 4*** — Ch. 2–4 (dependent type theory & propositions-as-types, essential for spotting vacuous `structure` hypotheses).
