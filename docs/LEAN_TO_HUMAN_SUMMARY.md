# Lean-to-Human Summary of Main Definitions, Lemmas, Theorems, and Corollaries

**Authors:** `ajjax.coppola` *(AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness)* and **Alan J. Coppola** *(Second author and human editor, `ajjcoppola@gmail.com`)*  
**Date:** December 7, 2026  
**Lean Package:** [`../lean/CoppolaHS/`](../lean/CoppolaHS/) (`leanprover/lean4:v4.35.0-rc3`, Mathlib `1a547d8`)  
**Build Verification:** `lake build CoppolaHS` — **SUCCESS (`0 sorry`, `0` warnings, `0` custom axioms)**  
**PDF edition:** [`LEAN_TO_HUMAN_SUMMARY.pdf`](LEAN_TO_HUMAN_SUMMARY.pdf)

This document translates every main `structure` (Definition), `lemma`, `theorem`, and `corollary` in the `CoppolaHS` Lean 4 formalization spine into plain mathematical English and classical notation, recording the exact kernel axiom footprint reported by `#print axioms`.

---

## Module 1 — `CoppolaHS/U1Nowhere1LC.lean` (Part I: Coherent Covering Sections & Nowhere-$1$-LC)

### Definitions (`abbrev` / `def` / `structure`)

1. **`OrbitPatch G E` & `StageQuot E H`** (`abbrev`)
   - **Human statement:** Given a group $G$ acting on an invariant open manifold patch $E = q^{-1}(U) \subset M^N$ and a subgroup $H \le G$, `OrbitPatch G E` is the quotient space $U = E/G$, and `StageQuot E H` is the intermediate covering quotient $Z_H = E/H$, linked by quotient maps `orbitProj : E → U`, `stageProj E H : E → E/H`, `stageToOrbit E H : E/H → U`, and bonding projections `stageBond : E/H' → E/H` ($H' \le H$).
2. **`FreeProfiniteTower G E`** (`structure`)
   - **Human statement:** Packages a decreasing sequence of closed subgroups $H_0 \ge H_1 \ge H_2 \ge \cdots$ of a compact group $G$ satisfying $\bigcap_{k=0}^\infty H_k = \{1\}$ (modeling $p^k\mathbb{Z}_p \subset \mathbb{Z}_p$), together with freeness of the action of $G$ on $E$ ($g \cdot x = x \Rightarrow g = 1$).
3. **`CoherentSections T`** (`structure`)
   - **Human statement:** A sequence of continuous sections $s_k : U \to E/H_k$ ($r_k \circ s_k = \mathrm{id}_U$) compatible with the bonding projections ($\pi_k \circ s_{k+1} = s_k$ for all $k \ge 0$), such as those produced by unique covering lifts when $\pi_1(U, y_0) \to \pi_1(V, y_0)$ is trivial.
4. **`limitSection T S : U → E`** (`def`)
   - **Human statement:** Maps each orbit point $u \in U$ to the unique point $s_\infty(u) \in \bigcap_{k=0}^\infty q_k^{-1}(\{s_k(u)\}) \subset E$.
5. **`YangManifoldPatchSpec E U N`** (`structure`)
   - **Human statement:** Explicit interface recording the two classical cohomological-dimension inputs on a nonempty open $N$-manifold preimage $E = q^{-1}(U)$: (i) every closed topological embedding $f : U \hookrightarrow E$ satisfies $\dim_{\mathbb{Z}}(U) \le N$, and (ii) C. T. Yang's equality $\dim_{\mathbb{Z}}(U) = N + 2$.

### Lemmas, Theorems, and Corollaries

6. **Lemma `exists_index_subset_of_iInter_subset_isOpen`**
   - **Human statement:** If $C_0 \supseteq C_1 \supseteq \cdots$ is a decreasing sequence of closed subsets of $X$ with $C_0$ compact and $\bigcap_{k=0}^\infty C_k \subseteq W$ for an open set $W$, then $C_k \subseteq W$ for some finite index $k$.
   - **Proof idea:** Otherwise $C_k - W$ is a decreasing sequence of nonempty compact closed sets, whose intersection is nonempty by Cantor's intersection theorem and lies simultaneously in $\bigcap_k C_k$ and outside $W$.
   - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.
7. **Theorem `existsUnique_mem_iInter_fiberStage`**
   - **Human statement:** For every $u \in U$, the nested coset intersection $\bigcap_{k=0}^\infty q_k^{-1}(\{s_k(u)\})$ consists of a unique point in $E$.
   - **Proof idea:** Nonemptiness follows from compactness of $H_k \cdot x_0$; if $x$ and $y = g \cdot x$ both lie in the intersection, freeness forces $g \in H_k$ for every $k$, hence $g \in \bigcap_k H_k = \{1\}$.
   - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.
8. **Theorem `continuous_limitSection`**
   - **Human statement:** The pointwise limit section $s_\infty : U \to E$ is continuous.
   - **Proof idea:** Given an open neighborhood $V \ni s_\infty(u_0)$, Lemma 6 gives $C_k(u_0) \subseteq V$ for some $k$. Because $H_k$ is compact, `MulAction.isClosedMap_quotient` shows $q_k(E - V)$ is closed in $E/H_k$; pulling its open complement back along continuous $s_k$ gives an open neighborhood of $u_0$ sent into $V$ by $s_\infty$.
   - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.
9. **Theorem `isClosedEmbedding_limitSection` (Proposition 2.1 of Paper)**
   - **Human statement:** Assuming $U = E/G$ is Hausdorff, $s_\infty : U \hookrightarrow E$ is a closed topological embedding (`IsClosedEmbedding`).
   - **Proof idea:** Combines `orbitProj_limitSection` ($q \circ s_\infty = \mathrm{id}_U$), continuity of $q$ and $s_\infty$, and Mathlib's `Function.LeftInverse.isClosedEmbedding`.
   - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.
10. **Theorem `u1_no_coherent_sections` & Corollary `u1_exists_broken_stage` (Theorem 2.2 of Paper)**
    - **Human statement:** No nonempty open manifold patch $E = q^{-1}(U)$ ($N \ge 1$, in particular $N \ge 6$) admits a coherent family of continuous covering sections $s_k : U \to E/H_k$ (forcing $M^N/\mathbb{Z}_p$ to be nowhere $1$-LC); for any candidate continuous sections $s_k$, bonding compatibility $\pi_k \circ s_{k+1} = s_k$ must break at some finite stage $k$.
    - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.
11. **Theorem `shrinking_cascade_point_intersection_consistent` (Theorem 3.1(2) of Paper)**
    - **Human statement:** Formalizes why shrinking neighborhoods $U_1 \supsetneq U_2 \supsetneq \cdots$ with point intersection $\bigcap_k U_k = \{y_0\}$ ($\dim_{\mathbb{Z}} = 0 \le N$) evade the inequality $N + 2 \le N$.
    - **Kernel axioms:** `propext, Quot.sound` (constructive).

---

## Module 2 — `CoppolaHS/KaroubiFreeLagrangian.lean` (Part II: Explicit $4 \times 2$ Free-Module Reflection)

### Definitions (`structure` / `def`)

12. **`SplitReflectionData R M C`** (`structure`)
    - **Human statement:** Over any commutative ring $R$, packages free/base $R$-modules $M$ (representing $\mathcal{C}_i = C_i \otimes \mathbb{Q}[G_i]$) and $C$, linear maps $u : M \to C$ and $v : C \to M$ with $u \circ v = \mathrm{id}_C$, and nonsingular symmetric bilinear forms $B$ on $M$ and $b_0$ on $C$ satisfying $\langle x, B(vw) \rangle = \langle ux, b_0 w \rangle$.
13. **`E`, `reflOp`, `B_tot`, `iota`, and `piLeft`** (`def`)
    - **Human statement:** Sets $E = v \circ u$, reflection $J = 2E - \mathrm{id}_M$, four-block ambient form $\mathbf{B}_{\mathrm{tot}} = \mathrm{diag}(B,\, B \circ (2E - \mathrm{id}),\, -b_0,\, -b_0)$ on $M \oplus M \oplus C \oplus C$, block map $\iota(z, w) = (z,\, z - E z + vw,\, uz,\, w)$, and strict left projection $\pi_{\mathrm{left}}(x_1, x_2, c_3, c_4) = (x_1, c_4)$.

### Theorems

14. **Theorem `SplitReflectionData.piLeft_comp_iota`**
    - **Human statement:** $\pi_{\mathrm{left}} \circ \iota = \mathrm{id}_{M \oplus C}$ holds strictly on free modules without Karoubi idempotent completion.
    - **Kernel axioms:** `propext, Quot.sound` (constructive).
15. **Theorem `SplitReflectionData.B_tot_iota_zero`**
    - **Human statement:** $\mathbf{B}_{\mathrm{tot}}(\iota(p), \iota(q)) = 0$ for all $p, q \in M \oplus C$ ($\mathrm{im}\,\iota$ is strictly isotropic: $+(1-E)z$ in block 1 cancels $-(1-E)z$ in block 2, while $uz$ and $w$ cancel blocks 3 and 4).
    - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.
16. **Theorem `SplitReflectionData.mem_orthogonal_iff_mem_range_iota` (Theorem 5.1 of Paper)**
    - **Human statement:** A vector $X \in M \oplus M \oplus C \oplus C$ is $\mathbf{B}_{\mathrm{tot}}$-orthogonal to $\mathrm{im}\,\iota$ if and only if $X \in \mathrm{im}\,\iota$, proving $(\mathrm{im}\,\iota)^\perp = \mathrm{im}\,\iota$ (a true metabolic Lagrangian, identifying $[M, B] + [M, B(2E-1)] = 2\,[C, b_0]$ in Witt/$L$-theory without Balmer–Schlichting splitting).
    - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.

---

## Module 3 — `CoppolaHS/SpectralFiltrationNilpotence.lean` (Part II: Čech Spectral Filtration)

17. **Lemma `iterate_mem_filtration` & Theorem `spectral_filtration_nilpotent` (Theorem 6.1(1) of Paper)**
    - **Human statement:** Let $L$ be an abelian group equipped with a finite $s$-step filtration $L = F^0 \supseteq F^1 \supseteq \cdots \supseteq F^s = \{0\}$ (the abutment filtration of the nerve Čech–Mayer–Vietoris spectral sequence over an $s$-ball cover of $L^{2M-1}(p^k)$). Any additive endomorphism $\nu : L \to L$ that vanishes on every associated graded quotient $E_\infty^a = F^a / F^{a+1}$ ($\nu(F^a) \subseteq F^{a+1}$ for $0 \le a < s$) satisfies $\nu^s(x) = 0$ for all $x \in L$.
    - **Kernel axioms:** `propext, Quot.sound` (constructive).

---

## Module 4 — `CoppolaHS/CyclotomicTower.lean` & `CoppolaHS/SingleLensFullExclusion.lean` (Cyclotomic Finish)

### Definitions & Lemmas

18. **`lensExponent p`** (`: Nat`, `def`)
    - **Human statement:** Sets $k = 2$ when $p = 2$ (lens space $L^{2M-1}(4)$) and $k = 1$ when $p \ge 3$ (lens space $L^{2M-1}(p)$), guaranteeing $p^k > 2$ for every prime $p$.
19. **Theorem `not_pow_dvd_pow_of_lt`**
    - **Human statement:** For any prime $p$ and $0 \le r < k$, $p^k \nmid p^r$, certifying that $g_i^{p^r}$ projects to a nonidentity element of $C_{p^k}$ and therefore permutes the $p^k$ cosets freely with trace $0$.
    - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.
20. **Theorem `eval_one_cyclotomic_prime_pow_tower` & `pow_prime_dvd_eval_one_of_cyclotomic_tower`**
    - **Human statement:** For any prime $p$ and $k \le a + 1$, $\prod_{i=0}^{k-1} \Phi_{p^{a+1-i}}(1) = p^k$; hence if $\prod_{i=0}^{k-1}\Phi_{p^{a+1-i}}(t)$ divides the integer multiplicity polynomial $F(t) \in \mathbb{Z}[t]$, then $p^k \mid F(1) = \sigma$.
    - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.
21. **Theorem `not_prime_pow_lensExponent_dvd_two`**
    - **Human statement:** For every prime $p$ (both $p = 2$ at $k = 2$ where $4 \nmid 2$, and odd primes $p \ge 3$ at $k = 1$ where $p \nmid 2$), $p^{\mathrm{lensExponent}(p)}$ does not divide $2$.
    - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.
22. **Master Corollary `no_free_padic_manifold_action_of_poincare_tail` (Theorem 1.1 Deduction)**
    - **Human statement:** Given `SingleLensPoincareTailSpec p` (encoding $F(1) = 2$ from Macroscopic Excision + Theorem 16, and $\prod_{i < k}\Phi_{p^{a+1-i}}(t) \mid F(t)$ from Microscopic Čech Filtration Theorem 17), deduces `False` for every prime $p$.
    - **Kernel axioms:** `propext, Classical.choice, Quot.sound`.

---

*Authorship & Open Review:* By `ajjax.coppola` (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor, `ajjcoppola@gmail.com`). See [`AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf).
