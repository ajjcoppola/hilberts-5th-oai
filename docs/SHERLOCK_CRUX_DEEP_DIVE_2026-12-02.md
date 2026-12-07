# Sherlock Deep Dive: Why the Character Crux Works, Why \(Z_k\) / Pardon Don't Give Euclidean \(p^k\)-Sheets, and \(n+2\) vs \(\infty\)

**Authors:** `ajjax.coppola` *(AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness)* and **Alan J. Coppola** *(Second author and human editor, `ajjcoppola@gmail.com`)*. See [`AI_DISCLAIMER.md`](AI_DISCLAIMER.md) and [`AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf).

**Date:** 2026-12-02  
**Repo:** https://github.com/ajjcoppola/hilberts-5th-oai  
**Honesty:** Internal Sherlock research note (Ajjax–Alan lab register). Explains the exact geometric/algebraic crux of the 2026 OpenAI and Dabrowski preprints, checks literature status, and isolates concrete geometric routes toward a cleaner proof. **Not** a claim of a standalone classical Hilbert–Smith proof.

Companion artifacts:
- Loop 2 harness & numerical checks (Ticks 6–10): [`../scripts/geometric_crux_deep_dive_loop2.py`](../scripts/geometric_crux_deep_dive_loop2.py), [`../counterexamples/hilbert-smith/GEOMETRIC_CRUX_LOOP2_LOG.md`](../counterexamples/hilbert-smith/GEOMETRIC_CRUX_LOOP2_LOG.md)
- Main geometric crux note: [`GEOMETRIC_CRUX_PARDON_BLEND.md`](GEOMETRIC_CRUX_PARDON_BLEND.md)
- New figures: [`figures/pardon_blend/fig5_character_fourier_lens_vs_padic.png`](figures/pardon_blend/fig5_character_fourier_lens_vs_padic.png), [`figures/pardon_blend/fig6_orbit_tower_sheets_and_dim.png`](figures/pardon_blend/fig6_orbit_tower_sheets_and_dim.png)

---

## Sherlock Protocol Overview

### Step 1: Reflect (7 candidate sources of why the first geometric summary felt opaque)

1. **Global cohomology kills nontrivial characters:** In ordinary homology/cohomology \(H^d(W^+; \mathbb{C})\), the orientation-preserving group \(G = \mathbb{Z}_p\) acts trivially (\(\lambda = 1\) only), so it looks impossible for \(p^k\) character sectors to carry equal nonzero pieces of a degree-\(1\) map.
2. **Sheet-count vs. fold-cancellation:** Away from \(\infty\), fiber cardinality or Euler characteristic is not homotopy invariant (folds add \(+2\) sheets), obscuring why quadratic forms / Witt signatures appear at all.
3. **Mixed stalks with fixed points:** On the global Haar map \(a : Y \to S^d\), fixed points of \(G\) contribute exclusively to the trivial character bucket \(D_0\), making it look as if \(z_0(a) \neq z_1(a)\).
4. **The \(Z_k = W/(p^k G)\) mirage:** Because a deep subgroup \(p^k G \cong \mathbb{Z}_p\) moves points by \(< \eta_k \ll 1\), \(Z_k = W/(p^k G)\) looks macroscopically Euclidean and maps \(p^k\)-to-\(1\) onto \(Y = W/G\) over free orbits — making it unclear why \(Z_k\) (or Pardon's 2013 hull \(Z\)) doesn't directly supply \(p^k\) Euclidean manifold sheets.
5. **Orbit dimension \(n+2\) vs. \(\infty\) ambiguity:** Yang proved \(\dim_{\mathbb{Z}}(M/\mathbb{Z}_p) = n+2\), yet covering dimension \(\dim(M/\mathbb{Z}_p)\) could be \(n+2\) or \(\infty\), leaving unclear what is proved, what is open even on compacta, and how the 2026 proofs avoid assuming \(\dim < \infty\).
6. **Non-commutativity of Haar averaging and spatial smoothing:** Why can't we spatially mollify the Haar coordinate map \(F_0(x) = \int_H hx \, d\mu(h)\) to apply Sard's theorem and cut out a smooth \(4\)-manifold fiber \(\mathbb{CP}^2\)?
7. **Hidden divergence between OpenAI and Dabrowski on idempotents:** Why does OpenAI avoid splitting quotient idempotents via \(2e_i - \mathrm{id}\) (paying a \(2^{e_d}\) denominator), while Dabrowski pays zero \(2\)-power denominator on \(S^n \times \mathbb{CP}^2\) at the price of an infinite sequence category \(\mathcal{A}_{\mathbf{G}}(T)\) and negative \(K\)-theory?

### Step 2: Distill (3 root causes)

1. **The character crux is three moves working together:** (i) punching out a small ball \(U \ni b_a = a(y_\infty)\) in the target sphere \(S^d\) **severs the glue at \(\infty\)** so nontrivial characters survive; (ii) **quadratic signature** cancels folds (\(\langle+1\rangle \perp \langle-1\rangle = 0\)) during homotopy while keeping characters orthogonal; and (iii) \(D_s\) acts on the **target** sphere (multiplying every bucket by \(s\) without mixing characters) so deforming into the \(p^k\) disjoint Euclidean chambers \(W_0 \sqcup \cdots \sqcup W_{p^k-1}\) lets the Fourier phase \(\beta(x) = \zeta^r\) equate all \(p^k\) buckets.
2. **\(Z_k = W/(p^k G)\) is Euclidean at scale \(1\) but anti-Euclidean at scale \(0\):** Because \(p^k G \cong \mathbb{Z}_p\), \(Z_k\) still has \(\dim_{\mathbb{Z}}(Z_k) = n+2\) and lacks Poincaré duality. Genuine Euclidean \(p^k\)-sheets exist **only upstairs in \(W\) over a tiny patch \(V \subset Y\)**, never globally. Pardon (2013) got a \(p\)-sheeted manifold cover only by replacing \(\partial Z\) with an embedded \(2\)-surface \(F^2\) and invoking \(2\)-dimensional Nielsen realization — false in dimension \(\ge 3\).
3. **Covering dimension \(\dim(M/\mathbb{Z}_p) \in \{n+2, \infty\}\) is an unresolved dichotomy (while \(\dim_{\mathbb{Z}} = n+2\) always):** Both 2026 proofs deliberately avoid bounding \(\dim(Y)\) — OpenAI via Serre's finiteness of \(\pi_j(S^d)\) (\(j > d\) odd) on one finite nerve \(|N\mathcal{V}|\), and Dabrowski by mapping one finite trivializing cover of the \(C_p\)-cover \(Z^+/H' \to Z^+/H\) into an external lens sphere \(T = S^{2m-1}\).

---

## Step 3 & 4: Investigation and Comprehensive Analysis

### 1. Why the character + quadratic signature argument actually works

![Fig 5: Why the character argument works](figures/pardon_blend/fig5_character_fourier_lens_vs_padic.png)

Test the mechanism first on a concrete finite **lens-space toy model** (`Model M5`): let \(C_p\) act freely on \(S^3\) with quotient \(q : S^3 \to L(p,1)\), and let \(a : L(p,1) \to S^3\) pinch one small ball \(V \subset L(p,1)\) onto \(S^3 \setminus \{b\}\) and send \(L(p,1) \setminus V\) to the south pole \(b\).

- **In global cohomology \(H^3(S^3; \mathbb{C}) \cong \mathbb{C}\):** \(C_p\) preserves orientation on connected \(S^3\), so \(C_p\) acts by \(+1\) (purely the trivial character \(\lambda = 1\); all nontrivial characters \(\zeta, \dots, \zeta^{p-1}\) vanish!). Why? Because over the south pole \(b\), the preimage \(f_a^{-1}(b) = S^3 \setminus \bigsqcup_{j=0}^{p-1} W_j\) is a connected punctured \(3\)-sphere that **ties all \(p\) sheets together**.
- **After punching out a tiny contractible ball \(U \ni b\) in the target \(S^3\)** (`04-lattice.tex:487`, `prop:contractible-quotient`):
  Over \(S^3 \setminus U \cong D^3\), the glue at \(b\) is gone! Over every point \(x \in S^3 \setminus U\), the fiber \(f_a^{-1}(x)\) consists of \(p\) points cyclically permuted by \(C_p\), so the stalk \((Rf_{a*}\underline{\mathbb{C}})_x \cong \mathbb{C}[C_p] = \bigoplus_{i=0}^{p-1} \mathbb{C}_{\zeta^i}\) contains **every** character \(\zeta^i\) with multiplicity \(1\)! Because \(U \subset S^3\) is contractible, no \(3\)-sphere cycle can hide inside \(U\): `prop:contractible-quotient` gives an integral isomorphism
  \[
  E_d(S^d) \xrightarrow{\ \sim\ } W_d\bigl(\mathcal{T}(S^d)/\mathcal{T}(U)\bigr),
  \]
  lifting each character piece over \(S^d \setminus U\) to its own integral class \(z_i \in E_d(S^d)\) *without* re-gluing equivariantly across \(b\)!
  For finite \(C_p\), \(\deg(f_a) = p\), so each of the \(p\) characters gets \(4 u_3 \in 4\mathbb{Z} u_3\) (sum \(4p u_3\)) — no contradiction.
  Even if \(C_p\) acts on \(S^3\) **with fixed points** (say rotating one complex plane around a fixed circle \(S^1 \subset S^3\)), the quotient \(S^3 \to S^3/C_p \cong S^3\) (`(z,w) \mapsto (z^p/|z|^{p-1}, w)`) *still* has degree \(p\), so every \(C_p\)-invariant map \(S^3 \to S^3\) has degree \(p m_0 \in p\mathbb{Z}\) and equal character pieces \(4 m_0\)!

Now look at what happens for \(G = \mathbb{Z}_p\) (`06-character-classes.tex`):

1. **Why we partition the character group \(\Lambda = \bigcup_{j \ge 0} \mu_{p^j}\):**
   Every locally constant function on any orbit \(Gx \cong \mathbb{Z}_p / p^\ell\mathbb{Z}_p\) (or \(\mathbb{Z}_p\)) factors through a finite quotient and decomposes into eigenfunctions of the shift \((Ts)(x) = s((-1)x)\) with eigenvalues in \(\Lambda \subset S^1\). Fixing \(m = p^k\) and \(\zeta = e^{2\pi i / m}\), choose coset representatives \(D_0\) for \(\Lambda / \mu_m\) and partition \(\Lambda = D_0 \sqcup \zeta D_0 \sqcup \cdots \sqcup \zeta^{m-1} D_0\) (for \(m=3\), three \(120^\circ\) wedges of \(p\)-power roots of unity on \(S^1\)).
2. **Why quadratic signature is the unique invariant that works:**
   - *Cardinality / Euler characteristic* of the \(D_i\)-fiber fails because deforming \(D_s a \simeq h\) creates folds (\(+1, -1, +1\) sheets has cardinality \(3 \neq 1\)).
   - *Ordinary Brouwer degree* fails because closing across \(b_a = a(y_\infty)\) glues all sheets together and kills \(\lambda \neq 1\); if you wait until after \(h \simeq D_s a\) concentrates into \(V\), ordinary degree just says \(s = p^k m_0\) (no contradiction).
   - *Quadratic signature* over \(S^d \setminus U\) both **cancels folds** (a \(+1\) and \(-1\) sheet pair has Lagrangian \(e_+ + e_-\) and signature \(0\)) AND splits **orthogonally** across \(D_0, \dots, D_{m-1}\) because \(G\) preserves orientation (\(T^\dagger = T^{-1}\)).
3. **Why OpenAI uses \(2e_i - \mathrm{id}\) (`def:character-classes`, `:226–290`):**
   To avoid splitting the projector \(e_i\) into a separate quotient object, OpenAI twists the pairing \(\alpha_t\) on the *same* object \(A_t\) by the self-adjoint involution \(2e_i - \mathrm{id}\) (\(+1\) on \(D_i\), \(-1\) on \(\Lambda \setminus D_i\)):
   \[
   \ell_U(z_i(t)) = [A_t, \alpha_t] + [A_t, \alpha_t \circ (2e_i - \mathrm{id})].
   \]
   The complementary sectors cancel (\(+1 - 1 = 0\)) and sector \(D_i\) doubles (\(+1 + 1 = 2\)). Together with \(\mathbb{C} \cong \mathbb{R}^2\) (another factor of \(2\)), \(\sum_{i=0}^{m-1} \overline{z}_i(a) = 4 \deg(aqc) \overline{u}_d = 4 \overline{u}_d\) (verified to \(1.49 \times 10^{-15}\) in Tick 6 of `GEOMETRIC_CRUX_LOOP2_LOG.md`).
4. **How \(D_s\) and the chamber phase \(\beta\) force \(z_0(a) = \cdots = z_{m-1}(a)\) rationally (`prop:equal-parts`, `:411–499`):**
   On the global map \(a\), fixed points sit in \(D_0\) — so locally at a fixed point, \(D_0\) looks larger than \(D_1\). Why must the global classes \(\overline{z}_i(a)\) nevertheless be equal?
   - Post-compose \(a : Y \to S^d\) with \(D_s : S^d \to S^d\) so \(D_s a \simeq h\) where \(h(Y \setminus V) = \{b\}\). Crucially, \(D_s\) acts on the **target** sphere \(S^d\), never touching \(G\), so \((D_s)_* \overline{z}_i(a) = s \overline{z}_i(a) = \overline{z}_i(h)\).
   - Over \(S^d \setminus \{b\}\), \(h\) only sees \(q^{-1}(V) = W_0 \sqcup \cdots \sqcup W_{m-1}\), where fixed points are gone and the chamber label \(\beta|_{W_r} = \zeta^r\) is well-defined!
   - Multiplying sections pointwise by \(\beta(x)\) is unitary (\(|\beta| = 1\)) and satisfies the **Fourier shift identity**
     \[
     (T(\beta s))(x) = \beta((-1)x)\,s((-1)x) = \zeta^{-1} \beta(x) (Ts)(x), \quad\text{i.e.,}\quad T M_\beta = \zeta^{-1} M_\beta T,
     \]
     which conjugates bucket projector \(e_i\) to \(e_{i+1}\) (verified to \(5.40 \times 10^{-16}\) in Tick 6)! Hence \(\overline{z}_0(h) = \cdots = \overline{z}_{m-1}(h)\). Dividing by \(s \neq 0\) in \(\mathbb{Q}\) gives \(\overline{z}_i(a) = \frac{4}{p^k}\overline{u}_d \notin L_d^{-1}\mathbb{Z}\overline{u}_d\) for \(p^k > 4 L_d\).
5. **Exact equivalence with Dabrowski's cyclotomic character lemma (`HSproof.tex:259–268`, `:367–380`):**
   In Dabrowski, over the free \(C_p\)-detector \(T = S^{2m-1}\), tensoring with the \(p\)-sheet permutation module \(\tau_i = \mathbb{Q}[C_p]\) is locally \(p \cdot \mathrm{id}\), so \((p - \tau_i)^s = 0\) in \(L_4\). Evaluating the equivariant signature character \(\operatorname{Sign}_{C_{p^a}}(V_i, b_i) = \sum_{j=0}^{p^a-1} m_j \chi_j\) at a generator \(g_i\) (where \(\chi_{\tau_i}(g_i) = 0\) since \(g_i\) fixes no sheet) gives \(p^s \sum_{j=0}^{p^a-1} m_j \zeta_{p^a}^j = 0\). Thus \(\Phi_{p^a}(t) = 1 + t^{p^{a-1}} + \cdots + t^{(p-1)p^{a-1}}\) divides \(F(t) = \sum m_j t^j\), which holds **if and only if** \(m_r = m_{r+p^{a-1}} = \cdots = m_{r+(p-1)p^{a-1}}\) — literally OpenAI's coset-bucket equality for \(m = p\), forcing \(\sigma = F(1) \in p\mathbb{Z}\)!

---

### 2. Why \(Z_k = W/(p^k G)\) and Pardon (2013) don't give Euclidean \(p^k\)-sheets

![Fig 6: Quotient-sheet geometry and orbit dimension dichotomy](figures/pardon_blend/fig6_orbit_tower_sheets_and_dim.png)

Consider the natural two-step quotient tower for a very deep open subgroup \(p^k G \cong \mathbb{Z}_p\) (moving points by \(< \eta_k \ll 1\)):
\[
W \xrightarrow{\ q_k\ } Z_k = W / (p^k G) \xrightarrow{\ r_k\ } Y = W / G.
\]
Why can't we treat \(Z_k\) as "essentially \(\mathbb{R}^n\)" and run an elementary finite-group \(C_{p^k} = G / p^k G\) degree/Smith argument on \(r_k : Z_k \to Y\)?

1. **Scale-\(1\) Euclidean vs. Scale-\(0\) anti-Euclidean:**
   At scale \(1\), the Haar coordinate average \(\overline{F}_k : Z_k \to \mathbb{R}^n\) has point preimages of diameter \(< 2\eta_k\), so \(Z_k\) looks Euclidean to the naked eye. **At scale \(0\), however, \(p^k G\) is still isomorphic to \(\mathbb{Z}_p\)!** By Yang's theorem applied to \((W, p^k G)\), \(\dim_{\mathbb{Z}}(Z_k) = n + 2\) with local Prüfer \(p\)-torsion \(\mathbb{Z}[1/p]/\mathbb{Z}\). Thus \(Z_k\) fails Poincaré duality, and **both** \(Z_k^+\) and \(Y = W^+/G\) admit degree-\(1\) Haar maps to \(S^n\) simultaneously — the \(p^k\)-fold map \(r_k : Z_k \to Y\) fails to multiply top degree by \(p^k\) because \(\check{H}^n(Z_k^+; \mathbb{Z})\) has \(p\)-divisible/Prüfer extensions!
2. **Global connectedness vs. local Euclidean sheets:**
   Upstairs in \(W \subset \mathbb{R}^d\) (which *does* have Poincaré duality!), \(W\) is **connected**, so \(W\) cannot split globally into \(p^k\) disjoint sheets. Disjoint Euclidean chambers \(q^{-1}(V) = W_0 \sqcup \cdots \sqcup W_{p^k-1} \subset W\) exist **only locally** over a tiny open patch \(V \subset Y\) (`lem:finite-sheets`). And for *any* map \(h : Y \to S^d\) supported inside \(V\), additivity of Brouwer degree across the \(p^k\) disjoint open Euclidean sets \(W_j = g_1^j W_0\) immediately forces
   \[
   \deg(h \circ q) = \sum_{j=0}^{p^k-1} \deg(h \circ q|_{W_j}) = p^k \cdot \deg(h \circ q|_{W_0}) \in p^k \mathbb{Z}!
   \]
   That \(3\)-line geometric calculation proves directly why the degree-\(1\) Haar map \(a : Y \to S^d\) **cannot** be homotoped on \(Y\) into \(V\) without first multiplying by \(D_s\) (\(p^k \mid s\))!
3. **Where Pardon (`arXiv:1112.2324`) actually got his \(p\)-sheeted manifold quotient — and why it dies for \(n \ge 4\):**
   Inspection of Pardon §§2, 4, 5 (`arXiv:1112.2324`) shows Pardon **never** used \(Z_k = W/(p^k G)\) or \(M/\mathbb{Z}_p\). His invariant hull \(Z = K \cup L \subset \mathbb{R}^3\) has a wild fractal boundary \(\partial Z\). To get a manifold where intersection forms work, Pardon formed the open shell \(U = (N^{\mathrm{inv}}_\epsilon(Z)^+)_0 \setminus Z\) and used **three 3D-only theorems**:
   - **Freedman–Hass–Scott least-area disjointness + Agol's Kakimizu lattice** (Lemma 2.19) to find an embedded incompressible surface \(F^2 \subset U\) fixed up to homotopy by \(\mathbb{Z}_p\);
   - **Waldhausen homotopy-implies-isotopy** (Lemma 2.3) to get \(\mathbb{Z}_p \twoheadrightarrow \mathbb{Z}/p \subset \operatorname{MCG}(F^2)\);
   - **2D Nielsen Realization** (Lemma 5.1, Kerckhoff/Nielsen) to realize \(\mathbb{Z}/p \subset \operatorname{MCG}(F^2)\) as an *actual* smooth \(\mathbb{Z}/p\)-action on \(F^2\), finally forming the \(p\)-sheeted branched surface cover \(F^2 \to F^2/(\mathbb{Z}/p)\) (where \(\operatorname{rk}_{\mathbb{F}_p}(H_1(F^2)^{\mathbb{Z}/p}) \le 2 < 4\)).
   For \(n \ge 4\) (\(\dim F = n-1 \ge 3\)), minimal hypersurface Kakimizu lattices fail, homotopy \(\neq\) isotopy, and **Nielsen realization is false** in dimension \(\ge 3\) (Raymond–Scott 1977; Weinberger). Notice how Dabrowski's detector \(\widetilde{\rho} : Z^+ \to T = S^{2m-1}\) (`HSproof.tex:823`) replaces Pardon's internal Nielsen surface by mapping the free \(C_p\)-cover \(Z^+/H'\) *outward* into an external smooth lens sphere \(T\)!

---

### 3. Orbit space dimension: is \(\dim(M/\mathbb{Z}_p)\) equal to \(n+2\) or \(\infty\)?

Separating **cohomological dimension** from **Lebesgue covering dimension** across **compacta vs. manifolds** resolves the ambiguity completely (`arXiv:1504.07277`, `arXiv:math/0212329`, `arXiv:1909.12660`):

| Quantity / Space | Exact Known Status | Primary Reference |
|------------------|--------------------|-------------------|
| \(\dim_{\mathbb{Q}}(M^n / \mathbb{Z}_p)\) | **Always \(= n\)** (rational transfer splits pullback) | Raymond 1961; Coppola 1980; OpenAI `lem:orbit-injectivity` |
| \(\dim_{\mathbb{Z}}(M^n / \mathbb{Z}_p)\) | **Always \(= n + 2\)** (**never \(\infty\)**; Prüfer top \(\mathbb{Z}[1/p]/\mathbb{Z}\)) | Yang 1960; Bredon–Raymond–Williams 1961 |
| Covering \(\dim(M^n / \mathbb{Z}_p)\) | **Strictly either \(n + 2\) or \(\infty\)** (no other value possible) | Alexandroff's Theorem (\(\dim < \infty \Rightarrow \dim = \dim_{\mathbb{Z}}\)) |
| \(n\)-dim compactum \(X\) with \(\dim(X/\mathbb{Z}_p) = n+2\) | **Exists** for all \(n \ge 2\) | Raymond–Williams 1963; Levin 2019 (`1909.12660`) |
| \(n\)-dim compactum \(X\) with \(\dim(X/\mathbb{Z}_p) = \infty\) | **OPEN / UNKNOWN for \(\mathbb{Z}_p\)!** (Known only for torsion Cantor group \(\prod_{i=1}^\infty C_p\), where \(\dim_{\mathbb{Z}} = \infty\)) | Dranishnikov 2016 (`1504.07277`, p. 3); Dranishnikov–West 2003 (`math/0212329`) |
| Manifold \(M^n\) with \(\dim(M^n/\mathbb{Z}_p) = n+2\) | **Weak Hilbert–Smith Conjecture** (conditional on Essential Lens Sequence + Injectivity/Hurewicz) | Dranishnikov 2016 (`1504.07277`, Thm 5.7) |
| Manifold \(M^n\) with \(\dim(M^n/\mathbb{Z}_p) = \infty\) | **The classical Edwards–Walsh trap:** breaks Borel \(K\)-theory shape equivalence and nerve-order bounds | Edwards–Walsh 1981; DFW `math/0611004` |

**How both 2026 preprints survive without knowing whether \(\dim(M/\mathbb{Z}_p)\) is \(n+2\) or \(\infty\):**
- **OpenAI (`05-local-tests.tex:287–376`):** Factors \(a|_F : F \to S^d\) up to homotopy through the nerve \(P = |N\mathcal{V}|\) of **one** finite open cover of \(F\). Even if \(\dim(Y) = \infty\) makes \(\dim(P) = 10^7\), stabilizing to an **odd** sphere \(S^d\) guarantees by Serre's theorem that \(\pi_j(S^d)\) is **finite torsion for every \(j > d\)** (unlike even spheres \(S^{2m}\), where \(\pi_{4m-1}(S^{2m}) = \mathbb{Z} \oplus \text{torsion}\)!). Thus the mapping telescope \(S^d \xrightarrow{D_2} S^d \xrightarrow{D_3} \cdots\) has type \(K(\mathbb{Q}, d)\) in *all* degrees, and some \(D_s\) kills the obstruction on \(P\) regardless of \(\dim(P)\).
- **Dabrowski (`HSproof.tex:818–835`):** Never touches \(M/\mathbb{Z}_p\) at all; \(C_p = H/H'\) acts freely on the compactum \(Z^+/H'\), and **any** \(p\)-sheeted covering of a compact space (even an infinite-dimensional one!) is trivialized by a **finite** open cover \(U_1, \dots, U_s\), giving an equivariant partition-of-unity map into a finite-dimensional lens sphere \(T = S^{2m-1}\).

---

### 4. Step 5: Three Concrete Research Ideas Toward a Cleaner Geometric Proof of the Crux

First, Tick 9 (`T9-haar-vs-spatial-mollification` in `GEOMETRIC_CRUX_LOOP2_LOG.md`) isolated the **exact \(C^0\) barrier** any geometric proof must respect:
- Group-Haar averaging \(F_0(x) = \int_H hx \, d\mu(h)\) smooths along the Cantor group \(H\) (giving exact \(H\)-invariance), whereas spatial convolution \((\rho_\delta * F_0)(x)\) smooths along \(\mathbb{R}^n\) (giving Sard's theorem). Because homeomorphisms are nonlinear (\(h(x+v) \neq hx + v\)), **spatial smoothing destroys \(H\)-invariance** (verified numerically: invariance error jumps from \(0\) to \(2.7 \times 10^{-3}\) under \(\delta = 0.04\) mollification).
- Likewise, **Route C (Sullivan Lipschitz structures + Repovš–Ščepin)** is a **TRAP**: stabilizing \(M \times \mathbb{R}^2\) makes the *manifold* smooth/Lipschitz, not the *action*, and Pardon's invariant metric \(d_{\mathrm{inv}}\) blows up Hausdorff dimension on wild \(C^0\) actions.

That leaves **two genuine, viable geometric simplification routes** uncovered by Loop 2:

#### Idea B (Sharpest Geometric Target) — Single-Stage \(\epsilon_0\)-Squeezed PL \(\mathbb{CP}^2\) Corner Over \(T = S^{2m-1}\)
Look at why Dabrowski (`HSproof.tex`) needed an *infinite sequence* category \(\mathcal{A}_{\mathbf{G}}(T)\), Bass polynomial extensions, and Weibel's vanishing of negative \(K\)-theory \(K_{-1}(\mathbb{Q}[G_i]) = 0\): **solely** so that the approximate homotopy idempotent
\[
E_i = \frac{1}{|G_i|} \sum_{g \in G_i} A_{g,i} \otimes R_{g^{-1}} \qquad (G_i = H / K_i \cong C_{p^{a_i}})
\]
with propagation \(O(\epsilon_i) \to 0\) becomes a *strict* idempotent in the asymptotic sequence quotient!
- **Observation:** In Dabrowski §8 & §11 (`HSproof.tex:830–845, 1112–1125`), the external free \(C_p\)-sphere \(T = S^{2m-1}\), its trivializing cover \(U_1, \dots, U_s\) of \(T/C_p\), and the \(n\) PL equatorial cuts on \(S^n \times \mathbb{CP}^2\) are **all fixed before \(i\) (and \(|G_i| = p^a\)) is chosen**, and the propagation of \(E_i^2 - E_i\) is \(\le L \epsilon_i\) **independently of \(|G_i|\)**!
- **Research question / program:** Can we apply classical **controlled \(L\)-theory \(\epsilon_0\)-squeezing** (Chapman–Ferry–Quinn–Pedersen–Weinberger–Ranicki–Yamasaki: on a fixed compact polyhedron \(T = S^{2m-1}\), there exists \(\epsilon_0(n, T) > 0\) below which \(\epsilon\)-controlled Poincaré data squeeze to honest \(L_4\) over \(T\)) at **one single sufficiently fine triangulation \(Y_i\)** (\(\epsilon_i < \epsilon_0(n, T)\))?
- **Payoff if uniform in \(|G_i|\):** Completely eliminates infinite sequence categories \(\mathcal{V}_{\mathbf{G}}\), quotients modulo finitely supported sequences, and negative \(K\)-theory \(K_{-1}(\mathbb{Q}[G_i]) = 0\), leaving a **single finite-mesh PL manifold \(S^n \times \mathbb{CP}^2\) sliced along \(n\) equators over a smooth lens sphere \(T/C_p\)**!
- **Exact bottleneck to check:** Verify whether the idempotent-splitting / squeezing constant \(\epsilon_0(n, T)\) in \(K^b(\operatorname{Kar} \mathcal{B})\) stays strictly positive independently of the finite cyclic group order \(|G_i| = p^a\) (since rational group-ring norms of characters divide by \(|G_i|\)).

#### Idea A (De-categorified OpenAI) — Ranicki–Weiss Local Simplex Chains + Elementary \((2e_i - \mathrm{id})\) Reflection
OpenAI (`01-introduction.tex:148–152`) notes Ranicki–Weiss's (2010) topological invariance proof of rational Pontryagin classes as its chain-level antecedent, while `03-localization.tex:30–60` (`lem:cutoff`) is literally **PL level-set subdivision on source simplices** inside \(f_a^{-1}(\text{collar})\).
- **Observation:** Replacing \(D^b(\operatorname{Sh}_{\mathbb{R}}(S^d))\) + Verdier duality + Balmer–Walter by finite-dimensional **Ranicki–Weiss simplex-carried chain complexes** on \(S^d \setminus U\) paired with OpenAI's concrete \(2m \times 2m\) matrix reflection \([A,\alpha] + [A, \alpha(2e_i - \mathrm{id})]\) removes all derived sheaf categories while avoiding idempotent splitting altogether.
- **Exact bottleneck retained:** Cutting a direct-summand projector \(e_i\) across an equatorial collar of \(S^d\) still requires the \(2\)-power doubling trick \(q \perp q \perp H(x[1])\) (`thm:dense-doubling`), so the \(L_d = 2^{e_d}\) factor remains part of the arithmetic.
