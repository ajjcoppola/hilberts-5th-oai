# Lean 4 Learning Workbook (`free-hs/lean-study/`)

> **Work in progress into 2027. No new proof of Hilbert–Smith is claimed.** These exercises illustrate individual algebraic steps, not a formalization of the entire argument.

**Author:** **Alan J. Coppola** *(with AI-assisted exercise scaffolding via Grok Build)*  
**Toolchain:** Lean `4.16.0` (zero dependencies; builds in ~2 seconds)

This companion workbook implements **Rung 1** of [`../../docs/LEAN4_LEARNING_ROADMAP.md`](../../docs/LEAN4_LEARNING_ROADMAP.md). Each exercise extends a concrete theorem from `../lean-spine/GeomFreeHS/` directly.

## Exercises

Open [`LeanStudy/Exercises.lean`](LeanStudy/Exercises.lean) in Cursor / VS Code with the Lean 4 extension and replace each `sorry` with a working proof:

1. **Exercise A (`pow_prime_dvd_of_periodic_sum`):** Re-prove the 3-line $Q_i$-subcover Fourier divisibility lemma ($p^k \mid \sum_{j=0}^{p^a - 1} m_j$ when $m_{j + p^{a-k}} = m_j$) from scratch by induction on $d = p^k$.
2. **Exercise B (`fixed_point_defect_breaks_divisibility`):** Formalize the non-free linear $C_p \curvearrowright \mathbb{CP}^2$ Atiyah–Singer balance lesson: if an isolated fixed-point defect contributes $+1$ modulo $p\mathbb{Z}$ (so $\sigma = p\cdot q + 1$), then $p \nmid \sigma$ for every $p \ge 2$—showing directly why freeness is essential.
3. **Exercise C (`not_pow_prime_dvd_of_gt_abs`):** Generalize our $p = 2, k = 2$ parity trick ($4 \nmid 2$) to any nonzero integer target $n$ (such as a nonzero Quinn index $2I(X)$): whenever $p^k > |n|$ and $n \neq 0$, we have $\neg (p^k \mid n)$.
4. **Exercise D (`nonvacuous_interface_witness`):** Practice spotting vacuous vs. non-vacuous `structure` specifications (the exact lesson from replacing `YangPatchSpec` with `YangPatchData` + `yangPatchData_nonempty`).

## Checking Solutions

```bash
cd free-hs/lean-study
lake build   # compiles LeanStudy.Solutions (0 sorry, 0 warnings, standard axioms only)
```

Compare your proofs against [`LeanStudy/Solutions.lean`](LeanStudy/Solutions.lean).
