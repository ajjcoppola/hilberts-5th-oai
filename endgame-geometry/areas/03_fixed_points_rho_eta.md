# Area 03. Fixed-point formulas, ρ and η invariants

Script: `checks/area03_fixed_points_rho_eta.py`. Figure: `figures/fig_area03_fixed_points_rho_eta.png`.
Run from the repo root: `python3 -B endgame-geometry/checks/area03_fixed_points_rho_eta.py`.

## The one picture

![bars on the circle of characters](../figures/fig_area03_fixed_points_rho_eta.png)

Put the m characters of the cyclic group C_m on a circle, with the trivial character at the top. Over each character, draw a bar for how much of the signature sits in that character. A rotation of CP² gives one spike, because Sign(g) = 1 for every g and all weight lies on the trivial character. A free action gives an even spread: Sign(g) = 0 for g ≠ 1, so every character carries the same weight. An isolated fixed point gives a product of cotangents, −cot(a/2)cot(b/2). Its Fourier transform is uneven, and for the disc that transform is exactly the APS ρ-invariant ρ_χ of the lens space on its boundary. The third panel shows these ρ_χ, which are not signature multiplicities. The figure is an exact drawing of the computed numbers for m = 7. Bar length is proportional to the value, and the right panel is drawn 1.4 times longer. [COMPUTED]

## Worked examples

Notation. Let ζ = e^{2πi/m}. The weight of a character χ_j(ζ^k) = ζ^{jk} is m(χ_j) = (1/m) Σ_k Sign(ζ^k) ζ^{−jk}. This is the multiplicity of χ_j in H⁺ minus its multiplicity in H⁻.

### (a) C_m rotating CP²: three fixed points, sum 1

Picture first: the moment triangle of Area 02, with the three vertices as the fixed points.

- The action. g = ζ acts by [z0 : ζ z1 : ζ² z2], with weights (0,1,2). For odd m ≥ 3 the fixed points are exactly the three coordinate points.
- Tangent angles, with θ = 2π/m: (θ, 2θ) at [1:0:0], (−θ, θ) at [0:1:0], (−2θ, −θ) at [0:0:1].
- Local term. An isolated fixed point with angles a, b contributes −cot(a/2)cot(b/2). This is (−i cot(a/2))(−i cot(b/2)) [CLASSICAL, see the theorem section].

Hand case m = 3, θ = 2π/3. Use cot(π/3) = 1/√3 and cot(2π/3) = −1/√3.

| fixed point | angles | term |
|---|---|---|
| [1:0:0] | (2π/3, 4π/3) | −(1/√3)(−1/√3) = 1/3 |
| [0:1:0] | (−2π/3, 2π/3) | −(−1/√3)(1/√3) = 1/3 |
| [0:0:1] | (−4π/3, −2π/3) | −(1/√3)(−1/√3) = 1/3 |
| sum | | 1 = Sign(g, CP²) |

For m = 5 and 7 the three terms are unequal, but they still sum to 1 for every g ≠ 1 [COMPUTED]. The same holds in `checks/circle_lens_gsig.py`, where for θ = 6π/7 the terms are 0.474 + 0.052 + 0.474. Since Sign(g) = 1 for all g, the weights are m(χ) = (1, 0, …, 0): one spike [COMPUTED].

### (b) The disc D⁴ with weights (1,q): the defect and ρ of L(p,q)

Picture first: one fixed point at the centre of a ball, with the lens space L(p,q) = S³/C_p as the boundary sphere modulo the group.

- The action. g = ζ^k acts on D⁴ ⊂ C² by (ζ^k, ζ^{kq}). Since H²(D⁴) = 0, Sign(g, D⁴) = 0. The only fixed point is 0.
- The defect. The defect σ_g = L(g, D⁴) − Sign(g, D⁴) is the fixed-point term alone:
  σ_g(L(p,q)) = −cot(πk/p) cot(πkq/p) for k = 1, …, p−1.
- Filling in g = 1. Set σ_1 = −Σ_{g≠1} σ_g. Then ρ_χ = (1/p) Σ_g σ_g χ̄(g). This is a discrete Fourier transform, and it gives ρ of the trivial character = 0.
- What these numbers are. APS II (2-4), (2-7)–(2-8), pp.408–410 give ρ_χ(Y)=η_χ(Y)−η(Y)=p⁻¹Σ_{g≠1}σ_g(Ỹ)(χ(g)−1) for a unitary line. These are APS ρ-invariants, not signature multiplicities; replacing χ by χ̄ gives the same numbers for these three-dimensional lenses. [CLASSICAL]

Hand case L(3,1). Here σ_ζ = σ_{ζ²} = −1/3 and σ_1 = 2/3. For j = 1, 2 we have ζ^{−j} + ζ^{−2j} = −1, so ρ_j = (1/3)(2/3 + 1/3) = 1/3. That gives ρ = (0, 1/3, 1/3).

Hand case L(5,2). Using cot(π/5)cot(2π/5) = 1/√5, the four defects are −1/√5, +1/√5, +1/√5, −1/√5. They sum to 0, so σ_1 = 0 and η = 0. That gives ρ = (0, −1/5, 1/5, 1/5, −1/5).

Full table, ρ_{χ_j} for j = 0, …, p−1 [COMPUTED]:

| L(p,q) | ρ_{χ_0}, …, ρ_{χ_{p−1}} | s(q,p) | η = −4 s(q,p) |
|---|---|---|---|
| L(3,1) | 0, 1/3, 1/3 | 1/18 | −2/9 |
| L(3,2) | 0, −1/3, −1/3 | −1/18 | 2/9 |
| L(5,1) | 0, 3/5, 7/5, 7/5, 3/5 | 1/5 | −4/5 |
| L(5,2) | 0, −1/5, 1/5, 1/5, −1/5 | 0 | 0 |
| L(5,3) | 0, 1/5, −1/5, −1/5, 1/5 | 0 | 0 |
| L(5,4) | 0, −3/5, −7/5, −7/5, −3/5 | −1/5 | 4/5 |
| L(7,1) | 0, 5/7, 13/7, 17/7, 17/7, 13/7, 5/7 | 5/14 | −10/7 |
| L(7,2) | 0, −1/7, 3/7, 5/7, 5/7, 3/7, −1/7 | 1/14 | −2/7 |
| L(7,3) | 0, −3/7, −5/7, 1/7, 1/7, −5/7, −3/7 | −1/14 | 2/7 |
| L(7,4) | 0, 3/7, 5/7, −1/7, −1/7, 5/7, 3/7 | 1/14 | −2/7 |
| L(7,5) | 0, 1/7, −3/7, −5/7, −5/7, −3/7, 1/7 | −1/14 | 2/7 |
| L(7,6) | 0, −5/7, −13/7, −17/7, −17/7, −13/7, −5/7 | −5/14 | 10/7 |

Here s(q,p) = Σ_k ((k/p))((kq/p)) is the Dedekind sum, with ((x)) = x − ⌊x⌋ − 1/2 off the integers [RECALLED definition]. The script checks four things:
- Σ_k cot(πk/p)cot(πkq/p) = 4p·s(q,p) [COMPUTED];
- ρ is real and symmetric, ρ_χ = ρ_χ̄ [COMPUTED];
- Σ_χ ρ_χ = σ_1 = −p·η [COMPUTED];
- the patterns L(p,−q) = −L(p,q) and L(7,4) = −L(7,3), which come from 4 ≡ 2⁻¹ ≡ −3 mod 7 [COMPUTED, reading of the table].

### (c) A free action: no fixed points, an even spread

Picture first: a circle of m spheres, each carrying a CP², rotated one step.

- The space. X = (S¹×S³) # m CP². C_m rotates the S¹ factor and permutes the m summands. This is the example in `checks/circle_lens_spectrum.py` part (ii).
- The action is free. H²(X) = Z[C_m] is positive definite, and g acts by a permutation matrix.
- The signatures. Sign(1) = m and Sign(g) = trace = 0 for g ≠ 1.

| m | Sign(ζ^k), k = 0..m−1 | m(χ) |
|---|---|---|
| 3 | 3, 0, 0 | 1, 1, 1 |
| 5 | 5, 0, 0, 0, 0 | 1, 1, 1, 1, 1 |
| 7 | 7, 0, …, 0 | 1, …, 1 |

[COMPUTED] Compare this with (a). There, every g ≠ 1 has fixed points, and their terms add up to a constant 1. Here no g ≠ 1 has fixed points, so there are no terms at all. In (a) the weights are maximally uneven despite the constant trace; only (c) is uniform.

### (d) η of the circle and of L(p,1), by hand

Circle. On S¹ = R/Z impose f(x+1) = e^{2πia} f(x), 0 < a < 1; the operator −i/(2π) d/dx has eigenvalues n + a for n ∈ Z.
- The formula. η(0) = ζ_H(0,a) − ζ_H(0,1−a) = (1/2 − a) − (a − 1/2) = 1 − 2a, where ζ_H(0,a) = 1/2 − a [RECALLED].
- A regularised check. A second check needs no zeta functions: Σ sign(λ)e^{−t|λ|} = (e^{−ta} − e^{−t(1−a)})/(1 − e^{−t}). This tends to 1 − 2a as t → 0.

| a | 1/3 | 1/4 | 2/5 |
|---|---|---|---|
| η | 1/3 | 1/2 | 1/5 |

The Fourier transform gives Σ_{k=1}^{m−1} (1 − 2k/m) u^k = −(u+1)/(u−1) = i cot(πl/m) for u = e^{2πil/m} [COMPUTED]. On R/Z use −i/(2π) d/dx and f(x+1)=e^{2πia}f(x). The positive-exponent sum equals +i cot(πl/m), exactly as printed in (2-11) p.411. The negative-exponent sum immediately above (2-11) gives −i cot, agreeing with the disk formula on pp.411–412. The print itself changes conventions between these two lines. [CLASSICAL]

L(p,1). With q = 1 the sum becomes Σ_{k=1}^{p−1} cot²(πk/p) = (p−1)(p−2)/3 [RECALLED identity, checked for p = 3, 5, 7, 11]. With the sphere boundary orientation, APS (2-12), p.412 gives i^(−2)=−1, hence η=−p⁻¹Σ cot(πk/p)cot(πkq/p)=−p⁻¹Σχρ_χ. For q=1 this is −(p−1)(p−2)/(3p). For p = 3 this is 2·(1/3) = 2/3, so η = −2/9, matching (b).

| p | 3 | 5 | 7 | 11 |
|---|---|---|---|---|
| η(L(p,1)) | −2/9 | −4/5 | −10/7 | −30/11 |

### (e) The bars

The figure draws the signature multiplicities m(χ) for (a) and (c), and the APS ρ-invariants ρ_χ(L(7,2)) for (b), at m = 7. The bars are (1,0,0,0,0,0,0), (1,1,1,1,1,1,1) and (0, −1/7, 3/7, 5/7, 5/7, 3/7, −1/7). The last row sums to σ_1 = 2 = −7·η(L(7,2)) [COMPUTED].

## The theorem behind the picture

1. G-signature theorem, isolated fixed points [CLASSICAL, AS III OPENED in Round 1].
   - For an orientation-preserving isometry g of a closed oriented 4-manifold with isolated fixed points, Sign(g, X) = Σ_P −cot(a_P/2)cot(b_P/2).
   - For a connected group, Sign(g) = Sign(X) for all g (p. 578). The general formula is (6.12) on p. 582. AS III Prop. 6.18 p.585 states the point AND fixed-surface terms for odd order. Formula (7.9) p.594 concerns the associated disc bundle of a free circle action. Theorem 8.11 is on p. 597.
   - Source: [Atiyah–Singer III](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/as3.pdf).
   - I opened this source in earlier rounds, not this one. The page numbers come from my Round 1 digest `sources/circle_lens_digest.md`.
2. ρ-invariant of a free quotient [CLASSICAL, APS II OPENED this session].
   - Thm (2-4), p. 408: for a free G-covering Ỹ → Y bounding a free covering X̃ → X, ρ_α(Y) = n·sign(X) − sign_α(X).
   - Lemma (2-5), p. 409: sign(g, X̃) = Σ_α sign_α(X) χ̄_α(g). APS Lemma (2-5) prints χ̄_α(g), not χ_α(g).
   - (2-7)/(2-8), pp. 409–410: σ_g(Y) is defined, and ρ_α is its Fourier transform.
   - pp. 411–412: the disc gives the defect L(g,X) − sign(g,X), with the circle factor −i cot(θ/2). (2-10)–(2-11) give the circle.
   - Prop. (2-12), p. 412: with the sphere boundary orientation, APS (2-12), p.412 gives i^(−2)=−1, hence η=−p⁻¹Σ cot(πk/p)cot(πkq/p)=−p⁻¹Σχρ_χ. This fixes the sign of η in (b).
   - Source: [Atiyah–Patodi–Singer II](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/aps002.pdf).
   - Read together: thus for a free cyclic action on X̃ with smooth quotient X and boundary Y=∂X, m(χ)=sign_{χ̄}(X)=sign(X)−ρ_{χ̄}(Y); in dimension four conjugation preserves the signature, so one may write ρ_χ. [DERIVED from (2-4) and (2-5)]

## Where it touches the endgame

- Uniform weights. In a closed free C_m-manifold the weights are uniform, as in (c) [DERIVED from (2-4) with empty boundary]. This is the one-sector picture: one number per character, all equal.
- Where unevenness comes from. In (a) the weights are maximally uneven despite the constant trace; only (c) is uniform. For a free action on a compact manifold with smooth boundary the departure from the quotient signature is −ρ; this does not describe general corner corrections. This is an illustration only (LOOP_LEDGER.md, Loop 13 #4). Neither D nor O mentions ρ or η, and nothing here is a step of either manuscript [HEURISTIC].
- What this area does not give.
  - It gives no bound on ρ in a tower. The ρ values above grow with p; for example, the largest ρ of L(p,1) is 7/5, 17/7, 49/11 at p = 5, 7, 11, roughly 0.45p [COMPUTED].
  - It gives no persistence statement.
  - It gives no control from small mesh [OPEN].
- Statements about D. Any statement about D depends on its Interface 7.1 and is not certified here.
- Multiplicativity. Signature multiplicativity is used only for unbranched finite covers of closed manifolds. The disc in (b) is branched at 0, which is why it has a defect.

## Three things to try next

1. Compute ρ(L(5,1)) by hand from σ_g = −cot²(πk/5). Answer: (0, 3/5, 7/5, 7/5, 3/5), summing to 4 = −5η.
2. Cut CP² in (a), with m = 7, into a ball B around [0:0:1] and its complement X. Identify the boundary and check that Sign(g, X) = 1 is recovered. Answer: ∂B=S³, not a lens space. At [0:0:1] the tangent weights are (−2,−1); after swapping coordinates and inverting the generator, ∂B/C₇=L(7,2). The complement has the opposite boundary defect, so the other two terms plus the defect of ∂B, which is the third term, sum to 1.
3. Show that ρ(L(p,p−1)) = −ρ(L(p,1)). Answer: replacing q by −q flips the sign of each cot(πkq/p). Compare rows L(7,6) and L(7,1).

## What is still open here

Whether ρ terms of this kind can be kept small along a tower of covers is [OPEN], and neither manuscript addresses it. General corner corrections, as opposed to smooth free boundaries, are not described by ρ at all.
