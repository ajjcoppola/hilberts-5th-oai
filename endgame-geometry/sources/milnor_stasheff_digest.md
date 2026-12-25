# Milnor–Stasheff Digest: Geometric Signatures, Combinatorial Pontrjagin Classes, and Multiplicativity in the Hilbert–Smith Endgame

**Peer:** `milnor_stasheff_reader`  
**Date:** 2026-12-25  
**Scope:** Mining John W. Milnor and James D. Stasheff, *Characteristic Classes* (Annals of Mathematics Studies 76, Princeton University Press, 1974), §§17–20 (plus Epilogue and §§4, 9–12), together with S. P. Novikov (1965/1966), C. T. C. Wall (1967), and J. A. Schafer (1970) / W. Lück & T. Schick (2002/2007), for geometric realizations of signatures and their role in the Hilbert–Smith endgame.

**Primary URLs opened and verified:**
- Milnor & Stasheff (1974), original Princeton University Press scan: `https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf`
- Milnor & Stasheff, TeXromancers LaTeX edition (matching 1974 theorem/lemma numbering): `https://www.uio.no/studier/emner/matnat/math/MAT9580/v23/documents/characteristic-classes.pdf`
- S. P. Novikov (ed.), *Topology I* survey, Ch. 4 §5 (pp. 249–252): `https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/novikovsurv.pdf`
- A. Ranicki & M. Weiss, *On the construction and topological invariance of the Pontryagin classes* (2009/2010), arXiv:0901.0819v2: `https://arxiv.org/html/0901.0819v2`
- C. T. C. Wall, *Poincaré complexes: I*, Ann. of Math. (2) 86 (1967), 213–245: `https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallpoincare.pdf`
- W. Lück & T. Schick, *Various $L^2$-signatures and a topological $L^2$-signature theorem*, arXiv:math/0209161v3: `https://arxiv.org/html/math/0209161v3`
- S. Friedl, M. Nagel, P. Orson, M. Powell, *A survey of the foundations of four-manifold theory in the topological category*, arXiv:1910.07372: `https://ar5iv.arxiv.org/html/1910.07372`

---

## Loop 1 — How does Milnor–Stasheff (§§17–20) realise signatures and rational Pontrjagin classes geometrically?

### Step 1 Reflect
Candidate sources and sections to mine for geometric realizations of signatures:
1. Milnor–Stasheff §17 (*The Oriented Cobordism Ring $\Omega_*$*, 1974 pp. 199–204): Pontrjagin numbers vanish on boundaries; $\mathbb{CP}^{2k}$ products are linearly independent in $\Omega_{4k}$.
2. Milnor–Stasheff §18 (*Thom Spaces and Transversality*, 1974 pp. 205–218): Thom–Pontrjagin collapse and transversality give $\Omega_* \otimes \mathbb{Q} \cong \mathbb{Q}[\mathbb{CP}^2, \mathbb{CP}^4, \dots]$.
3. Milnor–Stasheff §19 (*Multiplicative Sequences and the Signature Theorem*, 1974 pp. 219–230): Hirzebruch's $L$-polynomials, Thom's cobordism invariance of signature, and proof of $\sigma(M^{4k}) = L_k[M^{4k}]$ by evaluating on $\mathbb{CP}^{2k}$.
4. Milnor–Stasheff §20 (*Combinatorial Pontrjagin Classes*, 1974 pp. 231–248): Thom / Rohlin–Schwarz slice-signature definition of $\ell_i \in H^{4i}(K^n; \mathbb{Q})$ on triangulated rational homology manifolds via generic point inverses $f^{-1}(y)$ of PL maps $f : K^n \to \Sigma^{n-4i}$.
5. Milnor–Stasheff Epilogue (1974 pp. 249–256): $BO \to BPL \to B\mathrm{Top} \to BF$, Kirby–Siebenmann, and why rational Pontrjagin classes extend to topological manifolds.
6. Hirzebruch's *Topological Methods in Algebraic Geometry* (§8) and Stong's *Notes on Cobordism Theory* (pp. 220–222) for the Lagrangian-kernel proof of Lemma 19.3(3) (which Milnor–Stasheff cites rather than writing out in full).

### Step 2 Distill
Focus Loop 1 on a theorem-by-theorem geometric digest of Milnor–Stasheff §§17–20 (1974 pp. 199–248), verifying all theorem/lemma numbers in both the 1974 scan and the LaTeX edition, and supplying the short self-contained Lagrangian proof of Lemma 19.3(3) (`[DERIVED]`).

### Step 3 Investigate
Read Milnor–Stasheff §§17–20 in full from `characteristic-classes.pdf` (pp. 203–248) and cross-checked every theorem, lemma, corollary, and page number against the 1974 Princeton University Press scan `milnstas.pdf` (pp. 199–248).

#### §17. The Oriented Cobordism Ring $\Omega_*$ (1974 pp. 199–204)
- **Collar Neighborhood Theorem 17.1** (1974 p. 202; LaTeX p. 204): Every smooth paracompact manifold-with-boundary $X$ has an open collar $\partial X \times [0,1)$ around $\partial X$. Geometric role: lets two cobordisms sharing a boundary component $M'$ be glued smoothly along $M'$, proving transitivity of oriented cobordism (**Lemma 17.2**, 1974 p. 203). `[CLASSICAL: Milnor–Stasheff 1974, Thm. 17.1 & Lem. 17.2, pp. 202–203, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
- **Lemma 17.3 (Pontrjagin)** & **Corollary 17.4** (1974 p. 204; LaTeX p. 206): If $M^{4k} = \partial X^{4k+1}$ is a smooth compact oriented boundary, then every Pontrjagin number $p_I[M^{4k}] = 0$; hence $M^{4k} \mapsto p_I[M^{4k}]$ is a homomorphism $\Omega_{4k} \to \mathbb{Z}$. Geometric content: on $\partial X$, $\tau_{\partial X} \oplus \varepsilon^1 \cong \tau_X|_{\partial X}$, so $p_i(\partial X) = j^* p_i(X)$; pairing with $[\partial X] = \partial_*[X, \partial X]$ vanishes by naturality of the boundary homomorphism. `[CLASSICAL: Milnor–Stasheff 1974, Lem. 17.3 & Cor. 17.4, p. 204, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
- **Corollary 17.5** (1974 p. 204; LaTeX p. 206): The products $\mathbb{CP}^{2i_1} \times \cdots \times \mathbb{CP}^{2i_r}$ over all partitions $I$ of $k$ are linearly independent in $\Omega_{4k}$, so $\operatorname{rank}(\Omega_{4k}) \ge p(k)$. In low dimensions (LaTeX p. 207): $\Omega_0 \cong \mathbb{Z}$, $\Omega_1 = \Omega_2 = \Omega_3 = 0$, $\Omega_4 \cong \mathbb{Z}$ generated by $\mathbb{CP}^2$, $\Omega_8 \cong \mathbb{Z} \oplus \mathbb{Z}$ generated by $\mathbb{CP}^4$ and $\mathbb{CP}^2 \times \mathbb{CP}^2$. `[CLASSICAL: Milnor–Stasheff 1974, Cor. 17.5 & §17, p. 204, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`

#### §18. Thom Spaces and Transversality (1974 pp. 205–218)
- **Thom space $\operatorname{Th}(\xi)$** (1974 pp. 205–207; **Lemmas 18.1–18.2**): For an oriented Euclidean $k$-plane bundle $\xi$ over a CW-complex $B$, $\operatorname{Th}(\xi) = E(\xi)/\{|v| \ge 1\}$ is $(k-1)$-connected, and via excision + Thom isomorphism $H_{k+i}(\operatorname{Th}(\xi), t_0) \cong H_i(B)$. `[CLASSICAL: Milnor–Stasheff 1974, Lem. 18.1–18.2, pp. 206–207, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
- **Theorem 18.3 & Corollary 18.4** (1974 pp. 208–209; Serre mod-$\mathcal{C}$ Hurewicz): For a $(k-1)$-connected finite complex $X$ ($k \ge 2$), $\pi_r(X) \to H_r(X; \mathbb{Z})$ is a mod-finite ($\mathrm{Ab}_{<\infty}$) isomorphism for $r < 2k-1$. Hence $\pi_{n+k}(\operatorname{Th}(\xi)) \to H_n(B; \mathbb{Z})$ is a mod-finite isomorphism for $n < k-1$. `[CLASSICAL: Milnor–Stasheff 1974, Thm. 18.3 & Cor. 18.4, pp. 208–209, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
- **Brown–Sard Theorem, Lemma 18.5, and Transversality Theorem 18.6** (1974 pp. 210–215; LaTeX pp. 212–217): Every continuous map $f : S^m \to \operatorname{Th}(\xi)$ is homotopic to a map $g$ smooth off $g^{-1}(t_0)$ and transverse to the zero section $B$, yielding a smooth compact oriented $(m-k)$-submanifold $g^{-1}(B)$ whose oriented cobordism class depends only on $[f] \in \pi_m(\operatorname{Th}(\xi), t_0)$. Proof uses local perturbation $g(x) = f(x) - \lambda(x)y$ with a regular value $y$ (Lemma 18.5) patched over a finite cover of $f_0^{-1}(B)$; a homotopy $h : S^m \times [0,3] \to \operatorname{Th}(\xi)$ made transverse to $B$ gives the explicit oriented cobordism $h^{-1}(B)$. `[CLASSICAL: Milnor–Stasheff 1974, Lem. 18.5 & Thm. 18.6, pp. 211–215, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
- **Lemma 18.7, Theorem 18.8 (Thom), Corollaries 18.9–18.10** (1974 pp. 216–218; LaTeX pp. 218–220): Embedding $M^n \hookrightarrow \mathbb{R}^{n+k}$ with tubular neighborhood $E(\nu^k)$ and collapsing the complement to $t_0$ gives a surjection $\pi_{n+k}(\operatorname{Th}(\tilde{\gamma}_p^k)) \twoheadrightarrow \Omega_n$ for $k,p \ge n$ (Lemma 18.7). Combining with Corollary 18.4 and $H_*(\widetilde{G}_k(\mathbb{R}^{k+p}); \mathbb{Q})$ proves $\Omega_n$ is finite for $n \not\equiv 0 \pmod 4$, $\operatorname{rank}(\Omega_{4r}) = p(r)$ (Theorem 18.8), and $\Omega_* \otimes \mathbb{Q} \cong \mathbb{Q}[\mathbb{CP}^2, \mathbb{CP}^4, \mathbb{CP}^6, \dots]$ (Corollary 18.9). Thus a positive multiple of $M^n$ bounds iff all Pontrjagin numbers vanish (Corollary 18.10). `[CLASSICAL: Milnor–Stasheff 1974, Lem. 18.7, Thm. 18.8, Cor. 18.9–18.10, pp. 216–218, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`

#### §19. Multiplicative Sequences and the Signature Theorem (1974 pp. 219–230)
- **Lemma 19.1 (Hirzebruch)** & **Lemma 19.2** (1974 pp. 221–223; LaTeX pp. 223–226): Each formal power series $f(t) = 1 + \lambda_1 t + \cdots \in \Lambda[[t]]$ determines a unique multiplicative sequence $\{K_n(x_1,\dots,x_n)\}$ with $K(1+t) = f(t)$ and $K(ab) = K(a)K(b)$. Over $\mathbb{Q}$, the $K$-genus $K[M^{4n}] = \langle K_n(p_1,\dots,p_n), \mu_{4n} \rangle$ is a ring homomorphism $\Omega_* \otimes \mathbb{Q} \to \mathbb{Q}$. `[CLASSICAL: Milnor–Stasheff 1974, Lem. 19.1–19.2, pp. 221–223, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
- **Lemma 19.3 (Thom)** (1974 p. 224; LaTeX p. 226): The signature $\sigma(M^{4k})$ of the cup-product quadratic form $a \mapsto \langle a \smile a, \mu_{4k} \rangle$ on $H^{2k}(M^{4k}; \mathbb{Q})$ satisfies: (1) $\sigma(M + M') = \sigma(M) + \sigma(M')$, (2) $\sigma(M \times M') = \sigma(M)\sigma(M')$, and (3) if $M^{4k} = \partial W^{4k+1}$ is an oriented boundary, then $\sigma(M) = 0$. (Milnor–Stasheff sketches (2) via Künneth and cites Hirzebruch [Hir66, §8] and Stong [Sto68, pp. 220–222] for (3).) `[CLASSICAL: Milnor–Stasheff 1974, Lem. 19.3, p. 224, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
  - **Self-contained proof of Lemma 19.3(3) via the Lagrangian kernel:** `[DERIVED]` Let $M = \partial W^{4k+1}$ with inclusion $j : M \hookrightarrow W$, and let $L = \operatorname{im}(j^* : H^{2k}(W; \mathbb{Q}) \to H^{2k}(M; \mathbb{Q}))$. For any $j^* x, j^* y \in L$, $\langle j^* x \smile j^* y, [M] \rangle = \langle j^*(x \smile y), \partial_*[W, M] \rangle = \langle \delta j^*(x \smile y), [W, M] \rangle = 0$ because $\delta \circ j^* = 0$ in the exact sequence of $(W, M)$. Thus $L \subseteq L^\perp$. Conversely, in the Poincaré–Lefschetz duality diagram
    \[
    \begin{array}{ccccc}
    H^{2k}(W; \mathbb{Q}) & \xrightarrow{\;j^*\;} & H^{2k}(M; \mathbb{Q}) & \xrightarrow{\;\delta\;} & H^{2k+1}(W, M; \mathbb{Q}) \\
    \downarrow\cong & & \downarrow\cong & & \downarrow\cong \\
    H_{2k+1}(W, M; \mathbb{Q}) & \xrightarrow{\;\partial_*\;} & H_{2k}(M; \mathbb{Q}) & \xrightarrow{\;j_*\;} & H_{2k}(W; \mathbb{Q})
    \end{array}
    \]
    exactness and the universal coefficient isomorphism $H_{2k}(W; \mathbb{Q}) \cong H^{2k}(W; \mathbb{Q})^*$ imply $\dim L = \operatorname{rank}(j^*) = \operatorname{rank}(j_*) = \dim H^{2k}(M; \mathbb{Q}) - \dim \ker(j_*) = \dim H^{2k}(M; \mathbb{Q}) - \dim \operatorname{im}(\partial_*) = \dim H^{2k}(M; \mathbb{Q}) - \dim L$, so $\dim L = \frac{1}{2}\dim H^{2k}(M; \mathbb{Q})$. Since the pairing is nondegenerate and $L \subseteq L^\perp$ has half dimension, $L = L^\perp$ is a Lagrangian, forcing equal numbers of positive and negative eigenvalues, hence $\sigma(M) = 0$. (Note: this exact proof works verbatim for any compact oriented rational homology $(4k+1)$-manifold with boundary, which is used in Lemma 20.3.)
- **Signature Theorem 19.4 (Hirzebruch)** & **Corollaries 19.5–19.6** (1974 pp. 224–226; LaTeX pp. 226–228): Let $\{L_k(p_1,\dots,p_k)\}$ be the multiplicative sequence for $\sqrt{t}/\tanh\sqrt{t} = 1 + \frac{1}{3}t - \frac{1}{45}t^2 + \cdots$ (so $L_1 = \frac{1}{3}p_1$, $L_2 = \frac{1}{45}(7p_2 - p_1^2)$). Then $\sigma(M^{4k}) = L_k[M^{4k}]$ for every smooth compact oriented $M^{4k}$. Proof: both $\sigma$ and $L$ are algebra homomorphisms $\Omega_* \otimes \mathbb{Q} \to \mathbb{Q}$, so by Corollary 18.9 it suffices to check on $\mathbb{CP}^{2k}$, where $\sigma(\mathbb{CP}^{2k}) = 1$ and $L(\mathbb{CP}^{2k}) = (a/\tanh a)^{2k+1}$ has $a^{2k}$-coefficient $\frac{1}{2\pi i}\oint \frac{dz}{(\tanh z)^{2k+1}} = 1$ via $u = \tanh z$. Consequently $L[M] \in \mathbb{Z}$ (Corollary 19.5) and $L[M]$ is an oriented homotopy invariant (Corollary 19.6). By Problem 19-C (LaTeX p. 232), the coefficient of $p_k$ in $L_k$ is $2^{2k}(2^{2k-1}-1)B_k/(2k)! \ne 0$, so $p_1,\dots,p_k$ are uniquely recoverable as rational polynomials in $L_1,\dots,L_k$ (e.g., $p_1 = 3L_1$). `[CLASSICAL: Milnor–Stasheff 1974, Thm. 19.4, Cor. 19.5–19.6, Prob. 19-C, pp. 224–226, 230, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`

#### §20. Combinatorial Pontrjagin Classes (1974 pp. 231–248)
- **Differentiable prototype — Lemmas 20.1 & 20.2** (1974 pp. 232–233; LaTeX pp. 234–235): Let $M^n$ be a smooth compact oriented manifold and $f : M^n \to S^{n-4i}$ a smooth map. For every regular value $y \in S^{n-4i}$ (dense open set by Brown–Sard, Lemma 20.1), $M^{4i} = f^{-1}(y)$ is a smooth compact oriented $4i$-submanifold with trivial normal bundle $\nu^{n-4i}$. Because $\nu^{n-4i}$ is trivial, $j^* L_i(\tau^n) = L_i(\tau^{4i})$, and because $f^*(u)$ is Poincaré dual to $j_*[M^{4i}]$ ($f^*(u) \cap \mu_n = j_*(\mu_{4i})$),
  \[
  \sigma(f^{-1}(y)) = \langle L_i(\tau^{4i}), \mu_{4i} \rangle = \langle L_i(\tau^n), f^*(u) \cap \mu_n \rangle = \langle L_i(\tau^n) \smile f^*(u), \mu_n \rangle.
  \]
  In the stable range $4i < (n-1)/2$, Serre's cohomotopy theorem says $\pi^{n-4i}(M^n) \to H^{n-4i}(M^n; \mathbb{Z})$, $f \mapsto f^*(u)$, is a mod-finite isomorphism, so these slice signatures uniquely characterize $L_i(\tau^n) \in H^{4i}(M^n; \mathbb{Q})$ (Lemma 20.2). `[CLASSICAL: Milnor–Stasheff 1974, Lem. 20.1–20.2, pp. 232–233, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
- **Combinatorial case — Lemmas 20.3, 20.4, 20.5 & Theorem 20.6** (1974 pp. 234–240; LaTeX pp. 236–241): Replace smooth $M^n$ by a finite simplicial complex $K^n$ which is an oriented *rational homology $n$-manifold* ($H_*(K, K \setminus \{x\}; \mathbb{Q}) \cong H_*(\mathbb{R}^n, \mathbb{R}^n \setminus \{0\}; \mathbb{Q})$ for all $x$), and replace $S^r$ by $\Sigma^r = \partial \Delta^{r+1}$.
  - **Lemma 20.5** (1974 p. 236): If $f : K \to L$ is simplicial and $y$ lies in the interior $U$ of a simplex $\Delta$ of $L$, then $f^{-1}(U) \cong U \times f^{-1}(y)$ explicitly via barycentric coordinates.
  - **Lemma 20.3** (1974 p. 235): Subdividing so a PL map $f : K^n \to \Sigma^r$ ($n-r = 4i$) is simplicial, for any $y$ in the interior $U$ of a top simplex $\Delta^r \subset \Sigma^r$, $U \times f^{-1}(y)$ has the local rational homology of an $n$-manifold, so $f^{-1}(y)$ is a compact oriented rational homology $4i$-manifold! A PL homotopy $h : K^n \times [0,1] \to \Sigma^r$ makes $h^{-1}(y)$ a rational homology $(4i+1)$-manifold with boundary $g^{-1}(y) + (-f^{-1}(y))$, whose signature vanishes by the rational-homology version of Lemma 19.3(3). Moving $y_1$ to $y_2$ by a PL homeomorphism $u : \Sigma^r \to \Sigma^r$ homotopic to $\mathrm{id}$ shows $\sigma(f^{-1}(y))$ is independent of the generic point $y$, defining $\sigma(f) \in \mathbb{Z}$.
  - **Lemma 20.4** (1974 p. 236): $\sigma(f)$ depends only on the homotopy class of $f$ and defines a homomorphism $\pi^r(K^n) \to \mathbb{Z}$ for $4i < (n-1)/2$.
  - **Theorem 20.6** (1974 p. 239): For $4i < (n-1)/2$, there is a unique PL-invariant class $\ell_i(K^n) \in H^{4i}(K^n; \mathbb{Q})$ satisfying $\langle \ell_i \smile f^*(u), \mu_n \rangle = \sigma(f)$ for all $f : K^n \to \Sigma^{n-4i}$.
  - **Compatibility & unrestricted dimensions — Theorem 20.7 & stabilization** (1974 pp. 240–242; LaTeX pp. 241–244): By Whitehead's smooth triangulation theorem, for smooth $M^n$, $\ell_i(M^n) = L_i(p_1,\dots,p_i)$ (Theorem 20.7). To drop $4i < (n-1)/2$, stabilize by forming $K^n \times \Sigma^m$ for large $m$ and pulling back $\ell_i(K^n \times \Sigma^m)$. For homology manifolds-with-boundary $(K^n, \partial K^n)$, use relative cohomotopy $\pi^{n-4i}(K^n, \partial K^n)$ and Lefschetz duality. `[CLASSICAL: Milnor–Stasheff 1974, Lem. 20.3–20.5, Thm. 20.6–20.7, pp. 235–242, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`

### Step 4 Analysis
| Milnor–Stasheff section | Key geometric mechanism | What it yields for the endgame | Status |
|---|---|---|---|
| §17 (17.1–17.5) | Collar gluing + Pontrjagin numbers vanish on boundaries | $\Omega_4 \cong \mathbb{Z}$ generated by $\mathbb{CP}^2$; explains why $\mathbb{CP}^2$ is the minimal non-bounding signature carrier | `[CLASSICAL: Milnor–Stasheff 1974, §§17, pp. 199–204, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]` |
| §18 (18.1–18.10) | Thom space collapse + Brown–Sard transversality | $\Omega_* \otimes \mathbb{Q} \cong \mathbb{Q}[\mathbb{CP}^{2k}]$; models the sphere-pinch $B/\partial B \to S^N$ | `[CLASSICAL: Milnor–Stasheff 1974, §18, pp. 205–218, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]` |
| §19 (19.1–19.6) | Multiplicative sequence $L_k$ + Lagrangian kernel for $\partial W^{4k+1}$ | $\sigma(M^{4k}) = L_k[M^{4k}]$ is both a homotopy invariant and a cobordism invariant (Witt equivalence = 5-manifold cobordism) | `[CLASSICAL: Milnor–Stasheff 1974, §19, pp. 219–226, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]` + `[DERIVED]` |
| §20 (20.1–20.7) | Generic fiber $f^{-1}(y)$ of smooth/PL map $f : K^n \to \Sigma^{n-4i}$ | Realizes $\langle L_i \smile f^*(u), [K] \rangle$ geometrically as $\sigma(f^{-1}(y))$ on rational homology manifolds, requiring *only* local rational homology + PL transversality | `[CLASSICAL: Milnor–Stasheff 1974, §20, pp. 231–242, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]` |

### Step 5 Suggestions
**Sharper question for Loop 2:** When we apply §20 to the Hilbert–Smith endgame on $W = B \times \mathbb{CP}^2$ (or $S^N \times \mathbb{CP}^2$) with the $H$-invariant continuous Haar-averaged map $F$, what exactly is homotopy invariant, where does continuity (lack of PL/smooth transversality) break the slice $F^{-1}(y)$, what does Novikov's theorem add, and how do we formulate the scale-free local/germ $L$-class precisely? (Tests **S2**.)

---

## Loop 2 — Applying §20 and Novikov's theorem to the Hilbert–Smith endgame: slice signature, transversality failure, and scale-freeness (testing S2)

### Step 1 Reflect
Candidate ingredients to examine:
1. Rewriting the "N equatorial cuts" on $W = S^N \times \mathbb{CP}^2$ (or $(B, \partial B) \times \mathbb{CP}^2$) as Milnor–Stasheff Lemma 20.2 / Theorem 20.6 for $i=1$, $n = N+4$.
2. Exact boundary between *cohomological homotopy invariance* of $\langle L_1(W) \smile f^*(u), [W] \rangle$ and *geometric transversality* needed to make $f^{-1}(y)$ a 4-manifold.
3. Why the Haar-averaged map $F : (B, \partial B) \to (D^N, S^{N-1})$ cannot be made $H$-equivariantly smooth/PL (Gate 5 of `main.tex`: cut-first transversality smearing).
4. Novikov's 1965/1966 proof of topological invariance of rational Pontrjagin classes via toroidal open sets $U^n = M^{4k} \times T^{n-4k-1} \times \mathbb{R}$ and Ranicki–Weiss's 2009 local Poincaré duality formulation.
5. Precise formulation of the scale-free local/germ $L$-class on $B_r \times \mathbb{CP}^2 \subset \mathbb{R}^N \times \mathbb{CP}^2$ as $r \downarrow 0$, and testing the exact claims in Seed Claim **S2**.

### Step 2 Distill
1. Compute the §20 slice signature for $W = (B, \partial B) \times \mathbb{CP}^2$ and isolate what is homotopy invariant vs. what needs transversality.
2. Read Novikov's proof idea from `novikovsurv.pdf` (pp. 249–252) and Ranicki–Weiss (`arXiv:0901.0819v2`, §1) to see what topological invariance adds — and what it *cannot* do alone.
3. Formulate the scale-free germ class and deliver a sharp verdict on **S2**.

### Step 3 Investigate
1. **Thom–Milnor slice signature on $W = (B, \partial B) \times \mathbb{CP}^2$:** `[DERIVED]`
   Let $B = \overline{B(0,2)} \subset \mathbb{R}^N$ be the closed chart ball, and let $W = B \times \mathbb{CP}^2$ (a smooth compact oriented $(N+4)$-manifold with boundary $\partial W = \partial B \times \mathbb{CP}^2$). By the Whitney product formula, $p_1(W) = 1 \times p_1(\mathbb{CP}^2) = 1 \times 3a^2$, so
   \[
   L_1(W) = \tfrac{1}{3} p_1(W) = 1 \times a^2 \in H^4(W; \mathbb{Q}).
   \]
   Let $F : (B, \partial B) \to (D^N, S^{N-1})$ be any continuous map of Brouwer degree $d$ (in the endgame, the $H$-invariant Haar coordinate average $F_0$ has $d = 1$ after pinching a sub-ball). Composing with the first projection gives $f = F \circ \mathrm{pr}_1 : (W, \partial W) \to (D^N, S^{N-1})$, or after collapsing $\partial B$ to a point, $f : S^N \times \mathbb{CP}^2 \to S^N$. Let $u \in H^N(D^N, S^{N-1}; \mathbb{Z})$ be the orientation generator. Then $f^*(u) = (d \cdot u_B) \times 1 \in H^N(W, \partial W; \mathbb{Z})$, so
   \[
   \langle L_1(W) \smile f^*(u), [W, \partial W] \rangle
   = \langle (1 \times a^2) \smile (d \cdot u_B \times 1), [B, \partial B] \times [\mathbb{CP}^2] \rangle
   = d \cdot \langle u_B, [B, \partial B] \rangle \cdot \langle a^2, [\mathbb{CP}^2] \rangle
   = d \cdot \sigma(\mathbb{CP}^2) = d.
   \]
   For $d = 1$, this equals $+1$. By Milnor–Stasheff Lemma 20.2 (relative version, 1974 p. 242; LaTeX p. 244), for any *smooth* (or *PL*) approximation $\tilde{f}$ homotopic to $f$ rel $\partial W$ and any regular value $y \in \operatorname{int}(D^N)$, the 4-dimensional slice $\tilde{f}^{-1}(y)$ is a closed oriented 4-manifold (or rational homology 4-manifold) with $\sigma(\tilde{f}^{-1}(y)) = +1$. Notice that in the stable range $4 < (N+3)/2$, i.e. $N \ge 6$, this even lies directly in Milnor–Stasheff's unstabilized cohomotopy range $4i < (n-1)/2$ (for $i=1, n=N+4$, $4 < (N+3)/2 \iff N > 5 \iff N \ge 6$)! `[DERIVED]`

2. **Homotopy invariance vs. transversality (why $F$ alone does not give an $H$-invariant 4-manifold slice):** `[DERIVED]`
   - **What is homotopy invariant:** The cohomological number $\langle L_1(W) \smile f^*(u), [W, \partial W] \rangle = 1$ depends *only* on the homotopy class of $f$ rel $\partial W$ and the oriented manifold $W$. It needs no smoothness or PL structure on $f$.
   - **What needs transversality:** To *realize* that number as the signature $\sigma(f^{-1}(y))$ of an actual 4-manifold (or rational homology 4-manifold) slice, §20 requires either smooth regularity (Lemma 20.1, Brown–Sard) or a PL/simplicial map on a triangulated homology manifold (Lemmas 20.3 & 20.5). In the Hilbert–Smith endgame, $H \cong \mathbb{Z}_p$ acts by *homeomorphisms*, not PL or smooth maps, and $F = F_0$ is only *continuous* (though $H$-invariant). Consequently:
     - $Z = F^{-1}(0) \subset B$ can be an arbitrary compactum (not a 0-manifold; it can be connected, Cantor-like, or wild), so $f^{-1}(0) = Z \times \mathbb{CP}^2$ need not be a rational homology 4-manifold.
     - If one perturbs $F$ to a smooth/PL map $\tilde{F}$ to make $\tilde{f}^{-1}(0)$ a smooth 4-manifold, one breaks $H$-invariance; and as documented in `free-hs/paper/main.tex` §4.1 (Gate 5), any cobordism between $\tilde{f}^{-1}(0)$ and $g \cdot \tilde{f}^{-1}(0)$ inside $F^{-1}(B(0, 2\delta))$ can traverse full $H$-orbits, smearing the lens-space detector $\tilde{\rho}_k$ across chord distance $\ge \sin(\pi/p^k)$ on $S^{2M-1}$. Thus cut-first transversality fails.

3. **What Novikov's theorem adds (and its proof idea):**
   - **Statement:** For any homeomorphism $h : M \to M'$ of smooth (or PL) manifolds, $h^* p_i(TM') = p_i(TM)$ in $H^{4i}(M; \mathbb{Q})$, equivalently $h^* L_i(M') = L_i(M)$. `[CLASSICAL: S. P. Novikov, Dokl. Akad. Nauk SSSR 163 (1965), 298–300; surveyed in Novikov (ed.), Topology I, Ch. 4 §5, pp. 249–252, https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/novikovsurv.pdf]`
   - **Novikov's proof idea (from `novikovsurv.pdf`, pp. 250–252):** Realize a rational $4k$-cycle $z \in H_{4k}(M^n; \mathbb{Q})$ by a framed submanifold $M^{4k} \times \mathbb{R}^{n-4k} \hookrightarrow M^n$, and pass to an open "toroidal" region
     \[
     U^n = M^{4k} \times T^{n-4k-1} \times \mathbb{R} \hookrightarrow M^n.
     \]
     The open set $U^n$ is a topological invariant (different smooth structures on $M^n$ share the same open sets). Endow $U^n$ with any smooth structure; because $\pi_1(U^n) \cong \mathbb{Z}^{n-4k-1}$ is free abelian (so $\widetilde{K}_0(\pi_1) = 0$) and $\mathbb{Z}$ acts freely on $U^n$ by translating $\mathbb{R}$ with compact quotient, non-simply-connected splitting (Browder–Levine–Livesay / Siebenmann) gives a diffeomorphism $U^n \cong V^{n-1} \times \mathbb{R}$ with $V^{n-1} \simeq M^{4k} \times T^{n-4k-2}$ and $p_j(V^{n-1}) = p_j(U^n)$. Unwrapping one $S^1$-factor of the torus at a time via $\mathbb{Z}$-covers and iterating $n-4k-1$ times produces a closed smooth $V^{4k} \simeq M^{4k}$ with $p_j(V^{4k}) = p_j(U^n)$, so
     \[
     \langle L_k(M^n), z \rangle = \langle L_k(V^{4k}), [V^{4k}] \rangle = \sigma(V^{4k}) = \sigma(M^{4k})
     \]
     is read off purely as a homotopy invariant of the open manifold $U^n$ and its $\mathbb{Z}$-covers! `[CLASSICAL: Novikov (ed.), Topology I, Ch. 4 §5, pp. 251–252, https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/novikovsurv.pdf]`
   - **Modern local-duality reformulation (Ranicki–Weiss 2009):** In `arXiv:0901.0819v2` (§1), Ranicki and Weiss emphasize that Novikov's theorem actually reflects a deeper fact: topological manifolds possess rational $L$-classes (and a symmetric $L$-theory fundamental class $[M]_{\mathbf{L}} \in H_n(M; \mathbf{L}^\bullet)$) *purely because they satisfy local Poincaré duality* ($H_*(U) \cong H^{n-*}_c(U)$ for every open $U \subset M$), without needing transversality or torus tricks at all. `[CLASSICAL: Ranicki & Weiss 2009/2010, §1, https://arxiv.org/html/0901.0819v2]`
   - **What this means for the endgame:** Novikov's theorem guarantees that every $h \in H$ preserves $L_1(W)$ (since $H$ acts by orientation-preserving homeomorphisms on $M^N$ and trivially on $\mathbb{CP}^2$). However, Novikov's theorem alone does *not* produce an $H$-invariant 4-manifold slice or a manifold $L$-class on the wild quotient $W/K_i$. Rather, the Ranicki–Weiss viewpoint explains *why* the endgame replaces geometric slicing by controlled symmetric $L$-theory on shrinking triangulations of $W$: local Poincaré duality on $W$ is what survives homeomorphisms and produces the controlled signature $\sigma_i = +1$ (or $+2$ with the reflection trick) at every fine scale, conditional on Interface 7.1. `[HEURISTIC]`

4. **Scale-freeness and the local/germ $L$-class at a point of $\mathbb{R}^N \times \mathbb{CP}^2$:** `[DERIVED]`
   Consider $\mathbb{R}^N \times \mathbb{CP}^2$ and the nested family of concentric open balls $B_r = B(0, r) \subset \mathbb{R}^N$ ($r > 0$). For each $r > 0$:
   - The open oriented $(N+4)$-manifold $W_r = B_r \times \mathbb{CP}^2$ has a canonical compactly supported Thom/orientation class $u_r \in H^N_c(B_r; \mathbb{Z}) \cong \mathbb{Z}$ (pulled back to $\mathrm{pr}_1^*(u_r) \in H^N_c(W_r; \mathbb{Z})$) and a Borel–Moore fundamental class $[W_r]^{\mathrm{BM}} \in H_{N+4}^{\mathrm{BM}}(W_r; \mathbb{Z})$.
   - For $0 < r' < r$, the extension-by-zero map $j_{r',r!} : H^N_c(W_{r'}; \mathbb{Z}) \xrightarrow{\cong} H^N_c(W_r; \mathbb{Z})$ sends $\mathrm{pr}_1^*(u_{r'}) \mapsto \mathrm{pr}_1^*(u_r)$, while the restriction map $j_{r',r}^* : H^4(W_r; \mathbb{Q}) \xrightarrow{\cong} H^4(W_{r'}; \mathbb{Q})$ sends $L_1(W_r) = 1 \times a^2$ to $L_1(W_{r'}) = 1 \times a^2$.
   - Under rescaling $\lambda_r : (x, z) \mapsto (rx, z)$ from $W_1$ to $W_r$, $\lambda_r^* L_1(W_r) = L_1(W_1)$ and $\lambda_r^*(\mathrm{pr}_1^* u_r) = \mathrm{pr}_1^* u_1$.
   - Therefore the germ pairing at $0 \in \mathbb{R}^N$,
     \[
     \sigma_{\mathrm{germ}}(0) := \langle L_1(W_r) \smile \mathrm{pr}_1^*(u_r), [W_r]^{\mathrm{BM}} \rangle = 1,
     \]
     is **strictly independent of $r > 0$**. In fact, passing to the direct limit over neighborhoods $U \ni 0$ defines the local orientation class in $H^N(\mathbb{R}^N, \mathbb{R}^N \setminus \{0\}; \mathbb{Z}) \cong \mathbb{Z}$, paired with the stalk $L_1(\{0\} \times \mathbb{CP}^2) = a^2 \in H^4(\{0\} \times \mathbb{CP}^2; \mathbb{Q})$.
   - For the $H$-invariant map $F : (B, \partial B) \to (D^N, S^{N-1})$ of degree $1$, $F$ factors through every quotient $U/K_i$ as $\bar{F}_i : U/K_i \to D^N$, giving a compatible system of compactly supported classes $\tau_i = \bar{F}_i^*(u) \in H^N_c(U/K_i; \mathbb{Z})$ with $\pi_i^*(\tau_i) = \tau_{i+1}$. **Crucial caveat:** $\tau_i$ lives in the ordinary compactly supported cohomology of the *wild* quotient $U/K_i$ (which is NOT a manifold and has $\dim_\mathbb{Z}(U/K_i) = N+2$), so there is NO manifold fundamental class $[U/K_i \times \mathbb{CP}^2]$ and NO manifold class $L_1(U/K_i \times \mathbb{CP}^2)$ against which $\tau_i$ can be paired directly! The pairing $\langle L_1 \smile \tau, [\cdot] \rangle = 1$ exists *upstairs* on the manifold $W = B \times \mathbb{CP}^2$, and is pushed to stage $i$ only via controlled chain models (Interface 7.1).

### Step 4 Analysis
- **Verdict on Seed Claim S2:** **REFINED.**
  - *Confirmed:* The Thom–Milnor slice signature $\sigma(f^{-1}(y)) = \langle L_1(W) \smile f^*(u), [W] \rangle = 1$ on $W = (B, \partial B) \times \mathbb{CP}^2$ (and in fact $N \ge 6$ is the exact unstabilized range $4 < (N+3)/2$ of Theorem 20.6) is strictly scale-free (`[DERIVED]`), and Novikov's theorem (`[CLASSICAL: Novikov 1965]`) guarantees that homeomorphisms preserve $L_1(W)$.
  - *Refined / Corrected:* Two gaps in S2's wording must be separated: (1) realizing $\sigma(f^{-1}(y))$ as an actual 4-manifold slice requires smooth or PL transversality, which $H$-invariant continuous $F$ lacks (cut-first transversality fails); (2) the compatible system $\tau_i = \bar{F}_i^*(u) \in H^N_c(U/K_i)$ lives on wild quotients that lack manifold fundamental classes and $L$-classes, so $\tau_i$ does *not* by itself pair with an $L$-class downstairs — controlled local Poincaré duality upstairs on $W$ (Ranicki–Weiss viewpoint / Interface 7.1) is what carries $\sigma = 1$ (or $2$) to stage $i$.

### Step 5 Suggestions
**Sharper question for Loop 3:** How do Milnor–Stasheff §§19–20 (and Schafer 1970 for topological manifolds) prove multiplicativity $\sigma(\widetilde{M}) = d \cdot \sigma(M)$ under finite covers of closed manifolds, how precisely do Wall's 1967 Poincaré complexes violate it, and how does this sharpen Seed Claim **S3** ("$X_{i+1} \to X_i$ is simultaneously a $p$-fold cover and degree one")?

---

## Loop 3 — Multiplicativity under finite covers, Wall's counterexamples, and sharpening S3

### Step 1 Reflect
Candidate sources and arguments:
1. Smooth multiplicativity from Milnor–Stasheff Theorem 19.4 (Hirzebruch signature theorem) + naturality of $p_i$ under local diffeomorphisms + $\pi_*[\widetilde{M}] = d[M]$.
2. PL / rational homology manifold multiplicativity from Milnor–Stasheff §20 (Theorem 20.6) via pulling back simplicial maps $f : K \to \Sigma^r$.
3. Topological manifold multiplicativity: J. A. Schafer (1970, Theorem 8, using Kirby–Siebenmann transversality), W. Lück & T. Schick (2002/2007, Theorem 0.2, using Sullivan's Lipschitz structures + Teleman's Lipschitz signature operator), and S. Weinberger's bordism proof ($\Omega_*(B\Gamma) \to \Omega_*^{\mathrm{top}}(B\Gamma)$ is rationally an isomorphism).
4. Failure for Poincaré complexes: C. T. C. Wall, *Poincaré complexes: I*, Ann. of Math. 86 (1967), Theorem 5.4 and Corollary 5.4.1 (pp. 242–243).
5. Mod-8 sharpness: Hambleton–Korzeniewski–Ranicki (2007, Corollary 11.2): $\sigma(\widetilde{X}) - d\cdot\sigma(X) \equiv 0 \pmod 8$ for finite covers of oriented finite Poincaré complexes.
6. Connection to S3, S6, S8, and the Pardon mirror ("transfer form on invariants is $p \cdot \langle\cdot,\cdot\rangle_{\text{quotient}}$").

### Step 2 Distill
1. Write out the clean geometric proof of $\sigma(\widetilde{M}) = d \cdot \sigma(M)$ in the smooth, PL, and topological manifold categories.
2. Give the exact statement and construction of Wall's Corollary 5.4.1 (1967, pp. 242–243) directly from the paper.
3. Sharpen Seed Claim **S3** honestly, stating what the slice signature of the wild quotient $M/K_i$ would have to mean (e.g., via controlled $\eta_i$-nerves).

### Step 3 Investigate

#### 1. Geometric proofs of multiplicativity $\sigma(\widetilde{M}) = d \cdot \sigma(M)$ for $d$-fold covers of closed oriented $4k$-manifolds
- **Smooth category (via Milnor–Stasheff §19):** `[DERIVED]` + `[CLASSICAL: Milnor–Stasheff 1974, Thm. 19.4, p. 224, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
  Let $\pi : \widetilde{M}^{4k} \to M^{4k}$ be a $d$-sheeted covering map of closed oriented smooth manifolds (with $\widetilde{M}$ given the pulled-back orientation). Because $\pi$ is a local diffeomorphism, its derivative $d\pi$ induces a bundle isomorphism $\tau_{\widetilde{M}} \cong \pi^*\tau_M$. By naturality of Pontrjagin classes, $p_j(\tau_{\widetilde{M}}) = \pi^* p_j(\tau_M)$, hence $L_k(\tau_{\widetilde{M}}) = \pi^* L_k(\tau_M)$. Moreover, $\pi_*[\widetilde{M}] = d[M] \in H_{4k}(M; \mathbb{Z})$ since $\pi$ has degree $d$. Applying Hirzebruch's Signature Theorem 19.4:
  \[
  \sigma(\widetilde{M}) = \langle L_k(\tau_{\widetilde{M}}), [\widetilde{M}] \rangle = \langle \pi^* L_k(\tau_M), [\widetilde{M}] \rangle = \langle L_k(\tau_M), \pi_*[\widetilde{M}] \rangle = d \langle L_k(\tau_M), [M] \rangle = d \cdot \sigma(M).
  \]
- **PL / rational homology manifold category (via Milnor–Stasheff §20):** `[DERIVED]` + `[CLASSICAL: Milnor–Stasheff 1974, Lem. 20.5 & Thm. 20.6, pp. 236–240, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
  Triangulate $M$ and pull back the triangulation to $\widetilde{M}$ so $\pi$ is simplicial and locally a PL homeomorphism. Stabilizing by $\times \Sigma^m$ ($m$ large) so $4k < (4k+m-1)/2$, any simplicial map $f : M \times \Sigma^m \to \Sigma^m$ lifts to $\tilde{f} = f \circ (\pi \times \mathrm{id})$. For a generic point $y$, $\tilde{f}^{-1}(y)$ is a $d$-fold cover of $f^{-1}(y)$ (when $f = \mathrm{pr}_2$, $f^{-1}(y) = M$ and $\tilde{f}^{-1}(y) = \widetilde{M}$), and the local PL-invariance of $\ell_k$ (which depends only on local homeomorphism type / pulls back under local PL homeomorphisms) gives $\ell_k(\widetilde{M}) = \pi^* \ell_k(M)$, hence $\sigma(\widetilde{M}) = \langle \pi^* \ell_k(M), [\widetilde{M}] \rangle = d \cdot \sigma(M)$.
- **Topological manifold category:** `[CLASSICAL: J. A. Schafer, Topological Pontrjagin classes, Comment. Math. Helv. 45 (1970), 315–332, Thm. 8; cited and reproved in W. Lück & T. Schick, arXiv:math/0209161v3, Thm. 0.2, https://arxiv.org/html/math/0209161v3; and S. Friedl et al., arXiv:1910.07372, Thm. 8.6 / Rem. 8.7, https://ar5iv.arxiv.org/html/1910.07372]`
  Note: Schafer (1970, Theorem 8) proves $\sigma(\widetilde{M}) = d \cdot \sigma(M)$ for closed oriented topological $4k$-manifolds using Kirby–Siebenmann topological transversality and topological Pontrjagin classes. Lück–Schick (Theorem 0.2) give an alternative proof for all $4k$-manifolds via Sullivan's existence of Lipschitz structures in dim $\ge 5$ (stabilizing by $\times \mathbb{CP}^8$ if $\dim = 4$) and Teleman's Lipschitz signature operator, and also note Shmuel Weinberger's bordism proof: $\Omega_*(B\Gamma) \to \Omega_*^{\mathrm{top}}(B\Gamma)$ is rationally an isomorphism, reducing topological multiplicativity to smooth multiplicativity. (Note: Schafer 1970 itself was not directly opened; its citation and Theorem 8 statement were verified via Lück–Schick 2002/2007 and Friedl–Nagel–Orson–Powell 2019/2025.)

#### 2. Wall's counterexamples for Poincaré complexes (1967)
- **Exact statement:** `[CLASSICAL: C. T. C. Wall, Poincaré complexes: I, Ann. of Math. (2) 86 (1967), 213–245, Thm. 5.4 & Cor. 5.4.1, pp. 242–243, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallpoincare.pdf]`
  > **Corollary 5.4.1 (Wall 1967, p. 242):** *For any prime $p$, there exist orientable Poincaré 4-complexes $Y$ with $\pi_1(Y) \cong \mathbb{Z}/p$ such that $\sigma(\widetilde{Y}) \ne p \cdot \sigma(Y)$.*
  Specifically, Wall constructs $Y$ with **$\sigma(\widetilde{Y}) = \sigma(Y) = 8$** (p. 243)!
- **Wall's explicit construction (pp. 236–243):** Let $\pi = \mathbb{Z}/p = \langle T \rangle$, $\Lambda = \mathbb{Z}[\pi]$, $\Lambda_0 = \mathbb{Z}$ (trivial $\pi$-action), $\Lambda_1 = \mathbb{Z}[\zeta_p]$, linked by the Milnor pullback exact sequence $0 \to \Lambda \to \Lambda_0 \oplus \Lambda_1 \to \mathbb{F}_p \to 0$. By Lemma 5.2–5.3 and Theorem 5.4, an orientable Poincaré 4-complex $Y$ with $\pi_1(Y) = \mathbb{Z}/p$ is built by attaching a single 4-cell to a 3-complex $K^3$ determined by $G = H_2(\widetilde{Y})$, and any unimodular $\Lambda$-symmetric form on the free summand of $G$ is realizable. Take $G = \Lambda_1 \oplus \Lambda_1 \oplus F$, where $F = \Lambda^8$ is free of rank 8. To specify a unimodular $\Lambda$-form on $F$, it suffices to specify unimodular forms on $F \otimes_\Lambda \Lambda_0 \cong \mathbb{Z}^8$ and $F \otimes_\Lambda \Lambda_1 \cong \Lambda_1^8$ that become isomorphic after reducing mod $p$ to $\mathbb{F}_p^8$:
  - On $F \otimes_\Lambda \Lambda_0$ (the $\pi$-invariant/coinvariant piece, governing $Y$), take the positive-definite even unimodular $E_8$ form of rank 8 (signature $+8$).
  - On $F \otimes_\Lambda \Lambda_1$ (the $p-1$ non-trivial character eigenspaces), take 4 hyperbolic planes (signature $0$ on every non-trivial character $\chi \ne 1$).
  - Both forms reduce mod $p$ to 4 hyperbolic planes over $\mathbb{F}_p$, so they glue to a unimodular $\Lambda$-form on $F$.
  - **Result:** The trivial eigenspace has $m(1) = \sigma(Y) = 8$, while every non-trivial character eigenspace has $m(\chi) = 0$. Therefore $\sigma(\widetilde{Y}) = \sum_\chi m(\chi) = 8 + 0 = 8 = \sigma(Y) \ne 8p$!
- **Sharpness mod 8:** Hambleton, Korzeniewski, and Ranicki proved that for any $d$-fold cover $X' \to X$ of oriented finite Poincaré complexes, $\sigma(X') - d \cdot \sigma(X) \equiv 0 \pmod 8$. `[CLASSICAL: I. Hambleton, A. Korzeniewski, A. Ranicki, The signature of a fibre bundle is multiplicative mod 4, Geom. Topol. 11 (2007), Cor. 11.2, arXiv:math/0502353v2]` (Note: abstract and Cor. 11.2 verified via search snippet; full text not fetched beyond snippet.)
- **Connection to the Pardon mirror and Fourier dual (S8):** In Wall's example, $H_2(\widetilde{Y})^\pi$ carries the transfer form $p \cdot E_8$ (which still has signature $+8$ over $\mathbb{Q}$), while the non-trivial characters contribute $0$. Thus global Poincaré duality alone does NOT force $m(\chi) = m(1)$ (flat twisting *can* change the signature of a Poincaré complex!). What forces $m(\chi) = m(1)$ — i.e., $\sigma(\widetilde{M}) = d \cdot \sigma(M)$ — is **local Poincaré duality** (a local $L$-class / tangent microbundle pulling back locally under covering maps, or equivalently the controlled Mayer–Vietoris sheet-peeling $\nu_k^s = 0$ over a finite cover of the base). `[DERIVED]`

#### 3. Sharpening Seed Claim S3
Seed Claim S3 states: *"$X_{i+1} \to X_i$ is a $p$-fold covering (signature should multiply by $p$, as an integral of a local density, Hirzebruch) and simultaneously an $\varepsilon_i$-equivalence to $M$ (signature should not change). '$1 = p\cdot 1$'."*

- **Verdict on S3:** **REFINED.** Taken literally, S3 has two fatal defects:
  1. $X_i = M/K_i$ is **not a manifold** (it is nowhere $1$-LC and has $\dim_\mathbb{Z}(X_i) = N+2$ by Yang's theorem), so neither Hirzebruch's local density nor Schafer's manifold multiplicativity applies to $X_i$ directly.
  2. Even if $X_i$ were a finite Poincaré complex, **Wall's Corollary 5.4.1** shows that a $p$-fold cover of Poincaré complexes CAN have $\sigma(\widetilde{Y}) = \sigma(Y)$ (exact "$8 = 8$" instead of "$8 = 8p$") without any contradiction!
- **The honest, sharp version of S3:** `[HEURISTIC]` (rigorous only conditionally on Interface 7.1 / controlled chain models)
  What *is* true is a controlled statement about the manifold $W = B \times \mathbb{CP}^2$ upstairs at resolution $\varepsilon_i \ll \eta_i \ll \delta_k$:
  - **What "slice signature of $M/K_i$" actually means:** One does *not* take a manifold signature of the wild quotient $X_i = M/K_i$. Instead, one models $W = B \times \mathbb{CP}^2$ by a shrinking-mesh triangulation (or $\eta_i$-nerve) of mesh $\eta_i \downarrow 0$ with $\varepsilon_i \ll \eta_i \ll \delta_k$. Because $K_i$-orbits have diameter $\le \varepsilon_i \ll \eta_i$, $K_i$ is invisible at mesh $\eta_i$: the quotient group $G_i = H/K_i \cong C_{p^{a_i}}$ acts up to $\varepsilon_i$-blur (Edwards–Kirby isotopy) on the $\eta_i$-chain model of $W$, producing a controlled symmetric algebraic Poincaré complex $(V_i, b_i)$ over $\mathbb{Q}[G_i]$ controlled over the smooth lens detector $L^{2M-1}(p^k)$.
  - **Why the paradox bites:** Upstairs on $W$, *local* Poincaré duality holds at mesh $\eta_i$ (the exact property Wall's Poincaré complexes lack!), so iterated sheet-peeling ($\nu_k^s = 0$ over $s$ geodesic balls of $L^{2M-1}(p^k)$) forces $\operatorname{Sign}_{G_i}(g) = 0$ for all $g \notin Q_i = p^k G_i$, which by 3-line Fourier restriction gives $p^k \mid \sigma(V_i, b_i)$. Simultaneously, the $\varepsilon_i$-closeness of the $K_i$-orbits to points in $W$ preserves the degree-1 Thom–Milnor slice signature $\sigma(V_i, b_i) = 1$ (or $+2$ with the 3-cylinder reflection $\iota$). Thus it is **local Poincaré duality on $W$** (not mere global Poincaré duality on $X_i$) that turns the naive "$1 = p \cdot 1$" slogan into a contradiction.

### Step 4 Analysis
| Space / category | Multiplicativity $\sigma(\widetilde{X}) = d\cdot\sigma(X)$? | Mechanism / Obstruction | Status |
|---|---|---|---|
| Closed oriented smooth $4k$-manifold | **Yes** | Naturality of $L_k(\tau)$ under local diffeomorphisms + $\pi_*[\widetilde{M}] = d[M]$ | `[CLASSICAL: Milnor–Stasheff 1974, Thm. 19.4, p. 224, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]` |
| Closed oriented PL / $\mathbb{Q}$-homology $4k$-manifold | **Yes** | Naturality of combinatorial $\ell_k$ under local PL homeomorphisms | `[CLASSICAL: Milnor–Stasheff 1974, Thm. 20.6, p. 239, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]` |
| Closed oriented topological $4k$-manifold | **Yes** | Topological transversality (Schafer) or Lipschitz signature operator (Lück–Schick) or rational $\Omega_*^{\mathrm{top}}(B\Gamma)$ (Weinberger) | `[CLASSICAL: Schafer 1970, Thm. 8; Lück–Schick, Thm. 0.2, https://arxiv.org/html/math/0209161v3]` |
| Oriented finite Poincaré $4$-complex | **No** (fails by multiples of 8) | Wall's $Y$ with $\pi_1 = \mathbb{Z}/p$, $E_8$ on $\Lambda_0$ + $4H$ on $\Lambda_1$: $\sigma(\widetilde{Y}) = \sigma(Y) = 8$ | `[CLASSICAL: Wall 1967, Cor. 5.4.1, pp. 242–243, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallpoincare.pdf]` |
| Wild quotient $X_i = M/K_i$ | **Not defined directly** | Nowhere $1$-LC, $\dim_\mathbb{Z} = N+2$; must be replaced by controlled $\eta_i$-chain model of $W$ over $L^{2M-1}(p^k)$ (Interface 7.1) | `[HEURISTIC]` |

### Step 5 Suggestions
**Sharper question for Loop 4:** Which *other* geometric constructions in Milnor–Stasheff (Thom spaces, Gysin sequence, Euler class as obstruction, Stiefel–Whitney numbers, higher generators of $\Omega_* \otimes \mathbb{Q}$) could produce a "persistent class" visible in Euclidean space $\mathbb{R}^N$, and why does the signature / $L_1(\mathbb{CP}^2)$ beat all of them?

---

## Loop 4 — Other geometric constructions in Milnor–Stasheff as candidates for a "persistent class" in $\mathbb{R}^N$

### Step 1 Reflect
Candidate constructions from Milnor–Stasheff:
1. **Thom class / Thom isomorphism** (§10, Theorem 10.4) and **diagonal class** (§11.3–11.4).
2. **Euler class as obstruction** (§9, §11.5 Corollary 11.12: $e(\tau)[M] = \chi(M)$; §12.3) and **Gysin sequence** (§12.1, Theorem 12.2).
3. **Stiefel–Whitney numbers of $\mathbb{RP}^{2k}$** (§4.4, §11.6 Wu's formula).
4. **Higher generators $\mathbb{CP}^{2m}$ of $\Omega_* \otimes \mathbb{Q}$** (§18 Corollary 18.9) and non-$L$-genus Pontrjagin numbers (e.g., $p_1^2$ vs $p_2$ in dim 8).
5. **Thom–Pontrjagin collapse map** $S^{n+k} \to \operatorname{Th}(\nu^k)$ (§18.4, Lemma 18.7).
6. **Wu mod-$l$ classes $q_n = \phi^{-1} P^n \phi(1)$** (§19.1, Theorem 19.7, 1974 p. 229: homotopy-invariant mod $l$ combinations of Pontrjagin classes, e.g. $p_n \bmod 3$).

### Step 2 Distill
Evaluate all six constructions against the four hard gates of the Hilbert–Smith endgame: (i) visible in $\mathbb{R}^N$ at all scales, (ii) survives $\mathbb{Z}$-valued / prime-$p$ divisibility for *every* prime $p$, (iii) homotopy-invariant (extractable from controlled chain models without smoothness), and (iv) cobordism-invariant / kills the Menger compactum $\mu^N$ and Wall's Poincaré complexes.

### Step 3 Investigate
Checking each construction directly against Milnor–Stasheff (`characteristic-classes.pdf` / `milnstas.pdf`):
1. **Thom class $u \in H^N(\mathbb{R}^N, \mathbb{R}^N \setminus \{0\}; \mathbb{Z})$ (§10):** `[CLASSICAL: Milnor–Stasheff 1974, §10, pp. 105–114, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
   Produces the persistent localized class $\tau_i = \bar{F}_i^*(u)$ (Brouwer degree 1) at every scale. When $Z = F^{-1}(0)$ is disconnected enough to admit an $H$-equivariant map to $C_{p^k}$ ($s = 1$, Seed Claim **S5**), Brouwer degree alone kills the action. When $Z$ is connected ($s > 1$, **S6**), ordinary cohomology fails because $\pi_! \pi^* = p^k$ makes $\nu_k = 0$ identically (Menger gate $\mu^N$).
2. **Euler class $e(\tau_M)[M] = \chi(M)$ (§11.5, §12.3) & Gysin sequence (§12.1):** `[CLASSICAL: Milnor–Stasheff 1974, §11–12, pp. 115–148, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
   - *Euler characteristic $\chi$:* Multiplicative in finite covers of *all* finite CW-complexes, so it does NOT even distinguish manifolds from Poincaré complexes or Menger-like approximations. Worse, $\chi(S^N \times \mathbb{CP}^2) = 0$ for odd $N$, $\chi$ is *not* a cobordism invariant (so it cannot survive controlled Mayer–Vietoris excision or subdivision in Witt/$L$-theory), and controlled $K$-theory over $\mathbb{R}^N$ vanishes ($K_{-N}(\mathbb{Q}[G]) = 0$).
   - *Gysin sequence (§12.1):* Does NOT by itself produce the persistent degree-1 class, *but* it plays a vital supporting role on the divisibility side! For the circle bundle $S^{2M-1} \to \mathbb{CP}^{M-1}$ and its $\mathbb{Z}/p^k$-quotient $L^{2M-1}(p^k)$, the Gysin sequence computes $H^*(L^{2M-1}(p^k); \mathbb{Z})$ and gives the cup-length / nilpotence of the flat line bundle $c_1(L_\chi) \in H^2(L^{2M-1}(p^k); \mathbb{Z})$ (Seed Claim **S8**).
3. **Stiefel–Whitney numbers of $\mathbb{RP}^{2k}$ (§4.4, §11.6):** `[CLASSICAL: Milnor–Stasheff 1974, §4 & §11, pp. 50–53, 131–138, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
   Homotopy-invariant (by Wu's formula, Theorem 11.14) and cobordism-invariant, *but* $\mathbb{Z}/2$-valued: they cannot detect $p \nmid 1$ for any odd prime $p$, nor $4 \nmid 2$ for $p = 2$, and every 2-fold cover has all Stiefel–Whitney numbers $0 \pmod 2$.
4. **Wu mod-$l$ Pontrjagin classes $q_n(\tau) = \phi^{-1} P^n \phi(1)$ (§19.1, Theorem 19.7, 1974 p. 229):** `[CLASSICAL: Milnor–Stasheff 1974, Thm. 19.7, p. 229, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
   Homotopy-invariant mod $l$ for an odd prime $l$ (e.g., $p_n \bmod 3$ for $l = 3$), *but* torsion-valued ($\mathbb{Z}/l$): a $p$-fold cover multiplies a characteristic number by $p \pmod l$, which only vanishes when $l = p$, and for $l = p$ it is just the mod-$p$ reduction of a rational class (and gives no contradiction if $p$ divides the denominator or $p = 2$).
5. **Higher generators $\mathbb{CP}^{2m}$ of $\Omega_* \otimes \mathbb{Q}$ (Corollary 18.9) vs. non-$L$-genus Pontrjagin numbers:** `[CLASSICAL: Milnor–Stasheff 1974, Cor. 18.9, p. 217 & Cor. 19.6, p. 226 (citing Kahn 1972), https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
   - Replacing $\mathbb{CP}^2$ by $\mathbb{CP}^{2m}$ ($m \ge 2$) works identically ($\sigma(\mathbb{CP}^{2m}) = 1$, $L_m$-slice in $B \times \mathbb{CP}^{2m}$), merely raising dimension by $4(m-1)$ with no new power.
   - Any rational linear combination of Pontrjagin numbers *other* than a multiple of the $L$-genus fails oriented homotopy invariance (Kahn 1972, cited in Milnor–Stasheff 1974 p. 226), so it cannot be extracted from a controlled chain-homotopy model.
6. **Thom–Pontrjagin collapse $S^{n+k} \to \operatorname{Th}(\nu^k)$ (§18.4, Lemma 18.7):** `[CLASSICAL: Milnor–Stasheff 1974, Lem. 18.7, p. 216, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
   For a point $0 \in B \subset \mathbb{R}^N$, the collapse $B/\partial B \cong S^N$ *is* the Thom collapse of the trivial normal bundle of $\{0\} \times \mathbb{CP}^2 \subset B \times \mathbb{CP}^2$ (projected to the first factor), which is literally how the chart reduction in `main.tex` produces $F : S^N \to S^N$.

### Step 4 Analysis
| Milnor–Stasheff construction | $\mathbb{Z}$-valued non-torsion? | Homotopy invariant? | Cobordism invariant? | Distinguishes manifolds from $\mu^N$ / Wall PD$_4$? | Verdict for endgame | Status |
|---|---|---|---|---|---|---|
| Thom class $u \in H^N_c(\mathbb{R}^N)$ (§10) | Yes | Yes | N/A | Fails Menger $\mu^N$ when $s>1$ | Needed as the degree-1 factor, insufficient alone | `[CLASSICAL]` + `[DERIVED]` |
| Euler class / $\chi$ (§11.5, §12.3) | Yes | Yes | **No** | **No** (multiplicative on all CW) | **Ruled out** ($\chi(S^N\times\mathbb{CP}^2)=0$ for odd $N$; $K_{-N}=0$) | `[DERIVED]` |
| Stiefel–Whitney numbers (§4.4, §11.6) | **No** ($\mathbb{Z}/2$) | Yes | Yes | Fails odd $p$ and $p=2$ ($4\nmid 2$) | **Ruled out** | `[DERIVED]` |
| Wu mod-$l$ classes $q_n$ (§19.1) | **No** ($\mathbb{Z}/l$) | Yes | Yes | Only mod $l$ | **Ruled out** (no universal prime-$p$ obstruction) | `[DERIVED]` |
| Non-$L$ Pontrjagin numbers (§16, §19) | Yes | **No** (Kahn 1972) | Yes | N/A | **Ruled out** (not chain-homotopy extractable) | `[CLASSICAL: Milnor–Stasheff 1974, p. 226]` |
| **Signature / $L_1$ on $B \times \mathbb{CP}^2$ (§19–20)** | **Yes** | **Yes** | **Yes** | **Yes** (local PD kills $\mu^N$ and Wall) | **Essentially unique** (up to $\mathbb{CP}^{2m}$) | `[DERIVED]` |

### Step 5 Suggestions
**Sharper question for a second-round refinement (or handoff to `/root`):** Since Milnor–Stasheff §20 realizes $L_1$ via PL point-inverses $f^{-1}(y)$ on rational homology manifolds, and Ranicki–Weiss (2009) realize $L_1$ via local Poincaré duality cosheaves without transversality, can we formulate a *purely finite-scale* geometric bridge between the Thom–Milnor slice signature on $B_r \times \mathbb{CP}^2$ and the controlled Witt class over $L^{2M-1}(p^k)$ — specifically, testing whether the Pardon-style "unimodular invariant self-pairing ($h \smile h = 1$ from $\mathbb{CP}^2$) vs. transfer-form divisibility" can be seen directly in the $E_8$/hyperbolic splitting of Wall's Corollary 5.4.1?

---

## Summary of Verdicts on Seed Claims Touched
- **S2:** **REFINED.** The Thom–Milnor slice signature $\langle L_1(W) \smile f^*(u), [W] \rangle = 1$ is strictly scale-free (`[DERIVED]`) and $N \ge 6$ is literally the unstabilized §20 range $4 < (N+3)/2$; Novikov's theorem preserves $L_1(W)$ under homeomorphisms. However, geometric slicing $f^{-1}(y)$ needs smooth/PL transversality (which $H$-invariant continuous $F$ lacks), and $\tau_i \in H^N_c(U/K_i)$ lives on a wild quotient with no manifold fundamental class or $L$-class, so controlled local Poincaré duality upstairs on $W$ (Ranicki–Weiss / Interface 7.1) is essential.
- **S3:** **REFINED.** Naive "$X_{i+1} \to X_i$ is a $p$-fold cover so $\sigma$ multiplies by $p$" fails both because $X_i = M/K_i$ is not a manifold (nowhere $1$-LC, $\dim_\mathbb{Z} = N+2$) and because Wall's Corollary 5.4.1 (1967, pp. 242–243) gives oriented Poincaré 4-complexes with $\sigma(\widetilde{Y}) = \sigma(Y) = 8$. What makes the contradiction bite is *local* Poincaré duality on $W$ at mesh $\eta_i \ll \delta_k$ (enforcing manifold multiplicativity on the controlled chain model over $L^{2M-1}(p^k)$).
- **S6 (supporting check):** **CONFIRMED.** Verified Wall 1967 Corollary 5.4.1 directly (signature multiplicativity fails for Poincaré complexes with $\sigma(\widetilde{Y}) = \sigma(Y) = 8$, while it holds for closed topological manifolds by Schafer 1970 Theorem 8 / Lück–Schick Theorem 0.2), and confirmed via Milnor–Stasheff §§4, 11–12, 19 that neither $\chi$, Stiefel–Whitney numbers, Wu mod-$l$ classes, nor non-$L$ Pontrjagin numbers can replace the signature.

---

## Round 2

## Loop 5 — Signatures you can see, and stress-testing CORE against Milnor–Stasheff and Wall

### Step 1 Reflect
Candidate geometric realizations and stress-tests for `CORE` (*"Signature behaves like an integer-valued (bounded-denominator), finitely additive, group-invariant measure with total mass fixed by degree one; Haar measure on $\mathbb{Z}_p$ is infinitely divisible; self-similarity $p^k\mathbb{Z}_p \cong \mathbb{Z}_p$ is the scale-freeness; the scale-invariant quantity is the Haar-normalised / $L^2$-type signature, equal to $1$ at every scale"*):
1. Thom's cobordism-invariance of signature (Milnor–Stasheff Lemma 19.3(3)) via the half-dimensional Lagrangian $L = \operatorname{im}(H^{2k}(W) \to H^{2k}(\partial W))$ and Novikov additivity along closed codimension-1 interfaces (Atiyah–Singer 1968 Prop. 7.1; Wall 1969 p. 269).
2. Hirzebruch's signature theorem (Milnor–Stasheff Theorem 19.4) proved by reducing any closed oriented $M^{4k}$ (rationally up to cobordism) to products of actual complex projective spaces $\mathbb{CP}^{2j}$ (Corollary 18.9).
3. Milnor–Stasheff §20 combinatorial Pontrjagin classes $\ell_i$ defined by signatures of generic preimages $f^{-1}(y)$ of maps to spheres — the $L$-class as a "signature density" recording the signature of every codimension-$(n-4i)$ slice, and its scale-free germ on $B_r \times \mathbb{CP}^2$.
4. $\mathbb{CP}^2$ concretely: the projective line $\mathbb{CP}^1 \subset \mathbb{CP}^2$ with self-intersection $+1$, and the visible slice $\{y\} \times \mathbb{CP}^2 \subset B^N \times \mathbb{CP}^2$.
5. Wall's 1967 Corollary 5.4.1 ($\sigma(\widetilde{Y}) = \sigma(Y) = 8$) as a concrete picture of what fails without local duality, AND Wall's 1969 *Non-Additivity of the Signature* (Hopf $D^2$-bundle over $S^2$ cut into two contractible 4-balls of signature $0$) as a sharp counterexample to naive spatial additivity of signature.
6. What is *actually* used in the purely geometric proof of $\sigma(\widetilde{M}) = d \cdot \sigma(M)$ via $\pi^* L = L$ and $\pi_*[\widetilde{M}] = d[M]$.

### Step 2 Distill
Assemble a self-contained geometric exposition **"Signatures you can see"** covering (1)–(5) with exact theorem/lemma/page numbers and verified URLs, then deliver a sharp verdict on `CORE` (item 6) separating where signature genuinely acts as a local/additive density (closed covers via $\pi^* L = L$; Novikov gluing without corners; spectral/character dual $\widehat{\mathbb{Z}_p}$ in O) from where spatial additivity fails (Wall 1969 non-additivity with corners; Wall 1967 non-multiplicativity without local duality).

### Step 3 Investigate
Opened and verified C. T. C. Wall, *Non-Additivity of the Signature*, Inventiones Math. 7 (1969), 269–274 (`https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf`), alongside Milnor–Stasheff (1974) §§17–20 (`https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf`), Wall (1967) (`https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallpoincare.pdf`), Ranicki–Weiss (2009) (`https://arxiv.org/html/0901.0819v2`), and Lück–Schick (`https://arxiv.org/html/math/0209161v3`).

---

### Signatures you can see

#### 1. Why a boundary has signature zero, and Novikov additivity as a picture
- **Thom's boundary lemma with the geometric Lagrangian:** `[CLASSICAL: Milnor–Stasheff 1974, Lem. 19.3(3), p. 224, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]` + `[DERIVED]`
  Suppose a closed oriented $4k$-manifold $M^{4k}$ bounds a compact oriented $(4k+1)$-manifold $W^{4k+1}$ ($j : M = \partial W \hookrightarrow W$). Look at the middle cohomology $H^{2k}(M; \mathbb{Q})$ with its symmetric cup-product intersection form $Q(a,b) = \langle a \smile b, [M] \rangle$. Define the subspace
  \[
  L := \operatorname{im}\bigl(j^* : H^{2k}(W; \mathbb{Q}) \longrightarrow H^{2k}(M; \mathbb{Q})\bigr).
  \]
  Geometrically (in Poincaré dual homology $H_{2k}(M; \mathbb{Q})$), $L$ consists of those $2k$-cycles in $M$ that are *cut out as boundaries* of $(2k+1)$-chains inside $W$ — equivalently, $L = \ker(j_* : H_{2k}(M; \mathbb{Q}) \to H_{2k}(W; \mathbb{Q}))$ by the Poincaré–Lefschetz duality diagram of Loop 1. Two visible facts follow immediately:
  1. *Self-orthogonality ($L \subseteq L^\perp$):* If two $2k$-cycles in $M$ both bound $(2k+1)$-chains in $W$, pushing one slightly into the interior of $W$ makes them disjoint, so their algebraic intersection in $M$ is $0$; cohomologically, $\langle j^*x \smile j^*y, \partial_*[W,M] \rangle = \langle \delta j^*(x \smile y), [W,M] \rangle = 0$.
  2. *Half dimension ($\dim L = \frac{1}{2}\dim H^{2k}(M; \mathbb{Q})$):* Exactness of $H^{2k}(W) \xrightarrow{j^*} H^{2k}(M) \xrightarrow{\delta} H^{2k+1}(W,M)$ combined with Poincaré–Lefschetz duality $H^{2k+1}(W,M) \cong H_{2k}(W) \cong H^{2k}(W)^*$ forces $\dim \operatorname{im}(j^*) = \dim \ker(\delta) = \dim H^{2k}(M) - \dim \operatorname{im}(j^*)$.
  A nondegenerate symmetric form with a half-dimensional isotropic subspace $L = L^\perp$ (a *Lagrangian*) splits as a direct sum of hyperbolic planes $\langle +1 \rangle \oplus \langle -1 \rangle$, so $\sigma(M^{4k}) = 0$.
- **Novikov additivity as a picture:** `[CLASSICAL: S. P. Novikov, proved in M. F. Atiyah & I. M. Singer, Ann. of Math. 87 (1968), Prop. 7.1 (recalled-not-verified directly; cited and stated verbatim in C. T. C. Wall, Invent. Math. 7 (1969), p. 269, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf)]`
  Let $Y_-^{4k}$ and $Y_+^{4k}$ be compact oriented $4k$-manifolds with a common *closed* boundary $\partial Y_- = X_0 = -\partial Y_+$, and glue them to form the closed manifold $Y = Y_- \cup_{X_0} Y_+$. Then
  \[
  \sigma(Y) = \sigma(Y_-) + \sigma(Y_+),
  \]
  where the signature of a manifold-with-boundary $(Y_\pm, X_0)$ is the signature of the induced nondegenerate form on $\operatorname{im}(H_{2k}(Y_\pm; \mathbb{R}) \to H_{2k}(Y_\pm, X_0; \mathbb{R}))$ (killing the radical $\operatorname{im}(H_{2k}(X_0))$). **The picture:** when $X_0$ is closed ($\partial X_0 = \emptyset$), any new $2k$-cycle in $Y$ that crosses the seam $X_0$ must meet $X_0$ in a closed $(2k-1)$-cycle that bounds on both sides; all such seam-crossing cycles pair with the radical $S = \operatorname{im}(H_{2k}(X_0))$ to form hyperbolic planes of signature $0$ (Wall 1969, p. 272: $K = L \oplus L^\perp$ with $L = 0$ when $Z = \partial X_0 = \emptyset$, so $\sigma(K) = 0$).

#### 2. Hirzebruch's signature theorem: realizing every signature by actual projective spaces
`[CLASSICAL: Milnor–Stasheff 1974, Cor. 17.5 p. 204, Thm. 18.8 & Cor. 18.9 p. 217, Lem. 19.2–19.3 & Thm. 19.4 pp. 223–226, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
By Thom's Theorem 18.8 and Corollary 18.9, the rational oriented cobordism ring is a polynomial algebra generated by even complex projective spaces:
\[
\Omega_* \otimes \mathbb{Q} \;\cong\; \mathbb{Q}[\mathbb{CP}^2, \mathbb{CP}^4, \mathbb{CP}^6, \dots].
\]
Geometrically, for *any* closed oriented smooth $4k$-manifold $M^{4k}$, there exists a positive integer $m \ge 1$ and integers $c_I$ (indexed by partitions $I = (i_1,\dots,i_r)$ of $k$) such that $m$ disjoint copies of $M^{4k}$ are oriented cobordant to a disjoint union of signed products of projective spaces:
\[
m \cdot M^{4k} \;\sim_{\text{cob}}\; \sum_{I \vdash k} c_I \,\bigl(\mathbb{CP}^{2i_1} \times \cdots \times \mathbb{CP}^{2i_r}\bigr).
\]
Because both the signature $\sigma$ (Lemma 19.3) and Hirzebruch's $L$-genus $L[M] = \langle L_k(p_1,\dots,p_k), [M] \rangle$ (Lemma 19.2) are ring homomorphisms $\Omega_* \otimes \mathbb{Q} \to \mathbb{Q}$, and both evaluate to $+1$ on every generator $\mathbb{CP}^{2k}$ (Theorem 19.4, pp. 224–226), they agree identically: $\sigma(M^{4k}) = L_k[M^{4k}] = \frac{1}{m}\sum_I c_I$. In dimension 4 ($\Omega_4 \cong \mathbb{Z}$, p. 204 / LaTeX p. 207), no multiple $m$ is even needed: every closed oriented smooth 4-manifold $M^4$ is literally oriented cobordant to $\sigma(M^4)$ copies of $\mathbb{CP}^2$ (with sign)! That is the most concrete geometric meaning of signature: it counts the net number of $\mathbb{CP}^2$'s you get after cobording $M^4$ down to projective planes.

#### 3. Milnor–Stasheff §20: the $L$-class as a "signature density" of slices, and its scale-free germ
`[CLASSICAL: Milnor–Stasheff 1974, Lem. 20.1–20.5, Thm. 20.6–20.7, pp. 232–242, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]`
For a compact oriented $n$-manifold $M^n$ (or triangulated rational homology $n$-manifold $K^n$), Milnor–Stasheff §20 defines the rational $L$-classes $\ell_i \in H^{4i}(K^n; \mathbb{Q})$ *without any vector bundles or curvature*, purely by slicing with maps to spheres:
- Take any PL (or smooth) map $f : K^n \to \Sigma^{n-4i}$ (where $\Sigma^r = \partial\Delta^{r+1} \cong S^r$). By Lemma 20.5 (p. 236), over the interior $U$ of any top simplex of a subdivision making $f$ simplicial, $f^{-1}(U) \cong U \times f^{-1}(y)$, so the generic fiber $f^{-1}(y)$ is a compact oriented rational homology $4i$-manifold (Lemma 20.3, p. 235).
- Its signature $\sigma(f) := \sigma(f^{-1}(y)) \in \mathbb{Z}$ is independent of the generic point $y$ and depends only on the homotopy class of $f$ (Lemmas 20.3–20.4, pp. 235–236).
- In the stable range $4i < (n-1)/2$, Serre's cohomotopy theorem identifies $\pi^{n-4i}(K^n) \otimes \mathbb{Q} \cong H^{n-4i}(K^n; \mathbb{Q})$, so Theorem 20.6 (p. 239) yields a unique class $\ell_i(K^n) \in H^{4i}(K^n; \mathbb{Q})$ satisfying
  \[
  \langle \ell_i(K^n) \smile f^*(u), [K^n] \rangle \;=\; \sigma\bigl(f^{-1}(y)\bigr)
  \]
  for every map $f : K^n \to \Sigma^{n-4i}$ (and Theorem 20.7, p. 241, proves $\ell_i(M^n) = L_i(p_1,\dots,p_i)$ for smooth $M^n$).
- **Why this is a "signature density" and an infinite family of slice-recording classes:** As $i = 0, 1, 2, \dots$ varies (stabilizing $K^n \times \Sigma^m$ for large $m$, p. 241 / LaTeX p. 243), the total $L$-class $\ell(K) = 1 + \ell_1 + \ell_2 + \cdots$ is a complete system of cohomology classes whose pairing against *any* codimension-$(n-4i)$ framed slice $f^{-1}(y)$ returns its integer signature. On an open subset $U \subset K^n$ (using compactly supported maps $f : (U, \text{outside compact}) \to (S^{n-4i}, \infty)$ and Borel–Moore fundamental class $[U]^{\mathrm{BM}}$; compare Ranicki–Weiss `https://arxiv.org/html/0901.0819v2`, §1), $\ell_i(U) = \ell_i(K^n)|_U$ restricts naturally.
- **Scale-free germ at a point of $\mathbb{R}^N \times \mathbb{CP}^2$:** `[DERIVED]` Restricting to concentric balls $W_r = B_r \times \mathbb{CP}^2 \subset \mathbb{R}^N \times \mathbb{CP}^2$ ($r > 0$), $\ell_1(W_r) = 1 \times a^2$ is invariant under radial rescaling $\lambda_r(x,z) = (rx, z)$, and the compactly supported orientation classes $u_r \in H^N_c(B_r; \mathbb{Z})$ match under extension-by-zero $j_{r',r!}(u_{r'}) = u_r$. Hence the germ pairing $\langle \ell_1(W_r) \smile \mathrm{pr}_1^*(u_r), [W_r]^{\mathrm{BM}} \rangle = 1$ is strictly independent of $r > 0$ — the signature density is literally constant "down, down, down" through every Euclidean scale.

#### 4. $\mathbb{CP}^2$ concretely: the visible generator and the slice in $B^N \times \mathbb{CP}^2$
`[CLASSICAL: Milnor–Stasheff 1974, Thm. 14.4 & 14.10, §19 p. 225, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf]` + `[DERIVED]`
Inside $\mathbb{CP}^2 = \{[z_0:z_1:z_2]\}$, consider the complex projective line $L_1 = \{z_2 = 0\} \cong \mathbb{CP}^1 \cong S^2$. It represents the generator $[L_1] \in H_2(\mathbb{CP}^2; \mathbb{Z}) \cong \mathbb{Z}$ (Poincaré dual to $a \in H^2(\mathbb{CP}^2; \mathbb{Z})$). Perturb $L_1$ to a second distinct line $L_2 = \{z_1 = 0\} \cong \mathbb{CP}^1$. They intersect transversely in the single point $[1:0:0]$, and because both are complex submanifolds their tangent spaces $T_{[1:0:0]}L_1 \oplus T_{[1:0:0]}L_2 = \mathbb{C} \oplus \mathbb{C} = T_{[1:0:0]}\mathbb{CP}^2$ match the complex orientation with sign $+1$. Thus $[L_1] \cdot [L_1] = +1$, the intersection matrix on $H_2(\mathbb{CP}^2; \mathbb{Q})$ is $(+1)$, and $\sigma(\mathbb{CP}^2) = +1$ (equivalently $p_1(\mathbb{CP}^2) = 3a^2$, so $L_1(\mathbb{CP}^2) = \frac{1}{3}p_1 = a^2$ evaluates to $+1$).
Now take $W = B^N \times \mathbb{CP}^2$ (with $N \ge 6$, which is already in the unstabilized §20 range $4 < (N+3)/2$). For the projection $\mathrm{pr}_1 : (B^N, \partial B^N) \times \mathbb{CP}^2 \to (B^N, \partial B^N)$, the preimage of any interior point $y \in \operatorname{int}(B^N)$ is literally the copy $\{y\} \times \mathbb{CP}^2$ carrying the visible projective line $\{y\} \times \mathbb{CP}^1$ of self-intersection $+1$. For any continuous degree-1 map $F : (B^N, \partial B^N) \to (D^N, S^{N-1})$, the cohomological slice signature $\langle L_1(W) \smile (F \circ \mathrm{pr}_1)^*(u), [W, \partial W] \rangle$ stays $+1$ by homotopy invariance — even when $F^{-1}(y)$ is wild — and any smooth/PL approximation $\tilde{F}$ rel $\partial B^N$ has generic preimage $\tilde{F}^{-1}(y) \times \mathbb{CP}^2$ consisting of a finite signed collection of copies of $\mathbb{CP}^2$ whose signs sum to $+1$.

#### 5. Wall 1967 Corollary 5.4.1 concretely: what goes wrong without local duality
`[CLASSICAL: C. T. C. Wall, Ann. of Math. (2) 86 (1967), Thm. 5.4 & Cor. 5.4.1, pp. 242–243, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallpoincare.pdf]`
For any prime $p$, Wall builds an oriented 4-dimensional Poincaré complex $Y$ with $\pi_1(Y) = \mathbb{Z}/p = \langle T \rangle$ whose universal $p$-sheeted cover $\widetilde{Y}$ has $H_2(\widetilde{Y}) = \Lambda_1 \oplus \Lambda_1 \oplus \Lambda^8$ ($\Lambda = \mathbb{Z}[\mathbb{Z}/p]$, $\Lambda_0 = \mathbb{Z}$, $\Lambda_1 = \mathbb{Z}[\zeta_p]$). The intersection form on the free summand $\Lambda^8$ is built by gluing two unimodular pieces that agree mod $p$:
- on the $T$-invariant sector ($\Lambda^8 \otimes_\Lambda \Lambda_0 \cong \mathbb{Z}^8$, governing the base $Y$): the positive-definite even unimodular $E_8$ lattice (signature $+8$);
- on the $p-1$ oscillating character sectors ($\Lambda^8 \otimes_\Lambda \Lambda_1 \cong \Lambda_1^8$, where $T$ acts by $\zeta_p^j$, $j \not\equiv 0 \pmod p$): four hyperbolic planes $4H$ (signature $0$ on every non-trivial character $\chi \ne 1$).
**The concrete picture:** In the character decomposition $H_2(\widetilde{Y}; \mathbb{C}) = \bigoplus_{j=0}^{p-1} V(\chi_j)$, *all* the signature $+8$ sits on the trivial character $j = 0$, while every non-trivial character $j = 1, \dots, p-1$ has signature $0$. Consequently $\sigma(Y) = 8$ and $\sigma(\widetilde{Y}) = 8 + 0 + \cdots + 0 = 8 \ne 8p$! If $Y$ were a closed topological 4-manifold, every point would have a Euclidean neighborhood $U \cong \mathbb{R}^4$ lifting to $p$ disjoint copies upstairs, forcing the $L$-class density to integrate to $p$ times as much on $\widetilde{Y}$ (equivalently forcing all character signatures $m(\chi_j)$ to be equal). Because a Poincaré complex only has *global* cap-product duality on $Y$ and no local Euclidean neighborhoods / local Poincaré duality cosheaf (Ranicki–Weiss 2009), the $E_8$ signature can sit entirely in the $T$-invariant sector without replicating across the $p$ sheets.

#### 6. Verdict on CORE from the Milnor–Stasheff / Wall side, and what $\pi^* L = L$ actually uses
- **Purely geometric proof of multiplicativity $\sigma(\widetilde{M}) = d \cdot \sigma(M)$ via $\pi^* L = L$ — what is actually used:** `[DERIVED]` + `[CLASSICAL: Milnor–Stasheff 1974, Thm. 19.4 p. 224 & Thm. 20.6 p. 239, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf; Schafer 1970 Thm. 8 as cited in Lück–Schick Thm. 0.2, https://arxiv.org/html/math/0209161v3; Ranicki–Weiss 2009 §1, https://arxiv.org/html/0901.0819v2]`
  The one-line calculation
  \[
  \sigma(\widetilde{M}^{4k}) = \langle L_k(\widetilde{M}), [\widetilde{M}] \rangle = \langle \pi^* L_k(M), [\widetilde{M}] \rangle = \langle L_k(M), \pi_*[\widetilde{M}] \rangle = d \cdot \langle L_k(M), [M] \rangle = d \cdot \sigma(M)
  \]
  is *purely geometric*, and it uses **exactly three inputs**:
  1. **Existence of a local tangential $L$-class** $L_k(M) \in H^{4k}(M; \mathbb{Q})$ satisfying $\sigma(M) = \langle L_k(M), [M] \rangle$ (smooth: Hirzebruch Thm. 19.4; PL/$\mathbb{Q}$-homology: Thom–Milnor Thm. 20.6; TOP: Kirby–Siebenmann / Schafer 1970 Thm. 8, or Ranicki–Weiss 2009 local Poincaré duality cosheaf).
  2. **Local naturality $\pi^* L_k(M) = L_k(\widetilde{M})$** under local homeomorphisms (smooth: $d\pi : \tau_{\widetilde{M}} \xrightarrow{\cong} \pi^*\tau_M$; PL: simplicial pullback in Lemma 20.5; TOP: $\pi$ pulls back the topological tangent $\mathbb{R}^{4k}$-bundle / local Poincaré duality cosheaf).
  3. **Covering degree on the fundamental class:** $\pi_*[\widetilde{M}] = d[M] \in H_{4k}(M; \mathbb{Z})$.
  Drop input (1)+(2) (local tangential / local duality structure) and keep only global Poincaré duality, and the proof breaks immediately — Wall's Corollary 5.4.1 is the exact witness.
- **Verdict on `CORE`:** **REFINED (TRUE on the spectral/character side and on closed covers; FALSE as a literal spatial measure on manifold pieces with corners).**
  1. **Where `CORE` is sharp:** On closed oriented manifolds, Hirzebruch's formula $\sigma(M) = \langle L(M), [M] \rangle$ makes the signature behave like an integral of a local density, so under a $d$-fold cover $\sigma(\widetilde{M})/d = \sigma(M)$ — the Haar-normalized ($L^2$/von Neumann) signature IS scale-invariant (Lück–Schick, Theorem 0.2, `https://arxiv.org/html/math/0209161v3`). Even better, in OpenAI's proof (O Def. 6.3, Prop. 6.4–6.7, audited in `endgame_digest.md`), the finitely additive, rotation-invariant, bounded-denominator charge $D \mapsto z_D$ is literally defined on subsets $D \subset \Lambda = \widehat{\mathbb{Z}_p}$ of the **Pontryagin dual** (via orthogonal spectral projectors $e_D$), and in Dabrowski's proof (D §6–7) the equivariant signature decomposes as integer weights $m(\chi)$ on $\widehat{G_i}$. On the *character dual*, orthogonality of eigenspaces makes signature genuinely finitely additive!
  2. **Where `CORE` fails if read as a *spatial* measure on pieces of $M$:** `[CLASSICAL: C. T. C. Wall, Non-Additivity of the Signature, Invent. Math. 7 (1969), pp. 269–274, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf]`
     Wall (1969, p. 269 & Theorem p. 271) proves that if two compact oriented $4k$-manifolds $Y_-, Y_+$ are glued along a common boundary piece $X_0$ whose own boundary $Z^{4k-2} = \partial X_0$ is nonempty (gluing *with corners*), then
     \[
     \sigma(Y_- \cup_{X_0} Y_+) \;=\; \sigma(Y_-) + \sigma(Y_+) - \sigma(V; A, B, C),
     \]
     where $V = H_{2k-1}(Z; \mathbb{R})$ carries the skew-symmetric intersection pairing and $\sigma(V; A, B, C)$ is the Maslov triple-Lagrangian signature of the three kernels $A, B, C \subset V$ into $X_-, X_0, X_+$. **Concrete counterexample (Wall 1969, p. 269):** Take the Hopf $D^2$-bundle over $S^2$, which is $\mathbb{CP}^2 \setminus \operatorname{int}(D^4)$ (signature $+1$), and cut $S^2 = D^2_+ \cup_{S^1} D^2_-$ into upper and lower hemispheres. Each half $Y_\pm \cong D^2 \times D^2$ is contractible and has **signature $0$**, yet their union along $X_0 = S^1 \times D^2$ (corner $Z = \partial X_0 = T^2$) has **signature $+1$**! All of the signature lives in the Maslov corner defect $-\sigma(H_1(T^2); A, B, C) = +1$, NOT in the pieces $Y_\pm$.
  3. **Takeaway for the group:** State `CORE` with precision: signature is **not** a spatial measure on cornered patches of $M$ (Wall 1969 kills that); rather, **local Poincaré duality** (or the $L$-class cocycle) forces the **spectral / Fourier dual** weights $m(\chi)$ on $\widehat{G_i}$ (or charge $z_D$ on $\Lambda = \widehat{\mathbb{Z}_p}$) to be a finitely additive, rotation-invariant, bounded-denominator measure — and *that* dual measure collides with the degree-1 total mass!

### Step 4 Analysis
| Geometric picture | Exact Milnor–Stasheff / Wall reference | What it shows for `CORE` | Status |
|---|---|---|---|
| Lagrangian $L = \operatorname{im}(H^{2k}(W) \to H^{2k}(\partial W))$ | Milnor–Stasheff 1974, Lem. 19.3(3), p. 224 | Boundaries have $\sigma = 0$; basis of Witt equivalence and Novikov additivity ($Z = \emptyset$) | `[CLASSICAL]` + `[DERIVED]` |
| $\Omega_* \otimes \mathbb{Q} \cong \mathbb{Q}[\mathbb{CP}^{2k}]$ | Milnor–Stasheff 1974, Cor. 18.9 p. 217, Thm. 19.4 pp. 224–226 | Every signature is realized by actual $\mathbb{CP}^{2k}$ products; $\sigma(\mathbb{CP}^2) = +1$ via $[\mathbb{CP}^1]^2 = +1$ | `[CLASSICAL]` |
| Combinatorial $\ell_i$ via $f^{-1}(y)$ | Milnor–Stasheff 1974, Lem. 20.1–20.5, Thm. 20.6–20.7, pp. 232–242 | $L$-class is a "signature density" for slices; scale-free germ on $B_r \times \mathbb{CP}^2$ | `[CLASSICAL]` + `[DERIVED]` |
| Multiplicativity via $\pi^* L = L$ | Milnor–Stasheff Thm. 19.4, 20.6; Schafer 1970 Thm. 8; Lück–Schick Thm. 0.2 | Purely geometric proof needs local tangential $L$-class + local naturality + $\pi_*[\widetilde{M}] = d[M]$ | `[CLASSICAL]` + `[DERIVED]` |
| Wall 1967 Cor. 5.4.1 ($\sigma(\widetilde{Y}) = \sigma(Y) = 8$) | Wall 1967, pp. 242–243 | Without local duality, $E_8$ sits on trivial character while $\chi \ne 1$ are hyperbolic ($4H$) | `[CLASSICAL]` |
| Wall 1969 Non-Additivity ($\mathbb{CP}^2 \setminus D^4 = (D^2)^2 \cup_{S^1\times D^2} (D^2)^2$) | Wall 1969, p. 269 & Thm. p. 271 | **Kills naive spatial additivity** of signature on cornered pieces; `CORE`'s additive measure lives on the **Fourier/character dual** (or closed covers), not spatial patches with corners | `[CLASSICAL]` + `[DERIVED]` |

### Step 5 Suggestions
For the final synthesis (`ENDGAME_GEOMETRY.md`), pair Wall's two counterexamples side-by-side: Wall 1969 (Hopf bundle $\mathbb{CP}^2 \setminus D^4$ cut into two $0$-signature balls) explains why you cannot cut $M$ spatially into $p^k$ pieces to get a spatial measure, while Wall 1967 ($\sigma(\widetilde{Y}) = \sigma(Y) = 8$) explains why you cannot drop local Poincaré duality — together they pin down *exactly* why both controlled local duality AND passing to the character/spectral dual (Fourier weights $m(\chi)$ or charge $z_D$) are unavoidable in the endgame.

