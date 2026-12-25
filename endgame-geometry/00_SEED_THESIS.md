# Endgame Geometry — Seed Thesis and Loop Plan (2026-12-25)

Working brief for the peer group. Written by the lead agent before any source was re-read.
Everything here is a hypothesis to be confirmed, sharpened, or killed. Nothing here is a claim
of a proof of the Hilbert–Smith conjecture.

## 0. What Alan asked for

1. Restart the free-action project with a slightly different angle.
2. Keep the goal: a geometric reading of the contradiction at the END of the argument
   (the "last third": the signature that equals 1 or 2 at every scale, yet must be divisible by p^k).
3. Read John Pardon, "The Hilbert–Smith conjecture for three-manifolds" (arXiv:1112.2324, JAMS 2013)
   and extract anything that yields an infinite family of classes carrying geometric information.
4. Explain what is scale-invariant: Euclidean n-space looks the same at every scale, so there should be
   a persistent geometric class that survives "down, down, down" through the scales.
5. Milnor–Stasheff, Characteristic Classes: use its geometric signature arguments (Hirzebruch signature
   theorem, Thom cobordism, combinatorial Pontrjagin classes) to realise the signatures geometrically.
6. Lens spaces with circle actions, manifolds with circle actions: use them to generate classes that
   produce "p^k does not divide 1 (or 2)".
7. Cobordism is welcome if it gets things bounded by manifolds in high dimensions.
8. Keep the algebra where needed, but find the core picture: complexes or manifolds in Euclidean n-space,
   classes that are MAPPED somewhere so they can be seen.
9. Sherlock Mode, at least ten refinement loops, each refining the previous.

## 1. Notation (matches free-hs/paper/main.tex)

- H ≅ Z_p acts freely on M^N (N ≥ 6) by homeomorphisms. K_i = p^i H, G_i = H/K_i ≅ C_{p^i}.
- X_i = M/K_i (wild). X_{i+1} → X_i is a p-fold cover. M = lim X_i. Y = M/H.
- Fix k (k=1 for odd p, k=2 for p=2). Q_i = K_k/K_i = p^k G_i ⊂ G_i, index p^k.
- Three scales on a fixed compact chart:
  - ε_i = max diameter of a K_i-orbit (→ 0 as i → ∞);
  - η_i = mesh of the chain model at stage i;
  - δ_k = min displacement of any h ∈ H \ K_k (FIXED, positive, by freeness + compactness).
  - The whole endgame lives in the window ε_i ≪ η_i ≪ δ_k.
- F = Haar-averaged chart map, F: (B, ∂B) → (D^N, S^{N-1}), degree 1, H-invariant. Z = F^{-1}(0).
- W = chart × CP^2. The "slice" is F^{-1}(pt) × CP^2, formal dimension 4.
- The existing endgame (main.tex §4–§6): Sign_{G_i}(g) = 0 for g ∉ Q_i (sheet-peeling, ν_k^s = 0),
  hence p^k | σ_i (3-line Fourier), while σ_i = +1 (or +2 with the reflection trick). Contradiction.

## 2. Seed claims (each needs a verdict: CONFIRMED / REFINED / KILLED, with a source)

S1. (Why a sequence at all.) The index i is a zoom level. Each stage alone gives the contradiction;
    the infinite tail (∏/⊕) is only "for all sufficiently fine scales". One fine-enough scale suffices.

S2. (What is scale-invariant, degree-one side.) The Thom–Milnor slice signature: for a map f from a
    (rational homology) manifold W^{N+4} to S^N, σ(f^{-1}(regular value)) = <L_1(W) ∪ f^*u, [W]> depends
    only on the homotopy class of f (Milnor–Stasheff §20; Thom; Rohlin–Schwarz). For W = chart × CP^2 and
    f = F it equals σ(CP^2) = 1 at every scale. Novikov's topological invariance of rational Pontrjagin
    classes is what lets homeomorphisms preserve it. The compatible system of localised Thom classes
    τ_i = F̄_i^*(u) ∈ H^N_c(U/K_i) with π^* τ_i = τ_{i+1} is the "persistent class".

S3. (The paradox in one line.) X_{i+1} → X_i is a p-fold covering (signature should multiply by p, as an
    integral of a local density, Hirzebruch) and simultaneously an ε_i-equivalence to M (signature should
    not change). "1 = p·1". Equivalently: the persistent class would be infinitely p-divisible,
    1 ∈ ∩ p^k Z = 0. Compare Yang's H^{N+2}_c(Y;Z) ≅ Z[1/p]/Z, which IS infinitely p-divisible.

S4. (Circle-action model.) A fixed-point-free S^1-action on a closed oriented manifold forces σ = 0:
    each g is isotopic to the identity, so Sign(g) = σ; each generic g has no fixed points, so Sign(g) = 0
    (Atiyah–Singer), or directly X = ∂(disk bundle over X/S^1) (cobordism, Milnor–Stasheff §17–19).
    Z_p behaves like both at once: small subgroups act homotopically trivially at coarse scale (like a
    connected group; Edwards–Kirby), yet every nontrivial element acts freely (like a finite free action).
    Lens space model: L^3(p^k,1) = ∂ D(O(p^k) → S^2), intersection form <p^k>, signature 1, and
    CP^2 with the linear circle action has Sign(g) = csc^2 − cot^2 = 1 from fixed set CP^1 ⊔ pt.

S5. (Euclidean core, s = 1.) The localised degree is an H-invariant finitely additive integer measure μ
    on clopen subsets of Z ⊂ R^N (Alexander duality: H^N(B, B\Z) ⊇ Hom(Ȟ^0(Z), Z)), total mass 1.
    If Z admits an H-equivariant map to C_{p^k} (the cover Z/K_k → Z/H is trivial), then
    1 = p^k · μ(one colour class): contradiction by Brouwer degree alone, no signatures.

S6. (Why degree is not enough when s > 1.) If Z is connected the colour classes are only locally defined.
    In ordinary homology π_! π^* = p^k, so ν_k = 0 identically and carries no information (Menger gate).
    Smith/Tate theory only forces the dimension raise N → N+2 (Yang). What bites is LOCAL Poincaré
    duality: multiplicativity of the signature under finite covers holds for manifolds and FAILS for
    general Poincaré complexes (Wall 1967). Euler characteristic fails because controlled K-theory over
    R^N lands in K_{-N}(Q[G]) = 0, while L-theory is 4-periodic (this is why × CP^2).

S7. (Divisibility side as a colouring.) The detector can be taken as the Milnor join C_{p^k}^{*s}:
    an H-invariant partition of unity t_1..t_s on the chart, and on each support {t_α > 0} an equivariant
    colouring c_α with c_α(hx) = c_α(x) + h. Sheets of one patch are δ_k apart. "Signature is
    equidistributed among the p^k colours" = Sign_{G_i} is induced from Q_i = Novikov–Wall additivity
    with sheeted pieces = the G-signature theorem for elements that move every point far.

S8. (Fourier dual picture.) Sign_{G_i} = Σ m(χ) χ. Put the integer m(χ) on the p-power root of unity χ
    on the unit circle (Pontryagin dual of Z_p = Prüfer group = H^2(BZ_p; Z), the Chern classes
    c_1(L_χ) of flat line bundles over Y; these are Yang's dimension-raising classes).
    Constraints: total mass over p^i-th roots = 1; invariance under rotation by 2π/p^k. Contradiction.
    m(χ) = twisted signature σ(·; L_χ); "flat twisting does not change the signature" is the manifold
    fact; (1 − L_χ)^s = 0 in K(L^{2M-1}(p^k)) is the cup-length/LS-category nilpotence.

S9. (Pardon parallel — UNVERIFIED, from memory.) Pardon: invariant open set U with a distinguished class
    in H_2(U); the set of incompressible surfaces in that class is a lattice; sup/inf over a Z_p-orbit
    gives an invariant surface F; Z_p → MCG(F); contradiction from a finite-order mapping class versus
    trivial action on homology. Proposed dictionary: lattice sup = "max-plus averaging", versus Haar
    averaging in high dimensions; invariant surface F (χ = −2) versus invariant slice (σ = 1 or 2);
    Lefschetz number versus G-signature; "p must divide χ(F)" versus "p^k must divide σ".
    The reader must check what Pardon actually proves at each step and correct this.

S10. (Honest core.) The whole endgame is "the G-signature theorem for approximate manifolds":
     an η-Poincaré complex with a finite group element that moves every point by ≥ δ ≫ η has Sign(g) = 0.
     Heat-kernel heuristic: Sign(g) = Str(g e^{-tΔ}), local as t → 0. The rigorous replacement is the
     controlled Witt Mayer–Vietoris (ν^s = 0). State this as a clean standalone theorem/conjecture.

## 3. Status labels (mandatory on every statement you write)

- [CLASSICAL: citation + URL] proved in the literature, you checked the statement in the source.
- [COMPUTED: script path] verified by a script in endgame-geometry/checks/.
- [DERIVED] short proof written out in full in your file.
- [HEURISTIC] plausible picture, not proved.
- [OPEN] genuinely unknown.
- [KILLED: reason] seed claim found false.
Do not write "proved" for anything depending on Interface 7.1 / controlled chain models without saying so.

## 4. Sherlock loop format (every peer, every loop)

```
## Loop n — <question>
Step 1 Reflect: 5–7 candidate answers/sources
Step 2 Distill: top 2–3
Step 3 Investigate: what you read / computed (with page, section, theorem numbers, URLs)
Step 4 Analysis: findings, table if comparing; status label on each
Step 5 Suggestions: the sharper question the next loop must answer
```
Each loop must start from the previous loop's Step 5. Minimum 3 loops per peer.

## 5. Files

- Lead: endgame-geometry/LOOP_LEDGER.md, endgame-geometry/ENDGAME_GEOMETRY.md
- Each peer: only the file(s) named in its assignment. Do not edit other peers' files, do not touch
  anything outside endgame-geometry/, do not commit, do not push.
