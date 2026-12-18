# Summary: Docs & Lean 4 Verification Stack (`lean-spine/`, `lean-study/` & 3-Rung Roadmap)

- **Artifact:** `docs/LEAN4_LEARNING_ROADMAP.md` · `free-hs/lean-spine/` · `free-hs/lean-study/` · `free-hs/checks/` · `docs/AI_DISCLAIMER.md`
- **Role:** Machine-Checked Algebraic Skeleton, Hands-On Learning Workbook & Documentation (`v1.0-free-hs-launch`, Part I)
- **Honesty Bucket:** Bucket 1 (**zero `sorry`**, standard axioms only, ~2s build) with explicit notice that manifold topology and Interface 7.1 (`GeomPoincareTailSpec`) are **not** formalized here

## 30-Second Summary

Gives working topologists both a **2-second zero-dependency Lean 4.16.0 verification skeleton** (`GeomFreeHS`, 6 modules, `0 sorry`) for every algebraic/arithmetic move in the preprint and a **3-Rung Learning Roadmap** moving smoothly from `lean-spine/` and hands-on `lean-study/` exercises (`Exercises.lean` / `Solutions.lean`) through Mathlib point-set topology (`U1Nowhere1LC.lean`) to auditing Alex Dabrowski's 239-module `HSFormal/` certificate.

## Key Takeaways

- **6 Zero-Dependency Lean 4 Modules (`free-hs/lean-spine/`):** `CoveringTower.lean` (with non-vacuity witness `yangPatchData_nonempty`), `SheetPeeling.lean`, `ThreeCylinderLagrangian.lean`, `QiSubcoverFourier.lean`, `ScaleZeroGerm.lean`, and `MasterExclusion.lean`.
- **Hands-On Topologist's Workbook (`free-hs/lean-study/`):** Four focused `sorry`-marked exercises (with `0 sorry` reference solutions) covering covering-tower induction, $\mathbb{CP}^2$ fixed-point defect obstruction, Quinn-index parity, and $Q_i$-Fourier periodicity.
- **3 Standalone Python Numerical Checks (`free-hs/checks/`):** `verify_transfer.py`, `verify_witt_geometry.py` (verifying the $4 \times 2$ Lagrangian $\iota$, metabolic form, and Atiyah–Singer defect $+1.00000000000$), and `verify_subcover_avg.py`.
- **Rosetta Stone to `HSFormal/`:** Maps the 8 highest-leverage root files of `adbrw/HS_proof/HSFormal/` directly onto our geometric steps and Section 17.2 of `tail_signatures_expanded.pdf`.

## Best Audience

Mathematicians learning Lean 4 to read/audit real research certificates, formal-methods reviewers checking axiom hygiene, and contributors interested in formalizing Interface 7.1 in Mathlib.
