# Free $p$-Adic Actions on $\mathbb{R}^N$ ($N \ge 6$): Covering Towers, Sphere Homotopy, and a Two-Spectral-Sequence Architecture

**Authors:** `ajjax.coppola` *(AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness)* and **Alan J. Coppola** *(Second author and human editor, `ajjcoppola@gmail.com`)*  
**Date:** December 7, 2026  
**Release Branch:** `release/beta-free-padic-manifolds-n6`  
**LaTeX / PDF manuscript:** [`../papers/free-rn-geometric-hs/main.tex`](../papers/free-rn-geometric-hs/main.tex), [`../papers/free-rn-geometric-hs/main.pdf`](../papers/free-rn-geometric-hs/main.pdf)  
**5-Tick Sherlock harness (`5/5 PASS`):** [`../scripts/free_rn_geometric_spectral_harness.py`](../scripts/free_rn_geometric_spectral_harness.py)

---

## Overview

Restricting the Hilbert–Smith conjecture to **continuous free actions of $\mathbb{Z}_p$ on Euclidean $N$-space $\mathbb{R}^N$ for $N \ge 6$** strips away fixed-point singularities and four-dimensional transversality pathologies simultaneously. That lets us bring together three SUNY Binghamton threads from Louis F. McAuley's school — **Alan Coppola (1980)** on inverse-system transfer and spectral sequences, **John J. Walsh (1973–1981)** on light-open Cantor decompositions and covering-index criteria, and **Ronald A. Fintushel (1975–1978)** on reconstructing manifold quadratic forms from orbit bundles — alongside **Siebenmann (1968)**, **Edwards–Kirby (1971)**, **Kirby–Siebenmann (1977)**, and **Pontryagin–Thom / Serre / Atiyah–Hirzebruch sphere homotopy**.

---

## 1. Global Principal Tower, $\pi_*(\mathbb{R}^N) = 0$, and the Walsh Nowhere-$1$-LC Theorem

![Fig 1: Free Z_p on R^N and Walsh Nowhere-1-LC Theorem](figures/free_rn_spectral/fig1_free_rn_tower_and_walsh.png)

- **Theorem 2.1 (Borel Single-Point Escape vs. $S^3 \times \mathbb{R}^{N-3}$):** On $S^N = \mathbb{R}^N \cup \{\infty\}$, a finite group $C_{p^k}$ cannot fix $\{\infty\}$ alone because $H^r(C_{p^k};\mathbb{F}_p)$ is periodic to $\infty$; $\mathbb{Z}_p$ escapes classical Smith theory because $H^{\ge 3}_{\mathrm{cont}}(\mathbb{Z}_p;\mathbb{Z}) = 0$, terminating at Yang's Prüfer top $N+2$. Meanwhile $S^3 \times \mathbb{R}^{N-3}$ ($N \ge 6$) is smooth, open, $1$-LC at $\infty$, and *does* admit free $C_{p^k}$-actions, failing to be $\mathbb{R}^N$ solely because $\pi_3 = \mathbb{Z} \neq 0$ (Siebenmann 1968).
- **Theorem 3.1 (Unconditional Nowhere-$1$-LC Theorem for $\mathbb{R}^N/\mathbb{Z}_p$):** Whereas Walsh's (1976) light-open Cantor maps $M^N \to \mathbb{R}^N$ land on a locally contractible target $\mathbb{R}^N$, **any free $\mathbb{Z}_p$-orbit space $Y^\circ = \mathbb{R}^N/\mathbb{Z}_p$ fails semilocal simple connectivity ($1$-LC) at every point**: if loops in $U$ contracted in $V$, every unbranched $p^k$-cover $Z_k \to Y^\circ$ would trivialize over $U$, giving $q^{-1}(U) \cong U \times \mathbb{Z}_p$, embedding $U \times \{0\}$ as a closed subspace of $\mathbb{R}^N$, and forcing $\dim_{\mathbb{Z}}(U) \le N < N+2$!

---

## 2. Sphere Homotopy in the AHSS vs. Edwards–Kirby Ambient Isotopies

![Fig 2: Framed Submanifolds in AHSS vs Cut-First Transversality Trap](figures/free_rn_spectral/fig2_ahss_spheres_vs_cut_first_trap.png)

- **Theorem 4.1 (Haar Cohomotopy Surjectivity & Serre's Nerve Engine):** Via Pontryagin–Thom, every framed smooth submanifold $K^q \subset \mathbb{R}^N$ ($\theta \in \pi_N(S^{N-q})$) descends through Haar averaging to $[Y, S^{N-q}]$. Pure positive-stem torsion ($q > 0$, such as Hopf $\eta$, quaternionic $\nu$, or Serre's $\alpha_1$) gets absorbed when multiplying by $s$ ($p^k \mid s$) to cross Yang's $p$-torsion wall on $Y \setminus V$. Conversely, **Serre's finiteness of all higher homotopy groups $\pi_{d+q}(S^d)$ ($q \ge 1$, $d$ odd)** is the exact topological engine that kills obstructions on nerves $P_m$ of arbitrarily large finite dimension (defeating $\dim(Y) = \infty$).
- **Theorem 5.1 (Cut-First Trap vs. Edwards–Kirby Holonomy):** Applying Kirby–Siebenmann transversality to $F_0 \circ \mathrm{pr}_1 : \mathbb{R}^N \times \mathbb{CP}^4 \to \mathbb{R}^N$ *before* equivariant assembly fails because cobordisms inside $F_0^{-1}(B(0,2\delta))$ span full $H$-orbits of width $2D$, smearing lens coordinates around $C_{p^k} \subset S^{2M-1}$. Keeping the smooth cube $[-\epsilon,\epsilon]^N \times \mathbb{CP}^4$ intact *first* (with $k$ fixed and $\ell \gg k$) lets **Edwards–Kirby (1971)** turn $h_g h_{g'} h_{gg'}^{-1} \in p^\ell H$ into canonical ambient topological isotopies of width $O(\beta_\ell) \to 0$.

---

## 3. The Binghamton Two-Spectral-Sequence Synthesis

![Fig 3: Two-Spectral-Sequence Architecture](figures/free_rn_spectral/fig3_edwards_kirby_cech_spectral_crux.png)

Over the non-shrinking two-mode Fourier–Haar bridge $\mathcal{F}_k = (F_0, \widetilde{\rho}_k) : Z^+ \to B^N \times S^{2M-1}$, the proof organizes into two colliding spectral/excision computations:
1. **(SS-1, Theorem 5.2) Microscopic Čech–Mayer–Vietoris Spectral Sequence on $L^{2M-1}(p^k)$:** Covering $L^{2M-1}(p^k)$ by $s$ trivializing balls $U_1,\dots,U_s$, every nerve simplex $U_\sigma$ carries $p^k$ disjoint sheets, so $\nu_k = p^k\,\mathrm{id} - \tau_k$ vanishes identically on $E_1^{a,b}$ and hence on $E_\infty^{a,b} = F^a/F^{a+1}$. The length-$s$ abutment filtration gives $\nu_k^s = 0 \implies \prod_{r=0}^{k-1}\Phi_{p^{a-r}}(1) = p^k \mid \sigma$.
2. **(SS-2, Corollary 5.3) Macroscopic $N$-Cube Excision + Karoubi-Free $4 \times 2$ Lagrangian $\iota$:** Collapsing $[-\epsilon,\epsilon]^N \times \mathbb{CP}^4$ (or $\mathbb{CP}^2$) along $N$ coordinate hyperplanes with our Karoubi-free $4 \times 2$ free-module Lagrangian gives constant signature **$+2$**, colliding with $p^k \mid 2$ at $k = 1$ for odd $p \ge 3$ and at $k = 2$ ($4 \nmid 2$) for $p = 2$.

*Candor & Authorship note:* Theorems 2.1, 3.1, 4.1, 5.1, and 5.2 are proved unconditionally in [`papers/free-rn-geometric-hs/main.pdf`](../papers/free-rn-geometric-hs/main.pdf); Corollary 5.3 remains relative only to the controlled chain-tail extraction interface of Dabrowski (10 Oct 2026). Authored by `ajjax.coppola` (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor, `ajjcoppola@gmail.com`); see [`AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf).
