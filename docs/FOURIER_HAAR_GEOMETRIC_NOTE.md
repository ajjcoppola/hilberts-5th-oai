# Fourier–Haar Lens Modes, Fixed-Point Excision, and a Karoubi-Free Reflection for the Hilbert–Smith Signature Crux

**Authors:** `ajjax.coppola` *(AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness)* and **Alan J. Coppola** *(Second author and human editor, `ajjcoppola@gmail.com`)*  
**Date:** December 7, 2026  
**LaTeX / PDF edition:** [`../papers/fourier-haar-geometric-crux/main.tex`](../papers/fourier-haar-geometric-crux/main.tex), [`../papers/fourier-haar-geometric-crux/main.pdf`](../papers/fourier-haar-geometric-crux/main.pdf)  
**Verification script (`5/5 PASS`):** [`../scripts/fourier_haar_geometric_note_checks.py`](../scripts/fourier_haar_geometric_note_checks.py)

---

## Why this note exists

Two manuscripts from autumn 2026 — OpenAI (September 23, 2026) and A. Dabrowski (October 8, 2026) — attack the Hilbert–Smith conjecture in every finite dimension through quadratic signatures rather than John Pardon's 2013 three-manifold surface argument. Both bury their geometric turning point inside heavy categorical machinery: derived-category sheaf Witt groups in OpenAI, and Balmer–Schlichting triangulated idempotent splitting inside Karoubi-completed asymptotic sequence categories in Dabrowski.

This research note proves **four unconditional mathematical results** that answer two direct geometric questions:
1. *What happens to Pardon's 2013 three-manifold strategy in dimension four and higher if we move around minimal-surface singularities and Nielsen realization?*
2. *Once fixed points are excised on a small chart ball, can Haar integration go beyond ordinary degree to embed the microscopic $p$-adic cosets into a classical lens space, and can Karoubi / Balmer–Schlichting idempotent splitting be eliminated?*

![Fig 7: Overview of the four new geometric crux results](figures/pardon_blend/fig7_fourier_haar_and_4manifold_trap.png)

---

## Result 1 — Higher-dimensional Pardon Urysohn shells vs. the smooth 4-manifold fixed-point trap

- **What survives from Pardon in every dimension $N \ge 3$ (Theorem 2.1):**
  Pardon's two-scale compact hull $Z = K \cup L \subset B(0,1) \subset \mathbb{R}^N$ and the Haar-averaged metric $d_{\mathrm{inv}}(x,y) = \int_H \|hx - hy\|\,d\mu_H(h)$ work in **every** dimension $N \ge 3$ without minimal surfaces or triangulations. Using the $H$-invariant Urysohn function
  \[
  \Phi_{\mathrm{Ur}}(x) = \frac{d_{\mathrm{inv}}(x,Z)}{d_{\mathrm{inv}}(x,Z) + d_{\mathrm{inv}}(x, \mathbb{R}^N \setminus V_\epsilon)},
  \]
  every compact level set $\Sigma_t = \Phi_{\mathrm{Ur}}^{-1}(t)$ ($0 < t < 1$) is **strictly $H$-invariant**, separates $Z$ from $\infty$, and carries a **nontrivial** $H$-action on $\check{H}^1(\Sigma_t;\mathbb{Z})$ (by Čech Mayer–Vietoris on $\mathbb{R}^N = \Phi_{\mathrm{Ur}}^{-1}([0, t+\delta]) \cup \Phi_{\mathrm{Ur}}^{-1}([t-\delta, 1])$).

- **Why Pardon's Step 5 fails anyway in dimension $\ge 4$, even for smooth actions (Theorem 2.2):**
  Let $C_p = \langle g \rangle$ ($p$ odd) act smoothly on $\mathbb{CP}^2$ by $g \cdot [z_0 : z_1 : z_2] = [z_0 : \zeta_p z_1 : \zeta_p^2 z_2]$ and take the equivariant connected sum along one free $C_p$-orbit with $p$ permuted copies of $S^1 \times S^3$:
  \[
  \Sigma^4 = \mathbb{CP}^2 \#_{C_p} (S^1 \times S^3)^{\# p}.
  \]
  Then $C_p$ acts **nontrivially** on $H^1(\Sigma^4;\mathbb{Z}) \cong \mathbb{Z}[C_p]$, yet $H_2(\Sigma^4;\mathbb{Z})^{C_p} \cong \mathbb{Z}$ retains the unimodular intersection form $\langle +1 \rangle$ of signature $+1 \not\equiv 0 \pmod p$! Three isolated fixed points on $\mathbb{CP}^2$ balance the Atiyah–Singer $G$-signature equation ($-\sum \cot(a_m\pi/p)\cot(b_m\pi/p) = 1$).
  **Geometric lesson:** Excising $\mathrm{Fix}(p^{k-1}H)$ before applying cyclic signature divisibility is geometrically mandatory in dimension $\ge 4$, not an artifact of algebra.

---

## Result 2 — The multi-mode Fourier–Haar map $\mathcal{F}_k : Z^+ \to B^n \times S^{2M-1}$

On a small ball around a point $x_* \notin \mathrm{Fix}(p^{k-1}H)$ with $Z^+ = F_0^{-1}(\overline{B(0,\rho_+)}) \subset \Omega \setminus \mathrm{Fix}(p^{k-1}H)$, every point $x \in Z^+$ has stabilizer $H_x \subseteq p^k H$, so its $p^k$ coset compacta $(a + p^k H)x$ ($0 \le a < p^k$) are pairwise disjoint.

Integrating smooth Euclidean bump functions $\Phi = (\phi_1,\dots,\phi_M) \in C^\infty_c(\mathbb{R}^n, \mathbb{R}^M)$ against **both** the trivial character $1$ and the character $\chi_k : H \twoheadrightarrow C_{p^k} \subset S^1$ gives:
\[
F_0(x) = \int_H hx\,d\mu_H(h) \in \mathbb{R}^n, \qquad
F_{\chi_k}(x) = \int_H \overline{\chi_k(h)}\,\Phi(hx)\,d\mu_H(h) \in \mathbb{C}^M \setminus \{0\}.
\]
Normalizing the second mode yields the joint **Fourier–Haar map** (Theorem 3.1)
\[
\mathcal{F}_k(x) = \left(F_0(x),\ \frac{F_{\chi_k}(x)}{\|F_{\chi_k}(x)\|}\right) : Z^+ \longrightarrow \overline{B(0,\rho_+)} \times S^{2M-1},
\]
which simultaneously records macroscopic degree $1$ on $B^n$ and maps the microscopic $p^k$-coset phase equivariantly into a **single** free $C_{p^k}$-sphere covering the classical lens space $L^{2M-1}(p^k) = S^{2M-1}/C_{p^k}$.

---

## Result 3 — Single-lens $p^k$-divisibility on $L^{2M-1}(p^k)$

Over a single lens space $L^{2M-1}(p^k)$, Mayer–Vietoris nilpotence of $\nu_k = p^k\,\mathrm{id} - \mathbb{Q}[C_{p^k}] \otimes (-)$ gives $(p^k - \tau_{i,k})^s [V_i, b_i] = 0$ in $L_4^p(\mathbb{Q}[G_i])$ ($G_i = C_{p^{a_i}}$, $a_i \ge k$). Because **every** power $g_i^{p^r}$ with $0 \le r < k$ projects to a nonidentity element of $C_{p^k}$ and therefore permutes $C_{p^k}$ with trace $0$, the signature polynomial $F(t) = \sum_{j=0}^{p^{a_i}-1} m_j t^j \in \mathbb{Z}[t]$ vanishes at all $k$ primitive roots $\zeta_{p^{a_i - r}}$ ($0 \le r < k$). By Gauss's lemma,
\[
\prod_{r=0}^{k-1} \Phi_{p^{a_i - r}}(t) = \sum_{c=0}^{p^k - 1} t^{c p^{a_i - k}} \ \Big|\ F(t) \quad\text{in }\mathbb{Z}[t]
\implies p^k \mid F(1) = \sigma(V_i, b_i)
\]
in one shot (Theorem 4.1) — without needing a $k$-fold product of detector spheres!

---

## Result 4 — Karoubi-free reflection & the explicit $4 \times 2$ free-module Lagrangian $\iota$

Instead of splitting Dabrowski's homotopy idempotent $E_i = q_i^{-1}\sum_{g \in G_i} A_{g,i} \otimes R_{g^{-1}}$ in the Karoubi completion $\mathrm{Kar}\,\mathcal{B}_{\mathbf{G},Z}$ via Balmer–Schlichting's theorem, Theorem 5.1 stays strictly on the **free based modules** $\mathcal{C}_i = C_i \otimes \mathbb{Q}[G_i]$ and defines
\[
\widetilde{\mathfrak{d}} = [\mathcal{C}, \Phi/2] + [\mathcal{C}, \Phi_{\mathrm{refl}}/2], \qquad
\Phi_{\mathrm{refl}} = \tfrac{1}{2}\bigl((2E - 1)\Phi + \Phi(2E^\vee - 1)\bigr).
\]
After forgetting equivariance ($E \simeq vu$, $uv \simeq 1_C$, $b_0 = q_i^{-1}\widehat{\phi}$), the explicit $4 \times 2$ free-module block map
\[
\iota = \begin{pmatrix} 1 & 0 \\ 1 - vu & v \\ u & 0 \\ 0 & 1 \end{pmatrix} : \mathcal{C} \oplus C \longrightarrow \mathcal{C} \oplus \mathcal{C} \oplus C \oplus C
\]
has strict left inverse $\pi_{\mathrm{left}} = \begin{pmatrix}1&0&0&0\\0&0&0&1\end{pmatrix}$ and is an exact metabolic Lagrangian ($\iota^T \mathbf{B}\iota = 0$ and $(\mathrm{im}\,\iota)^\perp = \mathrm{im}\,\iota$, verified over exact rationals `Fraction` on a $40 \times 40$ indefinite system in `fourier_haar_geometric_note_checks.py`). By Sylvester's law of inertia ($q_i^{-1} = p^{-a_i} > 0$), slicing $S^n \times \mathbb{CP}^2$ along $n$ equators yields ordinary signature **$+2$** at every stage $i$:
- For every **odd prime $p \ge 3$**, take $k = 1$: Theorem 4.1 forces $p \mid 2$, contradiction!
- For **$p = 2$**, take $k = 2$ on the single lens space $L^{2M-1}(4)$: Theorem 4.1 forces $4 \mid 2$, contradiction!
- For a generalized $n$-manifold of Quinn index $I(X) \neq 0$, choose $p^k > 2|I(X)|$: $p^k \mid 2 I(X)$, contradiction!

---

## Scope and candor

Theorems 2.1, 2.2, 3.1, 4.1, and 5.1 are proved unconditionally in [`main.tex`](../papers/fourier-haar-geometric-crux/main.tex). Full $p$-adic exclusion on topological $n$-manifolds remains **relative** to Dabrowski's shrinking-mesh carrier, exterior-band compression, and sequence-tail localization framework (`HSproof.tex` §§2–3, 6–10, 12). As documented in Check `C5` of `fourier_haar_geometric_note_checks.py`, the Euclidean operator norm $\|u\|_2 = \sqrt{|G_i|} = p^{a_i/2}$ grows with the group order while geometric $S^n$-propagation vanishes, explaining why propagation-only sequence categories remain essential unless norm-free finite-scale squeezing is proved uniformly in $|G_i|$.

*Authorship & Open Review:* By `ajjax.coppola` (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor, `ajjcoppola@gmail.com`). See [`AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf).
