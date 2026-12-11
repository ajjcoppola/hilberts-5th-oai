# Sherlock Mode — Depth 4/5: Dual Inverse Limits & Replacing Cyclotomic Polynomials by 3-Line $Q_i$-Subcover Character Restriction

**Date:** December 10, 2026  
**Subproject:** `subprojects/geom-free-hs-gt6/`  
**Cross-checked against:** `free-hs-gt6/lean/FreeHSGt6/CyclotomicDivisibility.lean`, `lean/CoppolaHS/CoppolaHS/CyclotomicTower.lean`, `docs/TAIL_INVARIANTS_AND_SEQUENCES.md`

---

## Step 1: Reflect (6 candidate sources of remaining algebraic overhead)

1. **Cyclotomic polynomials $\Phi_{p^{a-r}}(t)$ and Gauss's lemma:** Feels like number theory dropped into geometric topology — can covering-tower character restriction replace it?
2. **Disconnection between the two inverse limits:** Part I uses $M = \varprojlim_k E_k$ and $H = \varprojlim_i G_i$, while Part II uses shrinking triangulations $\eta_i \downarrow 0$ and the germ quotient $\prod/\bigoplus$ — they are rarely drawn together as one dual inverse-limit engine.
3. **Under-used 2-tier covering factorization $E_{a_i} \to E_k \to Y$:** At stage $i$, $G_i = C_{p^{a_i}}$ sits over $C_{p^k} = G_i/Q_i$ with kernel $Q_i = p^k G_i \cong C_{p^{a_i - k}}$.
4. **Why the persistent class $\sigma_i = +2$ never decays as $\eta_i \downarrow 0$:** Needs explicit tie to Brouwer degree $1$ of $F_0 : S^N \to S^N$.
5. **Minor visual typos spotted during Depth 3 `Read` inspection of `fig4`:** literal `\&` in title and `vs.\` in cylinders 2–3.
6. **Relation between $Q_i$-restriction ($p^k$-tuples of equal eigenspace signature) and the Lean `CyclotomicTower` theorem.**

## Step 2: Distill (Top 2 breakthroughs to test)

1. **Test 3-line $Q_i$-subcover Fourier restriction as a COMPLETE replacement for cyclotomic polynomials + Gauss's lemma:** Does $\Sign_{G_i}(g) = 0$ ($\forall g \notin Q_i$) directly force $m_j = m_{j + c p^{a-k}} \in \mathbb{Z}$, giving $\sigma(V_i) = p^k \sum_{j=0}^{p^{a-k}-1} m_j \in p^k\mathbb{Z}$?
2. **Unify both inverse limits** (group/covering inverse limit $H = \varprojlim G_i$, $M = \varprojlim E_k$ AND shrinking-mesh inverse system $\eta_i \downarrow 0$) into one master architectural diagram.

## Step 3: Investigate (Proof & Verification of 3-Line $Q_i$-Restriction)

Let $(V_i, b_i)$ be any finite-dimensional rational symmetric $G_i$-representation ($G_i = C_{p^{a_i}}$, $Q_i = p^k G_i$, $a_i \ge k$).

1. **Orthogonal eigenspace decomposition over $\mathbb{C}$:** Since $G_i$ acts by isometries, $V_i \otimes \mathbb{C} = \bigoplus_{j=0}^{p^{a_i}-1} V_i(\chi_j)$ is orthogonal for the Hermitian extension $h(u,v) = b_i(u, \bar{v})$. Each eigenspace has an **integer signature** $m_j = n_+(\chi_j) - n_-(\chi_j) \in \mathbb{Z}$, with $\Sign_{G_i}(g) = \sum_{j=0}^{p^{a_i}-1} m_j\,\chi_j(g)$.
2. **Sheet-peeling zeroes the support outside $Q_i$ (Depth 2):** Since $\chi_{\nu_k}(g) = p^k \neq 0$ for **every** $g \in G_i \setminus Q_i$, $\nu_k^s[V_i, b_i] = 0$ gives $\Sign_{G_i}(g) = 0$ for all $g \notin Q_i$.
3. **3-Line Fourier Inversion on the subcover deck group $Q_i$:** By character orthogonality on $G_i$,
   $$m_j \;=\; \frac{1}{|G_i|} \sum_{g \in G_i} \Sign_{G_i}(g)\,\overline{\chi_j(g)} \;=\; \frac{1}{|G_i|} \sum_{g \in Q_i} \Sign_{G_i}(g)\,\overline{\chi_j(g)}.$$
   The right-hand side depends **only on the restriction $\chi_j|_{Q_i}$**! Since $Q_i = p^k G_i$ has index $p^k$ in $G_i$, restriction $\widehat{G_i} \twoheadrightarrow \widehat{Q_i}$ is **exactly $p^k$-to-$1$**: for every $0 \le j < p^{a_i - k}$, all $p^k$ shifted characters $\chi_{j + c\cdot p^{a_i-k}}$ ($0 \le c < p^k$) agree on $Q_i$, hence share the **exact same integer signature $m_j \in \mathbb{Z}$**! Summing over all $p^{a_i}$ characters gives:
   $$\sigma(V_i) \;=\; \sum_{j=0}^{p^{a_i}-1} m_j \;=\; p^k \sum_{j=0}^{p^{a_i - k} - 1} m_j \;\in\; p^k\mathbb{Z}.$$

**Bridge to Lean `CyclotomicTower.lean`:** The telescoping identity
$$\prod_{r=0}^{k-1} \Phi_{p^{a_i - r}}(t) \;=\; \prod_{r=0}^{k-1} \frac{t^{p^{a_i-r}} - 1}{t^{p^{a_i-r-1}} - 1} \;=\; \frac{t^{p^{a_i}} - 1}{t^{p^{a_i-k}} - 1} \;=\; \sum_{c=0}^{p^k - 1} t^{c \cdot p^{a_i - k}}$$
shows that our Lean cyclotomic-tower proof (which needs only the $k$ elements $g^{p^r}$, $0 \le r < k$) is the minimal-test generating-function version of this exact $p^k$-to-$1$ subcover character periodicity!

## Step 4: Analysis — Dual Inverse-Limit Unification

| Inverse Limit | Index / Bonding Maps | Geometric Role | What Persists / Collides |
|---|---|---|---|
| **Group & Covering Tower** | $M^N = \varprojlim E_k$, $H = \varprojlim G_i$, 2-tier $Q_i \triangleleft G_i \twoheadrightarrow C_{p^k}$ | Rules out $1$-LC (Part I); classifies pullback $L^{2M-1}(p^k)$ cover; gives $p^k$-to-$1$ character fibers $\widehat{G_i} \twoheadrightarrow \widehat{Q_i}$ | Forces $\sigma_i = p^k \sum_{j < p^{a_i-k}} m_j \in p^k\mathbb{Z}$ at every resolved stage $i \ge i_0$ |
| **Shrinking Triangulations** | $Y_1 \leftarrow Y_2 \leftarrow \cdots$ on $W = S^N \times \mathbb{CP}^2$ with $\eta_i, \beta_i \downarrow 0$; germ $\prod/\bigoplus$ | Discards finitely many blurry coarse scales ($i < i_0$ where $\eta_i + \beta_i \ge \Delta_{\mathrm{lens}}$) | Brouwer degree $1$ of $F_0 : S^N \to S^N$ + 3-cylinder reflection $\iota$ keep $\sigma_i = +2$ persistent for all $i \ge i_0$ |

At any single resolved stage $i \ge \max(i_0, k)$, $p^k \mid 2$ ($p \mid 2$ for odd $p$; $4 \mid 2$ for $p=2$) $\implies \bot$!

## Step 5: Suggestions & Depth 5 Target

- Verify 3-line $Q_i$-restriction + telescoping cyclotomic identity numerically in `checks/verify_subcover_avg.py`.
- Fix the 2 backslash typos in `fig4` and render `fig5_dual_inverse_limit_bridge.{png,svg}`.
- **Depth 5 Sherlock + Loop target:** Final synthesis & master counterexample gate table, visual audit of all 5 figures, global Sherlock session logging, git commit, and **STOP the `/loop`**.

## Step 6: Cleanup

Only permanent subproject artifacts created.
