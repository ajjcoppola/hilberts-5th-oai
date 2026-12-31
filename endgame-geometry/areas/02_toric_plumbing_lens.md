# Area 02. Toric four-manifolds, plumbing, lens spaces

Script: `endgame-geometry/checks/area02_toric_plumbing_lens.py`. It prints PASS lines, exits 0, and draws
the figure. Run it as `python3 -B endgame-geometry/checks/area02_toric_plumbing_lens.py` from the repo root.
Sources:
- Orlik–Raymond, Actions of the torus on 4-manifolds I, Trans. AMS 152 (1970) 531–559,
  [orlikraymond1.pdf](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/orlikraymond1.pdf): OPENED this
  session, §2.5, §3.6–3.9, §5.1–5.10.
- Milnor–Stasheff: RECALLED here; it was opened by another reader, see `sources/milnor_stasheff_digest.md`.
- My `sources/circle_lens_digest.md`, Loop 6.

## The one picture

![Polygon with slopes](../figures/fig_area02_toric_plumbing_lens.png)

The picture comes first: a convex polygon whose edges carry integer slopes.
- Each edge is an invariant 2-sphere, fixed by the circle subgroup of T² in the direction of that edge's
  normal.
- Each vertex is a fixed point of T².
- The self-intersection of an edge is read from its two neighbours alone: e = −det(left neighbour, right
  neighbour).
- A straight chord from one edge to another is the orbit space of a lens space L(r, s), where r is the
  determinant of the two edge normals.
- A chain of spheres (a linear plumbing) is a strip of polygon with two open ends, and the chord across
  the open ends is its boundary lens space.

Label: schematic orbit polygons, not to lattice scale; numbers computed from the listed normals. The drawn
slopes are not those of the written fans; only the numbers are exact.

## Worked examples

Conventions:
- List the inward edge normals u₁, …, u_t counterclockwise, primitive, with det(u_i, u_{i+1}) = 1 (a
  Delzant polygon).
- Write D_i for the sphere over edge i. Then D_i·D_{i±1} = 1, other distinct pairs meet 0 times, and
  D_i·D_i = e_i.
- The relation u_{i−1} + u_{i+1} = −e_i u_i gives e_i = −det(u_{i−1}, u_{i+1}). Use this in the complex
  orientation and counterclockwise normal order. Orlik–Raymond §3.9 p. 544 uses its own oriented order:
  reverse our list to translate their determinant product, or our CP² triangle would give −1. [DERIVED]
- Chords. For an oriented arc from v = (m, n) to v′ = (m′, n′), Orlik–Raymond §2.5 p. 540 uses
  r = det(v′, v), m s ≡ m′ and n s ≡ n′ mod r. If r = 0 the result is S² × S¹; if |r| = 1 it is S³.
  Both congruences are needed; one alone does not suffice. Reversing the arc reverses the orientation.
- The linear relations Σ_i ⟨m, u_i⟩ D_i = 0, for m ∈ Z², cut H₂ down to rank t − 2. [COMPUTED: these
  relations lie in the radical of the Gram matrix, for every polygon below]

### (a) CP²: a triangle

Normals: u₁ = (1, 0) for the line z₁ = 0, u₂ = (0, 1) for z₂ = 0, u₃ = (−1, −1) for z₀ = 0.

Self-intersections:
- e₁ = −det(u₃, u₂) = −det((−1,−1), (0,1)) = −(−1) = 1.
- e₂ = −det(u₁, u₃) = −det((1,0), (−1,−1)) = −(−1) = 1.
- e₃ = −det(u₂, u₁) = −det((0,1), (1,0)) = −(−1) = 1.

Each pair of edges meets at one vertex. The relations say D₁ = D₂ = D₃ = H. Form ⟨1⟩, signature 1.

The three circle subgroups fixing the three lines are (1,0), (0,1) and (1,1) = −(−1,−1). These are the three
slopes of Wall's corner triple in `circle_lens_digest.md` Loop 6, where σ(CP²) = 0 + 0 + 1.

A chord cutting off a vertex joins two edges with det((1,0), (0,1)) = 1, so it is L(1, ·) = S³. This is the
boundary of a ball around the fixed point (Orlik–Raymond 3.6–3.7 pp. 542–543). [COMPUTED]

### (b) Hirzebruch surfaces F_n and CP² # −CP²

Normals (1, 0), (0, 1), (−1, n), (0, −1). Reading each edge from its neighbours:
- e = −det((0,−1), (0,1)) = 0
- e = −det((1,0), (−1,n)) = −n
- e = −det((0,1), (0,−1)) = 0
- e = −det((−1,n), (1,0)) = n

On the two edges with normals (1,0) and (0,1), the form is

    [[0, 1],
     [1, −n]].

The determinant is −1, the form is indefinite, and the signature is 0 for every n.

The form is even when n is even, giving S² × S², and odd when n is odd, giving CP² # −CP². This matches
the t = 4 table of Orlik–Raymond 5.6 p. 552 (Q₀ = S² × S² when the relevant r is even, Q₁ = CP² # −CP² when
it is odd).

The directed chord from (1, 0) to (−1, n) has r = −n and s ≡ −1, so it is L(−n, −1) = L(n, 1). It splits
F_n into two disc bundles over the two remaining spheres, with Euler numbers −n and +n. In the figure,
n = 3 and the chord is L(3, 1).

### (c) Linear plumbing and L(p, q): two full cases

The Hirzebruch–Jung continued fraction writes p/q = a₁ − 1/(a₂ − 1/(⋯)) with all a_i ≥ 2. Build a strip:
- u₀ = (1, 0), u₁ = (0, 1), and u_{i+1} = a_i u_i − u_{i−1}.
- Edges 1, …, k are spheres with e_i = −det(u_{i−1}, u_{i+1}) = −a_i.
- The ends u₀ and u_{k+1} are open.

By Orlik–Raymond 5.9 p. 554 (OPENED), this region is the linear plumbing in the sense of Hirzebruch.

Case L(5, 2):
- 5/2 = 3 − 1/2, so (a₁, a₂) = (3, 2).
- Strip normals (1,0), (0,1), (−1,3), (−2,5).
- Check e₁ = −det((1,0), (−1,3)) = −3 and e₂ = −det((0,1), (−2,5)) = −2.
- Form Q = [[−3, 1], [1, −2]]: det = 6 − 1 = 5, trace −5, so both eigenvalues are negative and σ = −2.
- Q⁻¹ = (1/5)[[−2, −1], [−1, −3]], so the linking number of the dual of the first sphere is
  −Q⁻¹₁₁ = 2/5 = q/p.
- The last normal is (−2, 5) = (−q, p).
- For the directed weights (1,0) to (−q,p), r = −p, s ≡ −q, so L(−p,−q) = L(p,q); reversing the arc
  reverses the orientation. Here r = det((−2,5), (1,0)) = −5 and s ≡ −2, so the chord is L(5, 2).

Case L(7, 3):
- 7/3 = 3 − 1/(2 − 1/2), so (a₁, a₂, a₃) = (3, 2, 2).
- Strip normals (1,0), (0,1), (−1,3), (−2,5), (−3,7).
- Form Q = [[−3,1,0], [1,−2,1], [0,1,−2]].
- det Q = −3·(4 − 1) − 1·(−2) = −7, σ = −3, −Q⁻¹₁₁ = 3/7.
- The last normal is (−3, 7); r = −7, s ≡ −3, and the chord is L(−7, −3) = L(7, 3).

| p/q | a | form det | σ | last normal | −Q⁻¹₁₁ |
|---|---|---|---|---|---|
| 5/2 | 3, 2 | 5 | −2 | (−2, 5) | 2/5 |
| 7/3 | 3, 2, 2 | −7 | −3 | (−3, 7) | 3/7 |
| 7/2 | 4, 2 | 7 | −2 | (−2, 7) | 2/7 |
| 11/4 | 3, 4 | 11 | −2 | (−4, 11) | 4/11 |
| 13/5 | 3, 3, 2 | −13 | −3 | (−5, 13) | 5/13 |

The rule to see: the last normal of the strip is (−q, p), so the strip's two open ends read off the lens
space directly. The identification of the boundary with L(p, q), for the directed arc, is [COMPUTED]
through both Orlik–Raymond congruences. Its usual statement in plumbing language is [RECALLED: Hirzebruch–Neumann–Koh,
Differentiable manifolds and quadratic forms, 1971; not opened].

### (d) The disc bundles D(O(−p^k)) and the branched maps between them

One sphere with normals (1,0), (0,1), (−1, p^k):
- e = −det((1,0), (−1, p^k)) = −p^k.
- Form ⟨−p^k⟩, σ = −1 for every k, |det| = p^k.
- Boundary: the directed chord (1,0) to (−1,p^k) gives L(p^k, 1). Orlik–Raymond 3.9 p. 544 (OPENED): "if the boundary of a D²-bundle is L(r, 1) then
  its characteristic class is −r."

The map. Pulling back O(−p^{k−1}) along the degree-p branched map z ↦ z^p of S² gives O(−p^k). This is a
map f: D_k → D_{k−1} of degree p, branched over the fibres above 0 and ∞. It sends the zero section to p
times the zero section:
(f_*S)² = p²·(−p^{k−1}) = p·(−p^k) = p·(S·S).
- So the form scales by the degree, but σ(D_k) = −1 ≠ p·σ(D_{k−1}) = −p. [COMPUTED: this script, part (d);
  and `checks/circle_lens_tower.py` T3, which also checks that the pulled-back linking form scales by p]
- Multiplicativity fails here for two separate reasons: the map is branched, and the manifolds have
  boundary. Signature multiplicativity holds only for unbranched finite covers of closed manifolds
  (`LOOP_LEDGER.md` Loop 13).
- The boundary cover L(p^{k−1},1) → L(p^k,1) cannot extend to a connected unbranched degree-p cover
  D_{k−1} → D_k, since the target D_k is simply connected. [DERIVED] These branched maps of manifolds with
  boundary lie outside the closed unbranched multiplicativity theorem.

### (e) Orlik–Raymond: read the connected sum off the polygon

Orlik–Raymond §5 (OPENED, pp. 548–553) runs as follows:
- A smooth effective T² action on a closed simply connected 4-manifold has t ≥ 2 fixed points, with
  χ = t = 2 + b₂ (Lemma 5.1 p. 548).
- It has no finite isotropy other than the identity (Lemma 5.2 p. 549).
- The orbit space is a disc whose boundary is a polygon of t edges.
- For t = 2, 3, 4 the manifold is S⁴, ±CP², or one of S² × S², CP² # −CP², CP² # CP², −CP² # −CP²
  (5.4–5.6, table p. 552).
- For t > 4 there is a chord with det ±1, i.e. an invariant S³, and the manifold is an equivariant
  connected sum (Theorem 5.7 p. 553).

- Hexagon (1,0), (1,1), (0,1), (−1,0), (−1,−1), (0,−1), CP² blown up three times: all e = −1, b₂ = 4,
  σ = −2. Chords with |det| = 1 join edge pairs (0,2), (0,4), (1,3), (1,5), (2,4), (3,5); cutting along
  one splits off a ±CP². [COMPUTED]
- Pentagon (1,0), (1,1), (0,1), (−1,0), (0,−1): e = −1, −1, −1, 0, 0, b₂ = 3, σ = −1. [COMPUTED]

For every Delzant polygon checked here, σ = 4 − t and Σ e_i = 12 − 3t. [COMPUTED for the listed polygons. In
general this follows from Noether's formula for smooth projective toric surfaces, RECALLED.]

The rule σ = 4 − t is not true for all of Orlik–Raymond's manifolds. CP² # CP² carries a T² action with
t = 4 and σ = 2, with orientation signs ε that no convex Delzant polygon realises. [CLASSICAL: the t = 4
table on p. 552 lists it; the referee confirmed the entry, though its bars are faint in my copy] Remark 5.8 p. 554: the
connected-sum decomposition is not unique.

## The theorem behind the picture

1. Orlik–Raymond, Trans. AMS 152 (1970). [CLASSICAL, OPENED]
   - §2.5 p. 540: an oriented arc from v = (m, n) to v′ = (m′, n′) gives L(r, s) with r = det(v′, v),
     m s ≡ m′ and n s ≡ n′ (mod r); r = 0 gives S² × S¹, |r| = 1 gives S³.
   - §3.8–3.9 pp. 543–544: the region around one boundary arc is a D²-bundle over that sphere, with
     self-intersection ε_i ε_{i+1} det(v_{i−1}, v_{i+1}).
   - §5.7 p. 553: a closed simply connected 4-manifold with an effective T² action is an equivariant
     connected sum of S⁴, CP², −CP² and S² × S², with t ≤ 4 given by the table p. 552.
   - Remark 5.9 p. 554: the strip regions are Hirzebruch's linear plumbings.
2. The signature of a 4-manifold with boundary built by plumbing is the signature of the plumbing matrix,
   and σ(CP²) = 1 is the normalisation of Hirzebruch's theorem, Milnor–Stasheff Thm 19.4 p. 224. [RECALLED
   here; it is quoted in full with its page in `sources/milnor_stasheff_digest.md` §19]

## Where it touches the endgame

- In the closed model of `open-problems/ONE_SECTOR_BORDISM.md` §3, it is the marked quotient (B,f), not an
  individual sector, that is bordant over BC_m to σ(B) signed planes with trivial covering. The CP² triangle
  is the picture of one such plane: three lines, one unit of signature.
- In `circle_lens_digest.md` Loop 6 the same triangle is cut into two balls and a corner, and the whole
  unit sits in the corner term. The triangle illustrates a single Wall correction, not a nontrivial
  sheeted decomposition or an instance establishing B′. [DERIVED there]
- D's detector lives over a lens quotient (Problem B in the one-sector note). Part (c) shows how a lens
  space bounds an explicit plumbing with computable form and signature. This is background only. Statements
  about D depend on its Interface 7.1, and nothing here is used by D as written.
- Part (d) is the calibration for the rule "signature multiplicativity only for unbranched finite covers of
  closed manifolds". The tower has |σ| = 1 at every stage because its maps are branched and the manifolds
  have boundary. It is not a statement about D or O, and it does not reintroduce a class that persists down
  a tower in either manuscript.
- What the area does not give:
  - No free actions. Every effective T² action on a simply connected closed 4-manifold has fixed points
    (Lemma 5.1), and its finite cyclic subgroups have fixed points as well.
  - Nothing about Z_p.
  - No step of D or O is certified.

## Three things to try next

1. F₂ with normals (1,0), (0,1), (−1,2), (0,−1). Answer: self-intersections 0, −2, 0, 2; form
   [[0,1],[1,−2]], even, so S² × S²; σ = 0; the chord is L(2,1) = RP³. Script line "F_2".
2. The plumbing for L(7,2). Answer: 7/2 = [4, 2]; form [[−4,1],[1,−2]]; det 7; σ = −2; last normal
   (−2, 7); linking 2/7. Script line "L(7,2)".
3. Blow up two vertices of the CP² triangle. Answer: a pentagon with self-intersections −1, −1, −1, 0, 0;
   σ = −1; 3-sphere chords at edge pairs (0,2), (1,3), (1,4). Script lines "pentagon".

## What is still open here

Toric pictures have fixed points by necessity, and the endgame concerns free actions. How a polygon with
slopes survives when the circle subgroups are replaced by a free finite group, with sheet names around each
corner, is Problem B′ of the one-sector note. That question is [OPEN].
