# Sherlock Mode — Depth 1/5: Template Audit (`9d15`) vs. Free-HS Proof Family & Covering/Inverse-Limit Spine

**Date:** December 10, 2026  
**Subproject:** `subprojects/geom-free-hs-gt6/`  
**Template source:** `origin/cursor/free-hs-gt6-figures-arxiv-9d15` (`439bd79`)  
**Comparison corpus:** `papers/free-padic-manifold-exclusion/`, `papers/free-rn-geometric-hs/`, `papers/fourier-haar-geometric-crux/`, `papers/u1-orbit-1lc-lean/`, `free-hs-gt6/`

---

## Step 1: Reflect (7 candidate sources of algebraic opacity & template flaws)

1. **Hallucinated/inverted mathematics in `9d15`'s three AI-generated JPGs** (`covering-tower.jpg`, `lens-filtration.jpg`, `free-lagrangian.jpg`), contradicting the text they illustrate.
2. **Covering-space and inverse-limit geometry under-used after Part I:** `9d15` uses the covering tower $M/(p^k\mathbb{Z}_p) \to Y$ only to rule out $1$-LC, then abandons covering-space language when passing to Part II.
3. **Unexplained algebraic nilpotence ($\nu^s = 0$):** Presented as pure module algebra ($F^a/F^{a+1}$), hiding the geometric operation of taking a $p^k$-sheeted cover minus $p^k$ copies on trivializing balls.
4. **Unexplained $4\times 2$ Lagrangian ($\iota$) & opaque Witt/L-theory:** Appears as a mysterious matrix trick rather than a cobordism / orthogonal average-vs-oscillation cancellation.
5. **Hidden shrinking-mesh / inverse-limit germ:** `9d15` claims "no controlled $L$-theory" while quietly needing shrinking triangulations $\eta_i \downarrow 0$ because topological homeomorphisms preserve no fixed triangulation.
6. **Unclear relation between $p$-adic group inverse limit ($\mathbb{Z}_p = \varprojlim C_{p^k}$) and topological covering inverse limit ($M = \varprojlim M/(p^k\mathbb{Z}_p)$).**
7. **Unverified Lean stubs (`True := by sorry`) in `9d15`** vs. zero-`sorry` `CoppolaHS` / `FreeHSGt6` modules on branch `free-hs-gt6`.

## Step 2: Distill (Top 3 root causes ranked by impact & testability)

1. **Severe visual & structural defects in `9d15`'s template figures** — immediately verifiable by direct inspection of the three JPGs.
2. **Disconnection between covering-tower / inverse-limit geometry (Part I) and the lens-space pullback cover (Part II)** — testable by exhibiting the exact pullback diagram from $S^{2M-1} \to L^{2M-1}(p^k)$ to $Z^+/(p^k H) \to Z^+/H$.
3. **Algebraic presentation of Nilpotence, Lagrangian, and Witt theory** — queued for recursive geometric replacement/interpretation in Depths 2, 3, and 4.

## Step 3: Investigate (Evidence from code & files)

Direct inspection of `origin/cursor/free-hs-gt6-figures-arxiv-9d15`:

| File | Observed defect | Correct mathematics (verified against `free-padic-manifold-exclusion/main.tex` & `fourier-haar-geometric-crux/main.tex`) |
|------|-----------------|--------------------------------------------------------------------------------------------------------------------------------|
| `covering-tower.jpg` | Labels chart in $M$ as `R^{N+2}`, writes `dim(chart) = N+2 but dim(M) <= N`, calls $M$ "smooth manifold" | Chart in *topological* manifold $M^N$ is $\mathbb{R}^N$; $s_\infty : U \hookrightarrow \mathbb{R}^N \subset M^N$ forces $N+2 = \dim_{\mathbb{Z}}(U) \le \dim_{\mathbb{Z}}(\mathbb{R}^N) = N$ (`free-padic-manifold-exclusion/main.tex:100-124`). |
| `lens-filtration.jpg` | Covers $L^{2M-1}(p^k)$ by $\{g^i B\}$ as if deck group acted on the base; claims $\nu : C^\bullet(L;\mathbb{Z}) \to C^\bullet(L;\mathbb{Z})[-1]$ | $C_{p^k}$ acts freely on the **total space** $S^{2M-1}$ (trivially on $L^{2M-1}(p^k)$). An open cover $\mathcal{U} = \{U_1,\dots,U_s\}$ of $L^{2M-1}(p^k)$ by contractible balls lifts to $p^k$ disjoint caps $U_\alpha \times C_{p^k} \subset S^{2M-1}$; $\nu = p^k\mathrm{id} - \mathbb{Q}[C_{p^k}]\otimes(-)$ is degree $0$ on $L_4$/Witt groups (`free-padic-manifold-exclusion/main.tex:233-247`). |
| `free-lagrangian.jpg` | Displays $2 \times 4$ matrix `[[Id_M, -Id_M, 1-E, -(1-E)], [0, 0, Id_C, -Id_C]]` and claims `[+1, -1]` has signature `+1` | $\iota : M \oplus C \to M \oplus M \oplus C \oplus C$ is $4 \times 2$: $\iota(z,w) = (z,\, z - Ez + vw,\, uz,\, w)$ (`KaroubiFreeLagrangian.lean:102-104`). Signature of $\operatorname{diag}(+1,-1)$ is $0$, not $+1$; the surviving signature $+2$ comes from $2[C, b_0]$ (`free-padic-manifold-exclusion/main.tex:215-227`). |
| `arxiv/main.tex:86-88` | Claims "No controlled $L$-theory" | Honest boundary: spectral pages $E_r$, Karoubi completion, and Balmer–Schlichting drop out, while shrinking meshes $\eta_i \downarrow 0$ (an inverse system of triangulations) remain essential because $h_g$ preserves no fixed triangulation (`docs/TAIL_INVARIANTS_AND_SEQUENCES.md:20-35`). |

## Step 4: Analysis — Depth 1 Geometric Unification (Covering Towers + Inverse Limits)

Bouncing between `9d15`, `free-rn-geometric-hs`, `fourier-haar-geometric-crux`, and `free-padic-manifold-exclusion` reveals a clean **covering-space & inverse-limit spine** uniting Part I and Part II:

1. **Covering Tower as an Inverse Limit (`Part I`):**
   Every free $\mathbb{Z}_p$-action on $M^N$ is canonically reconstructed as the inverse limit of unbranched regular $p^k$-sheeted coverings:
   $$M^N \;\cong\; \varprojlim_{k} E_k, \qquad E_k = M^N/(p^k\mathbb{Z}_p) \xrightarrow{\;r_k\;} Y = M^N/\mathbb{Z}_p.$$
   If $Y$ were $1$-LC at $y_0$, coherent lifts $s_k : U \to E_k$ converge via the inverse limit $s_\infty = \varprojlim_k s_k : U \hookrightarrow \mathbb{R}^N \subset M^N$ to a closed slice, contradicting Yang's $\dim_{\mathbb{Z}}(U) = N + 2$.
2. **Pullback Covering Classification (`Bridge from Part I to Part II`):**
   Why does the Fourier–Haar map $\widetilde{\rho}_k : Z^+ \to S^{2M-1}$ work geometrically? Because $S^{2M-1} \to L^{2M-1}(p^k)$ is a **finite-dimensional classifying principal $C_{p^k}$-bundle**! Restricting $H = p^j\mathbb{Z}_p$ to the compact invariant hull $Z^+ \subset B(0,4) \subset \mathbb{R}^N$, the $C_{p^k}$-equivariant map $\widetilde{\rho}_k$ descends to $\bar{\rho}_k : Z^+/H \to L^{2M-1}(p^k)$ forming a **strict pullback square of $p^k$-sheeted principal coverings**:
   $$Z^+/(p^k H) \;\cong\; \bar{\rho}_k^*\bigl(S^{2M-1}\bigr) \longrightarrow Z^+/H.$$
   Geometrically: instead of fighting the wild, nowhere-$1$-LC base $Z^+/H$ (which has shrinking trivializing neighborhoods by Raymond's $clc^1_{\mathbb{F}_p}$ and possibly $\dim = \infty$), we **push the cover forward** onto the smooth compact $(2M-1)$-manifold $L^{2M-1}(p^k)$, which has a fixed finite ball cover $U_1,\dots,U_s$ and a uniform sheet separation $\Delta_{\mathrm{lens}} > 0$!
3. **What persists to Depth 2:**
   - Replace/interpret $\nu = p^k\mathrm{id} - \mathbb{Q}[C_{p^k}]\otimes(-)$ and $\nu^s = 0$ as **iterated covering-space transfer / sheet-peeling** over the $s$ trivializing balls $U_1,\dots,U_s$, and test whether persistent geometric bordism / homology classes can replace algebraic nilpotence.

## Step 5: Suggestions & Depth 2 Target

- Render programmatic, mathematically verified replacement figures `fig1_covering_tower_inverse_limit` and `fig2_pullback_lens_sheets` (never rely on raster AI-generated math diagrams).
- Write a Depth 1 numerical/combinatorial check verifying covering-tower inverse-limit nesting and $C_{p^k}$-coset separation.
- **Depth 2 Sherlock + Loop prompt:** Dissect $\nu^s = 0$ geometrically (sheet-peeling transfer vs. persistent geometric classes in homology / $\Omega_4^{SO}(L^{2M-1}(p^k))$).

## Step 6: Cleanup

No temporary debug code added to Lean or production files; template extracts live only in `/tmp/template-9d15/` and will remain untracked.
