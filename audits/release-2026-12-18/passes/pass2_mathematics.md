# Pass 2/5 — Challenge the mathematics (Sherlock)

**Date:** 2026-12-17 (PT)  
**Branch:** `audit/free-hs-2026-12-18`

## Step 1 — Reflect (7 risks)

1. Unsupported geometric deductions in Prop. 3.1 pullback (mode-0 pinching narrative vs proved map).
2. Assumptions presented as proofs: Prop. 4.1(2) Sign intertwining = Interface 7.1(1).
3. Lean statement mismatch with marketing (already C1/C2 in Pass 1).
4. Misleading numerical tests if treated as existence proofs.
5. Upstream attribution: Dabrowski crosswalk ≠ Dabrowski proved Interface 7.1.
6. Generated artifact drift (PDFs vs tex).
7. Publication mistakes compounding Bucket 1 overclaim.

## Step 2 — Distill (top 3)

| Rank | Hypothesis |
|---:|---|
| 1 | Free action must realize **both** Interface tails on one controlled sequence; if germ +2 and Qi-periodicity diverge, no ⊥ |
| 2 | Prop. 3.1 stops at cover topology; controlled Witt export is Interface, not pullback |
| 3 | Upstream audits are fidelity maps, not external certificates of Free-HS |

## Step 3 — Direct checks

- Traced Interface 7.1 clauses (1)–(3) at `free-hs/arxiv/main.tex:421–437` to germ Prop (`:399–406`) and master Thm (`:431–437`).
- Prop pullback `:177–195`: freeness → disjoint cosets → Haar modes → homeomorphism sketch; mode-0 deg-1 and controlled export not in Prop proof body.
- Prop sheet-peeling `:232–252`: part (2) explicitly conditional on Sign as Witt homomorphism intertwining τₖ.
- Lagrangian `:267–343`: ι algebra tight; SplitReflectionData existence + CP² average form identification remain geometric inputs.
- Qi-subcover `:375–392`: Fourier arithmetic clean given off-Qi vanishing.
- Gates: Menger as Part-I sharpness (`:136–147`); fixed-points out of free scope (`:440–441`); p=2 needs k=2 (`:163–167`).
- Dabrowski addendum `:12–36` crosswalk; OpenAI sponge audit shared family + Menger/Newman lesson — cite as tradition, not as proof of Interface.

## Step 4 — Analysis

**Mathematical HOLD (conditional spine):** reflection/ι algebra; Qi-Fourier divisibility given hypotheses; germ arithmetic ⇒ Interface inconsistent; scoping gates OK.

**Mathematical OPEN (not Friday distribution blockers if honesty holds):** Interface 7.1 well-definedness + persistence of both tails; pullback⇒controlled export; Prop 4.1(2) vs marketing Lean lists; Frontier O1 cobordism replacement.

**Publication implication:** Preprint’s own honesty boundary is adequate. Distribution fails when Bucket 1 erases that boundary.

## Step 5 — Suggested tests (→ Pass 3)

- Clean-build Lean; `#print axioms` on `no_free_padic_manifold_action`, `yangPatchData_nonempty`, `qi_fourier_divisibility`.
- Python: baseline `check_qi_periodicity`, `check_lens_exponent`, `check_germ_persistence`; perturb `lensExponent(2)`→1 and break Qi period → expect FAIL (documents claim limits).
- Record any skipped Mathlib companion build as unverified.

## Step 6 — Cleanup

None.

## Decision after Pass 2

Math spine remains **conditionally coherent**. No new geometric contradiction found that invalidates the preprint’s stated Interface packaging. Pass 1 publication HOLD stands.
