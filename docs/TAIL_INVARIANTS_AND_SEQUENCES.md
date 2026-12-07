# Spectral Sequences, Exact Sequences, and Where Tail Invariants Live Geometrically

**Author:** Alan J. Coppola (`ajjcoppola@gmail.com`)  
**Date:** December 6, 2026  
**PDF edition:** [`TAIL_INVARIANTS_AND_SEQUENCES.pdf`](TAIL_INVARIANTS_AND_SEQUENCES.pdf)

---

## 1. Where Do Infinite "Tail Invariants" Live Geometrically?

In algebraic presentations of controlled $L$-theory, the signature tail is written as an equivalence class of integer sequences

$$
\sigma_{\mathrm{tail}}(\alpha) = [(\sigma_1, \sigma_2, \sigma_3, \dots)] \in \prod_{i=1}^\infty \mathbb{Z} \Big/ \bigoplus_{i=1}^\infty \mathbb{Z}.
$$

Taken out of context, that quotient looks purely formal. Geometrically, it is an **optical magnification ray zooming in on a Cantor orbit**.

![Geometric Meaning of Tail Invariants](figures/tail_and_sequences/fig_geometric_tail_microscope.png)

Suppose $\mathbb{Z}_p$ acts freely on an $N$-manifold $M^N$ ($N \ge 6$), restricted on a deep open subgroup $H = p^j\mathbb{Z}_p$ to a Euclidean chart $B(0,4) \subset \mathbb{R}^N$. Fix the lens-space exponent $k$ ($k=1$ for odd $p \ge 3$, $k=2$ for $p=2$), so that the $p^k$ cosets $(a + p^k H)x$ on $Z^+$ have a strictly positive minimum separation $\Delta_k > 0$.

Now examine the manifold $W = S^N \times \mathbb{CP}^2$ through a sequence of finer and finer PL triangulations $Y_1, Y_2, Y_3, \dots$ of mesh $\eta_i \downarrow 0$, paired with deeper subgroups $K_i = p^{\ell_i}H$ whose orbit blur $\beta_i \downarrow 0$ shrinks alongside $\eta_i$:

1. **Coarse Scales ($1 \le i < i_0$) — The Direct Sum $\bigoplus_{i=1}^\infty \mathbb{Z}$:**
   At coarse initial magnifications where $\eta_i + \beta_i > \Delta_k$, a single simplex or holonomy track bridges across distinct $C_{p^k}$-cosets. The $p^k$ sheets blur into overlapping clouds, and any finite-stage matrix approximation has boundary defects. Because this happens at only **finitely many** coarse magnifications $1 \le i < i_0$, all of those transient errors live in the direct sum $\bigoplus_{i=1}^\infty \mathbb{Z}$ and vanish identically in the quotient!
2. **The Resolution Threshold ($i = i_0$, where $\eta_{i_0} + \beta_{i_0} \ll \Delta_k$):**
   Once the optical resolution passes $\Delta_k$ and the exterior collar width, every simplex and every Edwards–Kirby small isotopy track stays strictly inside a single coset sheet over each trivializing ball $U_\alpha \subset L^{2M-1}(p^k)$.
3. **The Asymptotic Germ Corona ($i \ge i_0$) — Scale $\eta_i \to 0^+$:**
   For **every** finer magnification $i \ge i_0$:
   - Macroscopically, slicing $S^N \times \mathbb{CP}^2$ along its $N$ smooth coordinate equators with our Karoubi-free $4 \times 2$ reflection Lagrangian $\iota$ yields two copies of $\mathbb{CP}^2$, so $\sigma_i = +2$;
   - Microscopically, the resolved $p^k$ sheets over $L^{2M-1}(p^k)$ force $p^k \mid \sigma_i$.

Why can we not stop at a single finite mesh $i = i_0$ without passing to the sequence limit? Because at any finite $i$, the subgroup $K_i = p^{\ell_i}H \cong \mathbb{Z}_p$ is still nontrivial: it blurs points by $\beta_i > 0$ (while the Euclidean operator norm of the sheet-summing map $u = \sum_{g \in G_i} A_{g,i}$ grows as $\sqrt{|G_i|} = p^{a_i/2}$). Thus $E_i^2 - E_i$ vanishes **only in the germ limit $\eta_i, \beta_i \to 0^+$**. Placing index $i$ at position $i \in [0, \infty)$ identifies $\prod_i / \bigoplus_i$ with the **Higson–Roe / Carlsson–Pedersen corona at infinity** of the magnification ray — that is, the scale-$0^+$ germ of the manifold along its Cantor orbits.

---

## 2. The Microscopic Čech–Mayer–Vietoris Spectral Sequence and Staircase Nilpotence

![Čech–Mayer–Vietoris Grid and Filtration Staircase](figures/tail_and_sequences/fig_ss1_cech_mayer_vietoris_staircase.png)

Over the smooth lens space $L^{2M-1}(p^k) = S^{2M-1}/C_{p^k}$ covered by $s$ trivializing closed balls $\mathcal{U} = \{U_1,\dots,U_s\}$, support excision along the nerve of $\mathcal{U}$ produces the first-quadrant spectral sequence

$$
E_1^{a,b} = \bigoplus_{|\sigma| = a+1} L_b\bigl(\mathcal{A}_{\mathbf{G}, T_{U_\sigma}}(T_k)\bigr) \Longrightarrow L_{b-a}\bigl(\mathcal{A}_{\mathbf{G}}(T_k)\bigr).
$$

- **Why $E_1$ kills $\nu_k = p^k\,\mathrm{id} - \tau_k$:** Every nerve simplex $U_\sigma = \bigcap_{j\in\sigma} U_j$ sits inside $U_{\min\sigma}$, where the $C_{p^k}$-cover splits into $p^k$ positively separated compact sheets $U_\sigma \times C_{p^k}$. Tensoring with the permutation module $\tau_k = \mathbb{Q}[C_{p^k}]$ is therefore orthogonally isometric to $p^k$ copies of the identity with zero propagation, making $\nu_k = 0$ on every cell of $E_1^{a,b}$.
- **Why $E_\infty$ forces $\nu_k^s = 0$:** Because $\nu_k = 0$ on $E_1$, it vanishes on every subquotient $E_2, \dots, E_\infty$. On the abutment diagonal $b - a = 4$, the group $L_4(\mathcal{A}_{\mathbf{G}}(T_k))$ carries an $s$-step filtration $F^0 \supset F^1 \supset \cdots \supset F^s = 0$ with $F^a/F^{a+1} = E_\infty^{a, 4+a}$. Vanishing on $F^a/F^{a+1}$ means $\nu_k(F^a) \subseteq F^{a+1}$ — each application of $\nu_k$ steps down one stair, hitting $F^s = 0$ after $s$ steps (`SpectralFiltrationNilpotence.lean`).

---

## 3. Borel Cohomology vs. the Macroscopic $N$-Fold Poincaré Excision Cascade

![Borel Cohomology vs Macroscopic Excision](figures/tail_and_sequences/fig_ss2_smith_yang_vs_macro_excision.png)

Comparing the classical Smith–Yang / Borel spectral sequence with the macroscopic $L$-theory excision cascade shows why Part I had to hand the baton to Part II:
- **Borel cohomology (Left):** For a finite group $C_{p^k}$ fixing $\{\infty\} \in S^N$, the $s = N$ row over $\mathbb{F}_p$ is periodic to $\infty$, immediately contradicting $\dim(\mathbb{R}^N/C_{p^k}) = N$. For $\mathbb{Z}_p$, continuous group cohomology vanishes above degree $2$, halting at C. T. Yang's Prüfer class $\mathbb{Z}[1/p]/\mathbb{Z}$ in degree $N+2$ — a pattern realized on $\mu^N$ and Raymond–Williams compacta!
- **Macroscopic $N$-fold Poincaré excision (Right):** Starting from our Karoubi-free reflection class $\widetilde{\mathfrak{d}} = [\mathcal{C},\Phi/2] + [\mathcal{C},\Phi_{\mathrm{refl}}/2]$ on $S^N \times \mathbb{CP}^2$, $N$ successive equatorial localization boundaries step down $L_{N+4} \to L_{N+3} \to \cdots \to L_4$, landing on $\pm 2\,[\mathbb{CP}^2]$ of ordinary signature $+2$.

---

## 4. The Three Exact Sequences Connecting Geometry to Finite-Dimensional Algebra

![Three Exact Sequences](figures/tail_and_sequences/fig_es_three_exact_sequences.png)

Three exact sequences work in tandem across Part II:
1. **(ES-1) Support / Exterior Localization Exact Sequence** (`[CP95, Thm 4.2]`): Excises the exterior collar $Z$ where the cutoff homeomorphisms $\widehat{h}_g$ transition to the identity, and supplies both the microscopic Mayer–Vietoris differentials and the macroscopic equatorial boundary maps $\partial_1,\dots,\partial_N$.
2. **(ES-2) Sequence-Corona Exact Sequence:** Quotients $\prod_i L_4^p(\mathbb{Q}[G_i])$ by the finite-support ideal $\bigoplus_i L_4^p(\mathbb{Q}[G_i])$. Injectivity of $L_3(\bigoplus_i) \hookrightarrow L_3(\prod_i)$ (detected coordinatewise) makes $\partial = 0$, lifting every asymptotic class in $L_4(\mathcal{V}_{\mathbf{G}})$ to an explicit sequence of invariant rational bilinear forms $((V_i, b_i))_{i \ge 1}$.
3. **(ES-3) Rothenberg Decoration Exact Sequence** (`[Ran92]`, `[Wei13]`): Each equatorial boundary drops the $L$-theory decoration index by $1$. Because $\mathbb{Q}[C_{p^{a_i}}]$ splits by Maschke's theorem into a finite product of cyclotomic fields $\prod_{d \mid p^{a_i}} \mathbb{Q}(\zeta_d)$ (which are regular Noetherian rings), negative algebraic $K$-groups $K_{-r}(\mathbb{Q}[G_i])$ vanish for all $r \ge 1$, identifying ultimate $L_4^{\langle -\infty \rangle}(\mathbb{Q}[G_i])$ with ordinary projective symmetric forms $L_4^p(\mathbb{Q}[G_i])$.

---

*AI disclosure:* Developed by Alan J. Coppola with AI assistance in Cursor (Grok, Anthropic, and OpenAI models) under the author's direction.
