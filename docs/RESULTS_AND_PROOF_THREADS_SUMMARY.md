# Summary of Actual Results and Their Proof Threads

**Authors:** `ajjax.coppola` *(AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness)* and **Alan J. Coppola** *(Second author and human editor, `ajjcoppola@gmail.com`)*  
**Date:** December 7, 2026  
**Repository:** https://github.com/ajjcoppola/hilberts-5th-oai  
**PDF edition:** [`RESULTS_AND_PROOF_THREADS_SUMMARY.pdf`](RESULTS_AND_PROOF_THREADS_SUMMARY.pdf)

---

## Purpose and Candor Rule

In autumn 2026, two preprints — OpenAI (September 23, 2026) and A. Dabrowski (October 8, 2026) — proposed proofs of the Hilbert–Smith conjecture in every finite dimension via quadratic signature invariants. Neither preprint has yet undergone peer-reviewed community consensus, and both rely on heavy categorical machinery at their core.

This summary states plainly **what we have actually proved**, **how each proof works**, and **what remains conditional or open**. Every statement below is placed into one of three strict buckets:

1. **Unconditional Theorems (U1–U9):** Proved from scratch in our manuscripts and verified computationally (with core arithmetic already formalized in Lean 4). None of U1–U9 assumes that the 2026 preprints are correct.
2. **Relative Exclusion Theorems (R1–R3):** Proved rigorously *assuming* specific named engines from the 2026 topological-manifold manuscripts.
3. **Open Problems (O1–O2):** Exact geometric/topological frontiers isolated for collaboration.

---

## Part I — Nine Unconditional Theorems and Their Proof Threads

### U1. The Orbit Space $\mathbb{R}^N / \mathbb{Z}_p$ Is Nowhere Semilocally Simply Connected ($1$-LC)
- **Source:** `papers/free-rn-geometric-hs/main.pdf`, Theorem 3.1.
- **Statement:** For any continuous free action of the $p$-adic integers $\mathbb{Z}_p$ on $\mathbb{R}^N$ ($N \ge 1$), the orbit space $Y^\circ = \mathbb{R}^N / \mathbb{Z}_p$ fails semilocal simple connectivity at every point. This separates $\mathbb{Z}_p$-orbit maps sharply from John Walsh's (1976) light-open Cantor decompositions $M^N \to \mathbb{R}^N$, whose target $\mathbb{R}^N$ is locally contractible everywhere.
- **Proof thread:**
  Suppose $Y^\circ$ were $1$-LC at $y_0$. Choose path-connected neighborhoods $y_0 \in U \subset V \subset Y^\circ$ so every loop in $U$ contracts in $V$. Because $\mathbb{Z}_p$ acts freely on $\mathbb{R}^N$, every intermediate quotient $r_k : Z_k = \mathbb{R}^N/(p^k\mathbb{Z}_p) \to Y^\circ$ is an unbranched $p^k$-sheeted covering map, which therefore trivializes compatibly over $U$: $r_k^{-1}(U) \cong U \times C_{p^k}$. Taking the inverse limit over $k$ gives $q^{-1}(U) \cong U \times \mathbb{Z}_p$. Then $U \times \{0\}$ sits as a closed subset inside the open Euclidean $N$-manifold $q^{-1}(U) \subset \mathbb{R}^N$, forcing integral cohomological dimension $\dim_{\mathbb{Z}}(U) \le N$ and contradicting C. T. Yang's theorem $\dim_{\mathbb{Z}}(U) = N + 2$.

### U2. Higher-Dimensional Pardon Urysohn Shells and the Smooth $4$-Manifold Fixed-Point Counterexample
- **Source:** `papers/fourier-haar-geometric-crux/main.pdf`, Theorems 2.1 and 2.2.
- **Statement:**
  1. John Pardon's 2013 two-scale hull $Z = K \cup L$ and Haar-invariant metric $d_{\mathrm{inv}}$ extend to every dimension $N \ge 3$ to produce strictly $\mathbb{Z}_p$-invariant Urysohn level sets $\Sigma_t \subset V_\epsilon - Z$ on whose first Čech cohomology $\check{H}^1(\Sigma_t;\mathbb{Z})$ the group acts nontrivially.
  2. Yet for every odd prime $p$, the smooth closed $4$-manifold $\Sigma^4 = \mathbb{CP}^2 \#_{C_p} (S^1 \times S^3)^{\# p}$ carries a smooth $C_p$-action that acts nontrivially on $H^1(\Sigma^4;\mathbb{Z})$ while fixing $H_2(\Sigma^4;\mathbb{Z}) \cong \mathbb{Z}$ with unimodular intersection form $\langle +1 \rangle$ (signature $+1 \notin p\mathbb{Z}$).
- **Proof thread:**
  For (1), cover $\mathbb{R}^N$ by the closed invariant sublevel/superlevel bands $A_- = \Phi_{\mathrm{Ur}}^{-1}([0, t+\delta])$ and $A_+ = \Phi_{\mathrm{Ur}}^{-1}([t-\delta, 1])$; vanishing of $\check{H}^1(\mathbb{R}^N;\mathbb{Z})$ makes $\check{H}^1(A_-;\mathbb{Z}) \hookrightarrow \check{H}^1(A_- \cap A_+;\mathbb{Z})$ equivariantly injective for all $\delta > 0$, and direct limit as $\delta \downarrow 0$ yields nontrivial action on $\check{H}^1(\Sigma_t;\mathbb{Z})$. For (2), let $C_p$ act on $\mathbb{CP}^2$ via $[z_0 : \zeta_p z_1 : \zeta_p^2 z_2]$ (isotopic to $\mathrm{id}$ in $U(3)$, fixing $H_2 = \langle +1 \rangle$) and equivariantly attach $p$ copies of $S^1 \times S^3$ along one free orbit. Three isolated fixed points on $\mathbb{CP}^2$ balance the Atiyah–Singer $G$-signature formula ($-\sum \cot(a_m\pi/p)\cot(b_m\pi/p) = 1$). Excising fixed points of $p^{k-1}H$ is therefore geometrically mandatory in dimension $\ge 4$.

### U3. The Multi-Mode Fourier–Haar Lens Map $\mathcal{F}_k : Z^+ \to B^n \times S^{2M-1}$
- **Source:** `papers/fourier-haar-geometric-crux/main.pdf`, Theorem 3.1.
- **Statement:** On a small chart neighborhood $Z^+ = F_0^{-1}(\overline{B(0,\rho_+)}) \subset \Omega - \mathrm{Fix}(p^{k-1}H)$, integrating smooth Euclidean bump functions $\Phi \in C^\infty_c(\mathbb{R}^n, \mathbb{R}^M)$ against both the trivial character $1$ and the character $\chi_k : H \twoheadrightarrow C_{p^k} \subset S^1$ defines a nowhere-zero $\chi_k$-equivariant second mode $F_{\chi_k}(x) = \int_H \overline{\chi_k(h)}\,\Phi(hx)\,d\mu_H(h)$, giving a joint map $\mathcal{F}_k = (F_0, F_{\chi_k}/\|F_{\chi_k}\|) : Z^+ \to \overline{B(0,\rho_+)} \times S^{2M-1}$ covering a single lens space $L^{2M-1}(p^k)$.
- **Proof thread:**
  Every closed subgroup of $H \cong \mathbb{Z}_p$ is $p^r H$ or $\{0\}$, so $x_0 \notin \mathrm{Fix}(p^{k-1}H)$ implies $H_{x_0} \subseteq p^k H$. Hence the $p^k$ compact cosets $(a + p^k H)x_0$ ($0 \le a < p^k$) are pairwise disjoint in $\mathbb{R}^n$. A smooth bump $\phi_{x_0}$ equal to $1$ on $(p^k H)x_0$ and $0$ on the remaining $p^k - 1$ cosets has $\chi_k$-Haar integral $\mu_H(p^k H) = p^{-k} > 0$ at $x_0$; a finite subcover of compact $Z^+$ makes $\|F_{\chi_k}\| > (2p^k)^{-1} > 0$ everywhere.

### U4. Single-Lens $p^k$-Divisibility and Its Čech–Mayer–Vietoris Spectral Sequence Proof
- **Source:** `papers/fourier-haar-geometric-crux/main.pdf`, Theorem 4.1; `papers/free-rn-geometric-hs/main.pdf`, Theorem 5.2; Lean module `lean/CoppolaHS/CoppolaHS/CyclotomicTower.lean`.
- **Statement:** Over a single lens space $L^{2M-1}(p^k) = S^{2M-1}/C_{p^k}$ covered by $s$ trivializing closed balls $U_1,\dots,U_s$, the endomorphism $\nu_k = p^k\,\mathrm{id} - \mathbb{Q}[C_{p^k}] \otimes (-)$ vanishes identically on the $E_1$-page of the nerve Čech–Mayer–Vietoris spectral sequence, forcing $\nu_k^s = 0$ on the abutment $L_4(\mathcal{A}_{\mathbf{G}}(T_k))$ and $p^k \mid \sigma(V_i, b_i)$ for every extracted form $(V_i, b_i)$.
- **Proof thread:**
  Over each nerve intersection $U_\sigma \subset U_{\min\sigma}$, the $C_{p^k}$-cover splits into $p^k$ disjoint sheets, giving a zero-propagation orthogonal isometry $\mathbb{Q}[C_{p^k}] \otimes (-) \cong \mathrm{id}^{\oplus p^k}$, so $\nu_k = 0$ on $E_1^{a,b}$ and hence on $E_\infty^{a,b} = F^a/F^{a+1}$. Across an $s$-step filtration, $\nu_k^s = 0$. For $G_i = C_{p^{a_i}}$ ($a_i \ge k$), every power $g_i^{p^r}$ ($0 \le r < k$) acts freely on $C_{p^k}$ with trace $0$, so the signature polynomial $F(t) \in \mathbb{Z}[t]$ vanishes at $\zeta_{p^{a_i - r}}$ for all $0 \le r < k$. By Gauss's lemma, $\prod_{r=0}^{k-1}\Phi_{p^{a_i-r}}(t) \mid F(t)$, and evaluating at $t=1$ gives $p^k \mid F(1) = \sigma(V_i, b_i)$.

### U5. Karoubi-Free Reflection and the Explicit $4 \times 2$ Free-Module Lagrangian $\iota$
- **Source:** `papers/fourier-haar-geometric-crux/main.pdf`, Theorem 5.1.
- **Statement:** Given a homotopy idempotent $E : \mathcal{C} \to \mathcal{C}$ ($E^2 \simeq E$, $E\Phi \simeq \Phi E^\vee$) on a free group-ring complex $\mathcal{C} = C \otimes \mathbb{Q}[G]$, the reflection sum $\widetilde{\mathfrak{d}} = [\mathcal{C}, \Phi/2] + [\mathcal{C}, \Phi_{\mathrm{refl}}/2]$ ($\Phi_{\mathrm{refl}} = \frac{1}{2}((2E-1)\Phi + \Phi(2E^\vee - 1))$) defines a symmetric Poincaré class directly on free modules without Karoubi completion or Balmer–Schlichting splitting, and an explicit $4 \times 2$ free-module Lagrangian $\iota : \mathcal{C}\oplus C \to \mathcal{C}^2 \oplus C^2$ identifies its scalar image with $2\,[C, q^{-1}\phi/2]$ (ordinary signature $+2$ after $\mathbb{CP}^2$ or $\mathbb{CP}^4$ slicing).
- **Proof thread:**
  Since $(2E-1)^2 = 1 + 4(E^2 - E) \simeq 1$, $\Phi_{\mathrm{refl}}$ is homotopy-invertible on $\mathcal{C}$ itself. After forgetting equivariance ($E = vu$, $uv = 1_C$, $b_0 = q^{-1}b_C$), setting $\iota(z,w) = (z,\, (1-vu)z + vw,\, uz,\, w)$ gives strict left inverse $\pi_{\mathrm{left}}(x_1,x_2,c_3,c_4) = (x_1,c_4)$, exact isotropy $\iota^T \mathbf{B}\iota = 0$ (the $(1-E)z$ forms $+\Phi$ and $-\Phi$ cancel identically), and $(\mathrm{im}\,\iota)^\perp = \mathrm{im}\,\iota$. By Sylvester's law of inertia ($q^{-1} > 0$), the two surviving copies of $q^{-1}\phi_{\mathbb{CP}^2}$ have signature $+1 + 1 = +2$.

### U6. Haar Cohomotopy Surjectivity, Torsion Absorption, and Serre's Odd-Sphere Nerve Engine
- **Source:** `papers/free-rn-geometric-hs/main.pdf`, Theorem 4.1.
- **Statement:** Every framed smooth submanifold $K^q \subset \mathbb{R}^N$ ($\theta \in \pi_N(S^{N-q})$, $0 \le q \le N-2$) descends through Haar averaging to $[Y, S^{N-q}]$. Pure positive-stem torsion ($q \ge 1$) is annihilated when multiplying by $D_s$ ($p^k \mid s$) to clear Yang's $p$-torsion on $Y - V$, whereas Serre's finiteness of $\pi_{d+q}(S^d)$ ($q \ge 1$, $d$ odd) makes the odd-sphere telescope an Eilenberg–MacLane space $K(\mathbb{Q}, d)$ capable of killing obstructions across nerves of arbitrarily large dimension (defeating $\dim(Y) = \infty$).
- **Proof thread:**
  Uniform continuity of the Pontryagin–Thom collapse $P_\theta : S^N \to S^{N-q} \subset \mathbb{R}^{N-q+1}$ lets Haar averaging stay within $1/2$ of $S^{N-q}$; radial projection gives $a_\theta : Y \to S^{N-q}$. On $p$-primary stems of exponent $p^u$, degree-$s$ maps with $p^k \mid s$ ($k > u$) act trivially on the associated graded Postnikov tower, killing $\theta_{(p)}$; conversely, finiteness of $\pi_j(S^d)$ ($j > d$ odd) ensures compact images in the degree telescope retract to a finite stage $D_s$.

### U7. Cut-First Transversality Trap vs. Edwards–Kirby Ambient Isotopies on $\mathbb{R}^N$ ($N \ge 6$)
- **Source:** `papers/free-rn-geometric-hs/main.pdf`, Theorem 5.1.
- **Statement:** Applying Kirby–Siebenmann topological transversality to $F_0 \circ \mathrm{pr}_1 : \mathbb{R}^N \times \mathbb{CP}^4 \to \mathbb{R}^N$ *before* equivariant assembly fails because cobordisms in $F_0^{-1}(B(0,2\delta))$ span full $H$-orbits and smear lens coordinates across $C_{p^k} \subset S^{2M-1}$; keeping $[-\epsilon,\epsilon]^N \times \mathbb{CP}^4$ intact first ($k$ fixed, $\ell \gg k$) turns every holonomy mismatch $h_g h_{g'} h_{gg'}^{-1} \in p^\ell H$ into a canonical Edwards–Kirby ambient topological isotopy of width $O(\beta_\ell) \to 0$.
- **Proof thread:**
  Because $F_0$ is constant on $H$-orbits, $F_0^{-1}(0)$ contains whole orbits along which $\widetilde{\rho}_k$ sweeps all $p^k$ phases regardless of $\delta$. Conversely, Edwards–Kirby (1971) proves local contractibility of proper embeddings $\mathcal{I}(B(0,3), \overline{B(0,2)}; \mathbb{R}^N)$ at the inclusion, deforming $k_{g,g'} \in p^\ell H$ canonically to $\mathrm{id}$ with uniform drift $\to 0$ as $\beta_\ell \to 0$.

### U8. Borel Single-Point Escape, the $S^3 \times \mathbb{R}^{N-3}$ Gate, and the McAuley (2001) Nerve Break
- **Source:** `papers/free-rn-geometric-hs/main.pdf`, Theorem 2.1; `papers/padic-homology-manifolds/main.pdf`, Corollary 2.3.
- **Statement:** Finite $C_{p^k}$ cannot fix $\{\infty\} \in S^N$ alone because $H^r(C_{p^k};\mathbb{F}_p)$ is periodic to $\infty$, whereas $\mathbb{Z}_p$ halts at degree $N+2$; $S^3 \times \mathbb{R}^{N-3}$ ($N \ge 6$) is $1$-LC at $\infty$ and admits free $C_{p^k}$-actions, isolating $\pi_3 \neq 0$ via Siebenmann (1968). In McAuley's 2001 manuscript (`arXiv:math/0103215v8`), interposing an order-$(n+1)$ refinement $U^m$ of a saturated cover breaks $A_p$-equivariance on the $n$-skeleton precisely because $\dim_{\mathbb{Z}}(M/A_p) = n + 2$ forces $(n+1)$-chain transfer boundaries.
- **Proof thread:** Direct comparison of finite-group vs. inverse-limit Borel spectral sequences, Siebenmann's end characterization of $\mathbb{R}^N$, and Smith–Yang transfer cocycles in degree $n+1$.

### U9. Homology-Manifold Counterexamples (HM-1, HM-2), Quinn-Index Obstruction, and Simplicial Inverse-Limit No-Go
- **Source:** `papers/padic-homology-manifolds/main.pdf`, Proposition 3.1, Theorem 4.1, Theorem 6.1; Lean modules `QuinnIndex.lean`, `DranishnikovHM6.lean`.
- **Statement:**
  1. Dropping $clc_{\mathbb{Z}}$/$\mathbb{F}_p$-regularity (HM-1) or local homology at a shrinking-necklace junction (HM-2) produces explicit faithful continuous $\mathbb{Z}_p$-actions.
  2. Single-$p$ signature divisibility ($\Phi_{p^a}(1) = p \mid \sigma$) fails to rule out $\mathbb{Z}_p$-actions on non-resolvable Bryant–Ferry–Mio–Weinberger ENR $\mathbb{Z}$-homology manifolds whenever an odd prime $p$ divides the Quinn index $I(X) \equiv 1 \pmod 8$ (e.g. $I(X) = 9, p = 3$).
  3. Bounded-dimension simplicial inverse limits $\varprojlim (E_i, \pi_i)$ with free step-kernel $C_p$ on regular bonding fibers cannot produce a connected locally connected cohomology manifold (Cantor fibers fail $lc^0$; acyclic finite subcomplexes violate Lefschetz/Euler $1 = \chi(F_x) \equiv 0 \pmod p$ and Smith's theorem; positive-cycle fibers destroy local $H_n$).
- **Proof thread:** Explicit shrinking-sphere bouquet construction; cyclotomic evaluation $\Phi_{p^a}(1) = p$; and finite-complex Euler characteristic $\chi(F_x) = p\,\chi(F_x/C_p)$ modulo $p$.

---

## Part II — Relative Exclusion Theorems (Conditional on Named 2026 Engines)

| ID | Statement | What Is New Here | Named External Dependency |
|----|-----------|------------------|---------------------------|
| **R1** | No faithful continuous $\mathbb{Z}_p$-action on connected polyhedral $L$-homology $n$-manifolds (HM-3) or connected $\mathbb{F}_p$-cohomology manifolds with $X_{\mathrm{man}} \neq \varnothing$ (HM-4) | Dense connected invariant open manifold stratum $X - |K^{(n-2)}|$; Conner–Floyd/Smith Newman chart reduction | OpenAI (2026) Thm 1.2 *or* Dabrowski (2026) Thm 1.1 on topological manifolds |
| **R2** | No faithful continuous $\mathbb{Z}_p$-action on nowhere-Euclidean compact ENR $\mathbb{Z}$-homology $n$-manifolds (HM-5, any $I(X) \neq 0$) | Idempotent-complete $\mathcal{T}(S^d)$ ENR retract summand + Alexander duality slide ($4 I(X)/p^k$), *or* single-lens $p^k \mid 2 I(X)$ | OpenAI sheaf Witt lattice (`02–04.tex`) *or* Dabrowski controlled carriers + BFMW $\varepsilon$-Poincaré models |
| **R3** | No continuous free $\mathbb{Z}_p$-action on $\mathbb{R}^N$ ($N \ge 6$) for any prime $p$ (odd $p$ at $k=1$; $p=2$ at $k=2$ via $4 \nmid 2$) | Non-shrinking Fourier–Haar lens map $\mathcal{F}_k$, Čech–MV spectral sequence nilpotence, and Karoubi-free $4 \times 2$ Lagrangian $\iota$ (eliminating Balmer–Schlichting & Karoubi completion) | Controlled chain-carrier compression & sequence-tail extraction (`HSproof.tex` §§3, 7, 9–10, 12) |

---

## Part III — Open Frontiers Isolated for Co-Authors

1. **O1 — Continuous $clc_{\mathbb{Z}}$ Poincaré Glue on Class HM-6 ($\dim_{\mathbb{Z}} X = n < \infty$, $\dim X = \infty$):**
   Bounded-dimension towers are blocked by U9, and ENR arguments do not touch infinite-covering-dimension spaces. Our Borel-join Edwards–Walsh + Williams splicing architecture (`scripts/hm6_equivariant_ew_harness.py`, `lean/CoppolaHS/CoppolaHS/DranishnikovHM6.lean`) passes all finite-stage algebraic gates (G0–G4), leaving one open geometric question: can local degree-$n$ $clc_{\mathbb{Z}}$ Poincaré duality be glued continuously across simplex boundaries over Yang's $(n+2)$-dimensional orbit space?
2. **O2 — Pure High-Dimensional ($N + 8 \ge 14$) Topological Surgery Replacement for Chain-Tail Extraction:**
   In R3, Theorem U7 already gives canonical Edwards–Kirby ambient topological isotopies $\Psi_t^{g,g'} \in \mathrm{Homeo}(\mathbb{R}^N)$ of width $O(\beta_\ell) \to 0$, and U5 eliminates Karoubi idempotent splitting. Can controlled topological surgery in dimension $\ge 14$ turn $\Psi_t^{g,g'}$ directly into compact manifold cobordisms over $L^{2M-1}(p^k)$, removing rational sequence-tail extraction (and its $K_{-m}(\mathbb{Q}[G_i]) = 0$ input) altogether?

---

*Authorship & Open Review:* By `ajjax.coppola` (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor, `ajjcoppola@gmail.com`). See [`AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf).
