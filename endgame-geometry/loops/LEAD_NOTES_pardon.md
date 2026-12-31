# Lead notes on Pardon (verified line by line against the TeX source of arXiv:1112.2324v3)

Source: J. Pardon, "The Hilbert–Smith conjecture for three-manifolds", J. Amer. Math. Soc. 26 (2013) 879–899.
https://arxiv.org/abs/1112.2324

## What the paper actually does at the end  [CLASSICAL, read from source]

1. Step 1 (valid in any dimension, Pardon says so explicitly): reduce to Z_p acting on an open set M with
   B(1) ⊂ M ⊂ B(1+η), every element within η = 2^{-10} of the identity, and no p^k Z_p fixing a neighbourhood of 0.
   Tool: Newman's theorem (locally finite order ⇒ globally finite order).
2. Coarse object: K_0 = genus-two handlebody, K = (Z_p K_0)^+ = "K_0 plus wild fuzz of width η".
3. Fine object: an arc L_0 from x_1 to x_2 (x_1 not fixed, orbits disjoint), L = (Z_p L_0)^+, diameter ≤ 4η, Z = K ∪ L.
4. Fine class: K ∩ L = Z_p x_1 ∪ Z_p x_2 is a Cantor-type set. The function
   q = indicator of the clopen piece p Z_p · x_1 of the orbit (ONE COLOUR of the p-colouring of an orbit)
   lives in Ȟ^0(K ∩ L); the Mayer–Vietoris connecting map sends it to Ȟ^1(Z); α q − q ≠ 0 there for α ≡ 1 mod p.
   So the action on Ȟ^1(Z) is nontrivial, and the class that detects it is literally a colour indicator turned
   into a loop class by the 1-handle L.
5. Approximate boundary: U = (N_ε(Z)^+)_0 ∖ Z is a "quasicylinder" (irreducible, two ends, H_2(U) = Z).
   S(U) = isotopy classes of incompressible surfaces generating H_2(U), ordered by "lies on the minus side".
   It is a lattice (least-area surfaces: Schoen–Yau, Sacks–Uhlenbeck, Freedman–Hass–Scott).
   Z_p acts on S(U) with finite orbits, so the join of an orbit is a FIXED element [F].
6. Z_p → MCG(F) is a homomorphism that kills an open subgroup and has nontrivial image (because H^1(int F) → H^1(F)
   is injective and the fine class moves). Image = nontrivial cyclic p-group ⊃ Z/p.
7. Coarse side (Lemma "fixedhaslargeform"): the two core loops α_1, α_2 of K_0 and the two dual loops β_1, β_2
   outside are fixed in homology (action within η of the identity), lk(α_i, β_j) = δ_ij, and the intersection form
   of F IS the linking pairing H_1(int F) × H_1(ext F) → Z. So H_1(F)^{Z_p} ⊇ rank-4 lattice with form H ⊕ H.
8. Fine side (Lemma "homologyaction", via Nielsen realisation + classification): for any Z/p ⊂ MCG(F) with quotient
   orbifold of genus g and n cone points,
       form on H_1(F)^{Z/p}  ≅  (0 p; −p 0)^{g−1} ⊕ (0 1; −1 0)   if n = 0 (free),
                              ≅  (0 p; −p 0)^{g}                    if n > 0.
   Proof in the free case: cut the quotient along a curve ℓ, glue p copies in a circle;
   H_1(cover) = H_1(Σ_1) ⊕ H_1(Σ_{g−1})^{⊕p} with the p summands rotated; the invariants are H_1(Σ_1) plus the
   DIAGONAL copy of H_1(Σ_{g−1}) "with its intersection form multiplied by p".
9. Contradiction: rank 4 unimodular inside something of rank ≤ 2 mod p.

## Reading  [DERIVED by lead; to be attacked by peers]

R1. The endgame is "unimodular on coarse invariants" versus "p × (form of the quotient) on invariants of a cyclic
    cover". This is the same sentence as the high-dimensional "σ = 1 (or 2)" versus "p^k | σ".
R2. The one surviving hyperbolic plane (n = 0) is spanned by a lift ℓ~ of the cutting curve (invariant, but NOT a
    transfer: the transfer of ℓ is p·ℓ~) and the full preimage m~ of the dual curve. It is a Tate-cohomology
    class Ĥ^0(Z/p; H_1). This is why Pardon needs genus TWO. Compare: Dabrowski needs k = 2 when p = 2 because
    his σ is 2. Both proofs carry exactly one unit of slack and beat it by doubling.
R3. Pardon's fine class is a colour indicator on an orbit, made 1-dimensional by a 1-handle whose attaching
    sphere S^0 trivially has pairwise disjoint translates. In higher degree the attaching sphere S^{j−1}, j ≥ 2,
    meets its own translates wildly. That is the "cut-first transversality" gate of the earlier free-hs paper.
R4. Pardon's F is canonical (lattice fixed point). In high dimensions there is no lattice of incompressible
    hypersurfaces, homotopic does not imply isotopic, and there is no Nielsen realisation. The natural
    substitute is F up to (controlled) bordism = a symmetric Poincaré complex, with only bordism invariants
    (signature, G-signature, Witt class) available. This is exactly the step from Pardon to the chain engine.
R5. The surface lemma is false in higher dimensions without freeness: C_p rotating the S^{n−2} factor of
    S^1 × S^{n−2} (n − 2 ≥ 2) acts trivially on homology and fixes the unimodular pairing H_1 × H_{n−2}.
    Pardon remarks that freeness gives no simplification in dimension 3; in high dimensions freeness
    (the colouring) is the whole content of the divisibility side.
R6. Honest 4k-dimensional mirror of Lemma "homologyaction" [CLASSICAL ingredients]: if C_n acts freely on a
    closed oriented 4k-manifold X, then (a) Sign(g, X) = 0 for g ≠ 1 (Atiyah–Singer), so the signature is the
    same on every character and Sign(X) = n · Sign(H^{2k}(X;Q)^{C_n}); (b) for pulled-back classes
    ⟨π^*a ∪ π^*b, [X]⟩ = n ⟨a ∪ b, [X/C_n]⟩; (c) if H^j(X;Z) = 0 for odd j < 2k and the relevant
    Cartan–Leray differentials vanish, every invariant integral class is a pullback, so the invariant lattice
    has form divisible by n. Rationally scaling a symmetric form by n does not change its signature, which
    is why the 4k-dimensional statement is cleaner than Pardon's (skew forms have no signature, so he must
    work mod p).
