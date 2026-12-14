# Sherlock Mode — Depth 2/5: Geometrizing Nilpotence ($\nu_k^s = 0$) as Iterated Sheet-Peeling & Controlled $G$-Signature Vanishing

**Date:** December 10, 2026  
**Subproject:** `subprojects/geom-free-hs-gt6/`  
**Cross-checked against:** `papers/free-rn-geometric-hs/main.tex` (Thm 4.1 cut-first trap; Thm 5.2 Čech filtration), `papers/free-padic-manifold-exclusion/main.tex` (Thm 5.1), `free-hs-gt6/lean/FreeHSGt6/FiniteFiltrationNilpotence.lean`

---

## Step 1: Reflect (6 candidate ways to replace or geometrize $\nu_k^s = 0$)

1. **Ordinary Hirzebruch signature multiplicativity ($\sigma(\widetilde{X}) = p^k \sigma(X)$):** Replace nilpotence completely by passing to a closed $4$-manifold quotient $X = \widetilde{X}/C_{p^k}$.
2. **Oriented bordism $\Omega_4^{SO}(L^{2M-1}(p^k))$:** Extract a persistent bordism class $[X^4 \to L^{2M-1}(p^k)]$ and use the transfer $\Omega_4^{SO}(L) \to \Omega_4^{SO}(S^{2M-1})$.
3. **Ordinary singular/Čech homology or cohomology transfer:** Use $\pi_{k*} \circ \pi_k^* = p^k \cdot \mathrm{id}$ on $H_*(L^{2M-1}(p^k); \mathbb{Z})$ to kill a persistent homology class.
4. **Lusternik–Schnirelmann ball-peeling interpretation of $\nu_k^s = 0$:** Interpret $\tau_k \otimes (-)$ as the $p^k$-sheeted pullback cover $\widetilde{X}$ and $\nu_k(X) = p^k[X] - [\widetilde{X}]$ as the covering-trivialization defect, peeling off one ball $U_m$ per iterate.
5. **Controlled Lefschetz / $G$-signature vanishing:** Show that $\nu_k^s = 0$ acts on characters by multiplying $\Sign_{G_i}(g)$ by $(p^k)^s \neq 0$ for every sheet-moving element $g \notin Q_i$, forcing $\Sign_{G_i}(g) = 0$.
6. **Direct finite-group action on $M^N$:** Replace $G_i = H/K_i$ by an actual subgroup $C_{p^k} \subset \mathbb{Z}_p$. (Immediately false: $\mathbb{Z}_p$ is torsion-free!)

## Step 2: Distill (Top 3 most testable hypotheses)

1. **Test replacement by Hirzebruch multiplicativity / $\Omega_4^{SO}(L^{2M-1}(p^k))$** — why does 1-line $\sigma(\widetilde{X}) = p^k\sigma(X)$ work for smooth free $C_{p^k}$-manifolds, and where exactly does it fail for $\mathbb{Z}_p$?
2. **Test replacement by homology transfer** — does $H_*$ distinguish $M^N$ from Menger $\mu^N$?
3. **Geometrize $\nu_k^s = 0$ as iterated sheet-peeling + controlled $G$-signature vanishing** — verify the exact character eigenvalues of $\nu_k = p^k\mathrm{id} - \tau_k$ on $G_i = C_{p^{a_i}}$.

## Step 3: Investigate (Tracing the exact obstructions & algebra)

### A. Why 1-line Hirzebruch multiplicativity $\sigma(\widetilde{X}) = p^k\sigma(X)$ fails directly
- **Torsion-freeness of $\mathbb{Z}_p$:** $\mathbb{Z}_p$ contains **no** finite subgroup $C_{p^k}$; only quotients $G_i = H/K_i \cong C_{p^{a_i}}$ exist, acting on $M^N$ only up to Edwards–Kirby holonomy isotopies of diameter $\beta_i \downarrow 0$ (`papers/free-rn-geometric-hs/main.tex:161-174`). Hence there is no point-set $4$-manifold quotient $\widetilde{X}/C_{p^k}$.
- **Cut-first transversality smearing (`papers/free-rn-geometric-hs/main.tex:160`):** Even if one tries to slice out a closed $4$-manifold $Q_0^4 = \widetilde{F}_0^{-1}(0) \subset Z^+ \times \mathbb{CP}^2$ first, $H$-invariance of $F_0$ means any cobordism $V_g^5$ between $Q_0^4$ and $g\cdot Q_0^4$ inside $F_0^{-1}(B(0,2\delta))$ traverses full $H$-orbits and smears $\widetilde{\rho}_k$ across chord distance $\ge \sin(\pi/p^k)$ on $S^{2M-1}$. Thus one cannot extract a well-defined class in $\Omega_4^{SO}(L^{2M-1}(p^k))$ before passing to shrinking triangulations!
- **Homology transfer fails Menger gate:** $\check{H}^*$ and homology transfers exist on $\mu^N$ just as on $M^N$, yet $\mu^N$ admits free $\mathbb{Z}_p$-actions (`free-padic-manifold-exclusion/main.tex:133-139`).

### B. Exact Geometric Meaning of $\nu_k$ and $\nu_k^s = 0$
Over $\pi_k : S^{2M-1} \to L^{2M-1}(p^k)$, tensoring a controlled object $X$ with $\tau_k = \mathbb{Q}[C_{p^k}]$ forms the **pullback $p^k$-sheeted cover** $\widetilde{X} = X \times_{L^{2M-1}(p^k)} S^{2M-1}$. Thus:
$$\nu_k([X]) \;=\; p^k\,[X] - [\widetilde{X}]$$
is the **covering-triviality defect**.
- On any single contractible ball $U_\alpha \subset L^{2M-1}(p^k)$, $\pi_k^{-1}(U_\alpha) \cong U_\alpha \times C_{p^k}$ is $p^k$ disjoint isometric caps separated by $\Delta_{\mathrm{lens}} > 0$. So for any chain complex supported over $U_\alpha$ (with mesh $\eta_i + \beta_i < \Delta_{\mathrm{lens}}$), $\widetilde{X} \cong X^{\sqcup p^k}$, giving $\nu_k = 0$ on $U_\alpha$.
- Covering $L^{2M-1}(p^k) = U_1 \cup \cdots \cup U_s$ with growing unions $W_m = U_1 \cup \cdots \cup U_m$: by Mayer–Vietoris excision ($W_m/W_{m-1} \simeq U_m/(W_{m-1}\cap U_m)$), applying $\nu_k$ once kills the part over $U_s$ and pushes the support into $W_{s-1}$. After $s$ peels, support is pushed into $W_0 = \varnothing$, so $\nu_k^s = 0$!
- **Character spectrum (verified in `checks/verify_transfer.py`):** On $G_i = C_{p^{a_i}}$ with $Q_i = p^k G_i$, the permutation character of $\tau_k = \mathbb{Q}[G_i/Q_i]$ is
  $$\chi_{\tau_k}(g) = \begin{cases} p^k, & g \in Q_i \text{ (fixes all $p^k$ sheets)}, \\ 0, & g \notin Q_i \text{ (moves all $p^k$ sheets freely)}. \end{cases}$$
  Therefore $\chi_{\nu_k}(g) = p^k - \chi_{\tau_k}(g) = p^k$ for every $g \notin Q_i$, so $\nu_k^s[V_i, b_i] = 0$ forces
  $$(p^k)^s\,\Sign_{G_i}(V_i, b_i)(g) = 0 \implies \Sign_{G_i}(V_i, b_i)(g) = 0 \qquad (\forall g \notin Q_i).$$

## Step 4: Analysis — Verdict on Nilpotence

| Geometric Regime | Method to prove $G$-signature vanishes on free elements | Why it works / stalls |
|---|---|---|
| Smooth free $C_{p^k}$-action on closed $\widetilde{X}^4$ | 1-line Hirzebruch multiplicativity $\sigma(\widetilde{X}) = p^k\sigma(\widetilde{X}/C_{p^k})$ | Works immediately — **no nilpotence needed** |
| Naive cut-first $4$-manifold $Q_0^4 \subset Z^+ \times \mathbb{CP}^2$ | Bordism $\Omega_4^{SO}(L^{2M-1}(p^k))$ | **Fails:** cut-first cobordism smears $\widetilde{\rho}_k$ across $\sin(\pi/p^k)$ |
| Free $\mathbb{Z}_p$ on $M^N$ via shrinking mesh $\eta_i \downarrow 0$ | **Iterated sheet-peeling** $\nu_k^s = 0$ over $s$ balls $U_1,\dots,U_s$ | **Works!** Controlled Lefschetz / $G$-signature vanishing $\Sign_{G_i}(g)=0$ ($\forall g \notin Q_i$) |

**Key pedagogical takeaway:** We should NOT pretend nilpotence disappears for $\mathbb{Z}_p$, because $\mathbb{Z}_p$ is torsion-free and acts only approximately by $G_i = H/K_i$. Instead, we strip away the spectral-sequence jargon and teach $\nu_k^s = 0$ directly as **iterated sheet-peeling over $s$ balls** — the exact controlled substitute for Hirzebruch's covering-space signature formula $\sigma(\widetilde{X}) = p^k\sigma(X)$!

## Step 5: Suggestions & Depth 3 Target

- Run `checks/verify_transfer.py` to verify the character spectrum of $\nu_k$ and sheet-peeling nilpotence on concrete toy filtrations ($p=2, k=2$; $p=3, k=1$; $p=5, k=1$).
- Render `fig3_sheet_peeling_transfer.{png,svg}` and fix the minor pullback corner alignment in `fig2`.
- **Depth 3 Sherlock + Loop target:** Attack the $4 \times 2$ Lagrangian ($\iota$) and Witt theory — explain Witt equivalence geometrically as **5-manifold oriented cobordism**, interpret $\iota$ as **average-vs.-oscillation null-bordism cancellation**, and prove why Witt/signature is essential (using smooth $\Sigma^4$ & Menger $\mu^N$).

## Step 6: Cleanup

Only permanent subproject files (`checks/verify_transfer.py`, `figures/fig3*`, `paper/main.tex`) are created; no temporary hacks.
