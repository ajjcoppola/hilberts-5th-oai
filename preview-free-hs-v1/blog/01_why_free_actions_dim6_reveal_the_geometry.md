# Part 1: Why Free Actions in Dimension $\ge 6$ Reveal the Geometry of the 2026 Hilbert–Smith Proofs

**Author:** Alan J. Coppola (Ph.D., SUNY Binghamton, 1980)  
**Date:** December 13, 2026  
**Companion Preprint:** [`free-hs/arxiv/main.pdf`](../free-hs/arxiv/main.pdf) · **Audit Index:** [`audits/SHERLOCK_AUDIT_INDEX.md`](../audits/SHERLOCK_AUDIT_INDEX.md) · **Lean 4 Skeleton:** [`free-hs/lean-spine/`](../free-hs/lean-spine/)

*AI assistance disclosure: AI tools inside Cursor / Grok Build assisted with drafting, diagram rendering, numerical checks, and constructing our Lean 4 algebraic verification skeleton under my mathematical direction and review.*

---

When a proof arrives packaged in 100+ modules of controlled symmetric $L$-theory, Balmer–Schlichting homotopy idempotent splitting, and asymptotic Karoubi completions, a geometric topologist naturally asks George Pólya's first question:

> *Is there a cleaner, easier subproblem where the algebra steps out of the way and the real geometric mechanism stands in plain sight?*

For the Hilbert–Smith conjecture—excluding continuous faithful actions of the $p$-adic integers $\mathbb{Z}_p$ on connected topological $N$-manifolds—there is an obvious candidate: **restrict to free actions in high dimension ($N \ge 6$).**

## Why Make the Problem Easier on Purpose?

In full generality (OpenAI, Sept. 2026; A. Dabrowski, Oct. 2026, including his helpful 49-page expanded exposition [`tail_signatures_expanded.pdf`](../audits/dabrowski-2026-10/tail_signatures_expanded.pdf)), a faithful $\mathbb{Z}_p$-action on a manifold $M^N$ may have complicated fixed-point strata and stabilizer jumps. Handling those forces an entire second layer of machinery: locating a free point, excising or compressing away from fixed-point strata, and splitting homotopy idempotents inside an idempotent-completed homotopy category $K^b(\mathrm{Kar}\,\mathcal{A})$.

To see why fixed points are genuinely dangerous in dimension $\ge 4$, look at the simplest textbook example on $\mathbb{CP}^2$: for any odd prime $p \ge 3$, the linear $C_p$-rotation
$$[z_0 : z_1 : z_2] \;\longmapsto\; [z_0 : \zeta_p z_1 : \zeta_p^2 z_2]$$
is smooth, orientation-preserving, and isotopic to the identity in $U(3)$, so its ordinary signature is $\sigma(\mathbb{CP}^2) = +1 \notin p\mathbb{Z}$. How does it escape $p$-divisibility? Exactly **three isolated fixed points** ($[1:0:0]$, $[0:1:0]$, $[0:0:1]$), whose Atiyah–Singer cotangent defects sum to $+1$.

Restricting to **free** actions in dimension $N \ge 6$ clears away two clouds at once:
1. **No fixed-point strata** — every finite quotient $C_{p^k} = \mathbb{Z}_p / p^k\mathbb{Z}_p$ acts freely everywhere on the intermediate orbit manifold, so there are zero Atiyah–Singer defect terms.
2. **No 4-dimensional surgery obstructions** — $N \ge 6$ puts the ambient chart squarely inside the Edwards–Kirby isotopy and Quinn/Ranicki controlled-topology range.

## What Stands Out Once the Clouds Clear

Once we restrict to free actions on $M^N$ ($N \ge 6$), the entire proof separates into **five geometric moves**, four of which become elementary enough to explain on a single seminar whiteboard:

1. **Covering towers & the Menger wall:** The finite quotients $E_k = M^N / (p^k \mathbb{Z}_p)$ form an inverse tower of $p^k$-sheeted regular covers converging to $M^N = \varprojlim E_k$. Yang's 1960 theorem ($\dim_{\mathbb{Z}}(Y) = N+2$) immediately forces the orbit space $Y = M^N/\mathbb{Z}_p$ to be **nowhere $1$-LC**: any small locally $1$-connected open patch $U \subset Y$ would lift to coherent covering sections and embed a Cantor slice $U \times \mathbb{Z}_p$ inside an $N$-ball $\mathbb{R}^N$, colliding $N+2 \le N$.  
   *Why this alone cannot finish the proof:* The universal Menger compactum $\mu^N$ ($N \ge 6$) admits a free $\mathbb{Z}_p$-action (Bestvina 1988, Dranishnikov 1988/1995), so nowhere-$1$-LC alone cannot distinguish a manifold from $\mu^N$. Local manifold Poincaré duality must enter.
2. **Pullback to a smooth lens space:** Instead of working directly over the wild orbit space $Y$, two-mode Fourier–Haar averaging maps a compact chart slice $C_{p^k}$-equivariantly into the smooth odd sphere $S^{2M-1}$, realizing our mod-$p^k$ cover as the strict pullback of the smooth lens-space bundle $S^{2M-1} \to L^{2M-1}(p^k)$.
3. **Ball-by-ball sheet-peeling (no spectral sequences):** Cover the compact smooth lens space $L^{2M-1}(p^k)$ by finitely many ($s$) geodesic balls $U_1, \dots, U_s$, independent of the triangulation mesh. Over each ball the cover splits into $p^k$ disjoint caps; peeling them off one by one makes the covering-defect operator satisfy $\nu_k^s = 0$, killing every off-subgroup equivariant signature trace $\operatorname{Sign}_{G_i}(g) = 0$ for $g \notin Q_i = p^k G_i$.
4. **Three diagonal cylinders instead of Karoubi completion:** Instead of splitting the orbit-averaging idempotent $E$ via Balmer–Schlichting in $K^b(\mathrm{Kar}\,\mathcal{A})$, we use the $G_i$-equivariant reflection $J = 2E - \mathrm{id}_M$ and double the form to $[M,B] + [M, B \circ J]$. An explicit $4\times 2$ free-module Lagrangian $\iota$—literally **three diagonal cylinder cobordisms**—cancels the sheet-oscillation $(1-E)M$ and leaves $2[\mathbb{CP}^2]$ with persistent signature $\sigma_i = +2$.
5. **A 3-line discrete Fourier collision:** Because $\operatorname{Sign}_{G_i}(g) = 0$ off $Q_i = p^k G_i$, the character-eigenspace integer signatures $m_j \in \mathbb{Z}$ depend only on the restriction $\chi_j|_{Q_i}$. The restriction map $\widehat{G_i} \twoheadrightarrow \widehat{Q_i}$ is $p^k$-to-$1$, so $\sigma_i = \sum m_j$ is manifestly a multiple of $p^k$—**without a single cyclotomic polynomial or Gauss's lemma**. Choosing $k=1$ for odd $p$ ($p \nmid 2$) and $k=2$ for $p=2$ ($4 \nmid 2$ over $L^{2M-1}(4)$) produces a direct contradiction in $\mathbb{Z}$ at a single finite stage $i^* = \max(i_0, i_1)$.

## Where the Hard Algebra Still Lives (Our Strict Honesty Boundary)

Radical candor matters in this area. Our preprint [`free-hs/arxiv/main.pdf`](../free-hs/arxiv/main.pdf) is **explicitly conditional on Interface 7.1 (`GeomPoincareTailSpec`)**: extracting finite-dimensional rational symmetric $G_i$-forms along shrinking triangulations $\eta_i \downarrow 0$ with a well-defined additive Witt trace $\operatorname{Sign}_{G_i}(\cdot)(g)$ over $L^{2M-1}(p^k)$.

- Everything algebraic, combinatorial, and arithmetic in Steps 1–5 above is machine-checked in our standalone zero-dependency Lean 4 skeleton [`free-hs/lean-spine/`](../free-hs/lean-spine/) (`0 sorry`, builds in 2 seconds). Manifold topology and controlled surgery are **not** formalized there.
- In our [audit addendum to Dabrowski's 49-page `tail_signatures_expanded.pdf`](../audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md), we map Interface 7.1 directly to his Foundational Theorem 5.1 (`[CP95]`, `[Ran92]`, `[Wei13]`) and Sections 9–11 & 13–15—highlighting exactly what our free $N \ge 6$ setting simplifies (bypassing Foundational Theorem 5.2 / Balmer–Schlichting) and pinpointing the exact remaining geometric prize (**Open Frontier O1**: replacing those shrinking-mesh chain models with direct high-dimensional controlled cobordisms).

---

*Next in Part 2:* **Taming Wild Orbit Spaces with Gaussian Bumps and Lens Spaces** — how a 2-mode Haar integral turns an arbitrary continuous $\mathbb{Z}_p$-action into a rigid rotation on $S^{2M-1}$.
