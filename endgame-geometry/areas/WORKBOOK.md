# The eight areas, worked: one workbook

This file is the index followed by the eight modules, joined for reading in one piece. The modules in
`endgame-geometry/areas/` are the originals; figures are in `endgame-geometry/figures/`.


Status: a study workbook. It proves nothing about the Hilbert–Smith conjecture and certifies neither
Dabrowski's manuscript (D) nor the OpenAI manuscript (O). Statements about D depend on its Interface 7.1.
The closed free examples here do not construct geometric representatives for the manuscripts' sector
classes.

`LEARNING_PATH.md` ends with a table of eight areas. This folder does each of them. Every module has the
same shape: one picture, three to five examples worked by hand, the theorem behind the picture with the
page it is on, where it touches the last third of the argument, three things to try, and what is open.
Every module has a script that reproduces its numbers and draws its figure. Run one with
`python3 -B endgame-geometry/checks/areaNN_<name>.py` from the repository root.

## The modules

Group 1, where pictures come fastest.

| | Area | The picture | First number to compute |
|---|---|---|---|
| 01 | [Maslov index, Wall non-additivity, Meyer's cocycle](01_maslov_meyer.md) | Turn a pencil through half a turn and note the order in which it meets three lines. The same three slopes on a torus are three meridians. | Slopes (1,0), (0,1), (1,1): Wall's correction is +1, the signature of CP². Two equal Dehn twists over a pair of pants: signature −1. |
| 02 | [Toric four-manifolds, plumbing, lens spaces](02_toric_plumbing_lens.md) | A polygon whose edges carry slopes. Edges are spheres, vertices fixed points, a chord is a lens space, a strip is a plumbing. | Triangle: every edge has self-intersection +1. The strip for 7/3 = [3,2,2] has signature −3 and boundary L(7,3) in the module's stated direction. |
| 03 | [Fixed-point formulas, ρ and η](03_fixed_points_rho_eta.md) | Bars around the circle of characters: one spike for a rotation of CP², an even spread for a free action, an uneven set for the ρ-invariant of a lens space. | C₇: weights (1,0,…,0) against (1,1,…,1); the ρ-invariants of L(7,2), which are not multiplicities. |

Group 2, where the open problems of the one-sector note live.

| | Area | The picture | First number to compute |
|---|---|---|---|
| 05 | [Controlled topology, generalised manifolds](05_controlled_topology.md) | A matrix drawn as arrows on a space. Control means short arrows for the form, its inverse and the homotopies. | I − S/2 on eight points has band 1; its inverse reaches all the way round. The positive projection of S + Sᵀ decays only like 1/(πd). |
| 06 | [Witt spaces, intersection homology](06_witt_spaces.md) | A manifold except along a thin set of cone points. Cycles may touch the bad set only so much; the test is on the link. | Pinched torus: ordinary Betti numbers (1,1,1), intersection homology (1,0,1). The Thom space formed by capping the Euler −p disc bundle with the cone on L(p,1) is Witt, with form ⟨−p⟩ and signature −1. |

Group 3, the rest.

| | Area | The picture | First number to compute |
|---|---|---|---|
| 04 | [Equivariant bordism](04_equivariant_bordism.md) | A free three-sheeted cover sheds its handle through a film and leaves three permuted projective planes. | Ω₄(BC_m) ≅ Z by the signature of the quotient. Traces (3,0,0), weights (1,1,1). |
| 07 | [L²-signatures and approximation](07_l2_signatures.md) | Roots of unity fill the circle evenly; a band operator paints one third of them positive. | Closed unbranched cover: signature per sheet exactly 1. Band model: tends to −1/3. |
| 08 | [Orbit spaces of p-adic actions](08_padic_orbit_spaces.md) | A tower of circles, each wrapped p times round the one below; one fibre is 1, 3, 9, 27 points. | Degree two of the lens tower survives as Z[1/p]/Z; degree four dies. |

## A reading order

02, 01, 03, then 04, 07, then 05, 06, and 08 last. The first three are one afternoon each with a pencil.
Module 04 turns the bars of 03 into a film. Module 07 shows why dividing by the number of sheets throws
the contradiction away. Modules 05 and 06 are where the open problems sit. Module 08 is the space
everything would live on.

## What the eight add up to

These five sentences are a summary of the modules, not a new claim.

1. The unit is a corner. In CP² cut into three bidiscs, the whole signature 1 is Wall's correction for
   three slopes on one torus (01, 02). [CLASSICAL]
2. Equal parts is a fact about closed free actions. A closed oriented smooth four-manifold with a free
   orientation-preserving C_m-action is freely equivariantly bordant to signed blocks of permuted
   projective planes (04), so every character gets the same weight. The closed rotation of CP² is itself
   uneven: one spike (03). For a free action with smooth boundary the deviations from the quotient
   signature are −ρ (03); a cut with corners can also introduce a Wall correction (01). [CLASSICAL]
3. Compare the independently fixed total with equal weights in a lattice fixed in advance, before
   normalizing by the sheet count. Per-sheet averages of totals 1 and 0 both tend to zero (07). [DERIVED]
4. What is missing between 1 and 2 is control and a cycle. Small mesh is not control (05). Witt bordism
   gives equal weights on singular spaces under hypotheses, and bypasses rather than proves the
   cancellation of corner terms (06). Problems B and B′ of
   `open-problems/ONE_SECTOR_BORDISM.md` are exactly here. [OPEN]
5. Under Bredon–Raymond–Williams Thm 3 the integral cohomological dimension of the orbit space jumps by
   two. For connected orientable M with orientation preserved, a quotient of H_c^{n+2}(M/G; Z) is the
   Prüfer group Z[1/p]/Z; this is not a claim that the universal degree-two class pulls back
   nontrivially (08). Dimension alone gives no contradiction. [CLASSICAL, read from extracted text]

So the place to look for a picture of the contradiction is one corner: three sheeted pieces meeting along
a surface, with sheet names carried around it. Conditional on the graph cocycle identity, the differences
telescope on closed chains of graph triples. What remains open is to derive cancellation directly from
the actual sheeted gluing data, including kernels that are not graphs. [OPEN]

## How it was checked

Each module was written by one reader and checked by a separate referee, who reran the script, redid at
least two examples independently, and compared theorem statements with the cited pages. The corrections
were applied by the authors. What remains recalled rather than opened is listed in each module. Sign
conventions differ between sources; each module states its own.


---

## Area 01. Maslov index, Wall non-additivity, Meyer's cocycle

### The one picture

[DERIVED below] Put a pencil along the horizontal blue line and turn it counterclockwise through half a turn.
It meets the diagonal before the vertical, so the order you see is \(A,C,B\), not \(A,B,C\).
Identify opposite sides of the square: each line now records a loop that can bound a disk in a different solid torus.
[HEURISTIC] The right panel changes the question: instead of asking which loop dies, carry the whole torus around each hole and ask how it returns.
The directions are exact; the bundle over the pair of pants is schematic.

![Three lines, three meridians and a torus bundle](../figures/fig_area01_maslov_meyer.png)

### Worked examples

#### Three lines, six orders

Use the oriented area \(\omega(x,y)=x_1y_2-x_2y_1\) and write \([x,y]=\omega(x,y)\).
Take three distinct lines \(A,B,C\) spanned by \(u,v,w\).
To compute Wall’s form on the first line, find a triangle of vectors
\[
a+b+c=0,\qquad a\in A,\ b\in B,\ c\in C.
\]
For the second argument use another triangle. Pair the first side of the first triangle with the second side of the other:
\(\psi(a,a')=\omega(a,b')\).
For three distinct lines, \(B+C\) is the whole plane and the decomposition of \(-a\) in \(B+C\) is unique.

Here is a triangle you can write down without solving equations:
\[
a=[v,w]u,\qquad b=[w,u]v,\qquad c=[u,v]w.
\]
Expanding either coordinate gives six terms cancelling in pairs. Its first side is nonzero.
Thus the one-entry matrix in this basis is \([u,v][v,w][w,u]\).
Each change of vector length or direction multiplies the entry by a positive square.
The sign belongs to the lines, not their chosen arrows.

Put \(u=(1,0), v=(0,1), w=(1,1)\). The determinants are \(1,-1,-1\), so the result is \(+1\).
A cyclic permutation just rotates the factors. A transposition reverses three determinant signs after reordering.

| Ordered inputs | ABC | ACB | BAC | BCA | CAB | CBA |
|---|---:|---:|---:|---:|---:|---:|
| Wall index for the displayed area | 1 | −1 | −1 | 1 | 1 | −1 |

For arbitrary distinct lines, choose their representatives in an angular interval of length \(\pi\).
If met in input order, the first two successive determinants are positive, the last negative.
Thus the index is **minus** the counterclockwise order sign with this area convention.
If two lines coincide the quotient in Wall’s definition below is zero. The answer is then \(0\).

#### The torus that contributes a projective plane

Divide \(\mathbb{CP}^2\) into the three closed regions where respectively \(|z_0|, |z_1|, |z_2|\) is largest, allowing ties.
Each is a bidisk: divide by the largest coordinate and the other two coordinates have modulus at most one.
Keep regions 0 and 1. Each is contractible; deleting the interior of region 2 leaves their union.
On the common corner all three moduli agree. Put \(z_0=1\), \(z_j=r_j e^{i\theta_j}\).

| Face | Which circle can shrink? | Kernel in the \((\theta_1,\theta_2)\) basis |
|---|---|---|
| \(X_-\), regions 0 and 2 | \(r_1\to0\) | \(A=(1,0)\) |
| \(X_0\), regions 0 and 1 | \(r_2\to0\) | \(B=(0,1)\) |
| \(X_+\), regions 1 and 2 | \(z_0\to0\) in chart 1 | \(C=(1,1)\) |

In the last chart the ratio \(z_2/z_1\) stays fixed while \(z_0/z_1\) circles zero.
Both original angles change together. A reversal of both does not change the line.

Now check the sign rather than supply it from the desired answer.
The complex orientation in region 0 is the order \(dr_1,d\theta_1,dr_2,d\theta_2\), up to a positive factor.
Pass first to \(X_0\) by taking \(dr_1\) outward, then to its boundary by taking \(dr_2\) outward.
Moving \(dr_2\) past \(d\theta_1\) costs one minus sign.
So the induced area on the corner is **minus** the area in the first example.
The index is \(-1\). Wall subtracts it:
\[
\sigma(Y)=0+0-(-1)=+1.
\]
Capping by the remaining bidisk adds zero along a whole boundary, giving \(\sigma(\mathbb{CP}^2)=1\).
[DERIVED] This fixes the orientation left open in the absolute-value check in [the earlier toric calculation](../checks/circle_lens_maslov.py).
Wall’s own example on p. 269 is a Hopf disk bundle, not this three-chart calculation.

#### Two twists over a pair of pants

Use the loops of Figure 11 in the source cited below. With column coordinates take
\[
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad U=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]
These are twists in the two basis directions: one fixes the first loop and adds it to the second;
the other fixes the second and subtracts it from the first. Cut along the fixed loop and turn one bank once to see the added loop.
For monodromies \(A,B\) impose \((A^{-1}-I)x+(B-I)y=0\). Compute the signature \(\tau(A,B)\) of
\[
Q((x,y),(x',y'))=(x+y)^tJ(I-B)y'.
\]
Ignore zero directions. With these conventions the total space has signature \(-\tau\).

- For \(T,T\) the constraint is \(x_2=y_2\). The form is \(2y_2y'_2\): one positive direction.
- For \(T,U\) the constraint is \((-x_2,-y_1)=0\). Then \((I-U)y=0\): no surviving direction.
- For \(T,T^{-1}\) it is \(x_2=-y_2\), making the form zero again.

For **any** \(B=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in SL(2,\mathbb Z)\), take \(A=-I\).
Then \(x=(B-I)y/2\). Substitution and \(B^tJB=J\) give
\[
Q=\tfrac12(B+I)^tJ(I-B)
=\begin{pmatrix}-c&(a-d)/2\\(a-d)/2&b\end{pmatrix},
\qquad \det Q=1-(a+d)^2/4.
\]
Negative determinant gives signature zero. Positive determinant gives twice the sign of the matrix trace \(b-c\).
At determinant zero take the sign of \(b-c\), including zero.
For \(R=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) the matrix is \(-I\), not zero.

| Pair | \(T,T\) | \(T,U\) | \(T,T^{-1}\) | \(-I,T\) | \(-I,R\) | \(-I,-I\) |
|---|---:|---:|---:|---:|---:|---:|
| Meyer \(\tau\) | 1 | 0 | 0 | 1 | −2 | 0 |
| Signature of the bundle | −1 | 0 | 0 | −1 | 2 | 0 |

#### Two tori, three ways to identify their loops

[HEURISTIC] Draw two tori facing each other. Between them draw three strips: straight, straight with a changed sheet name, and twisted once.
This is a picture of three linear relations, **not** a claimed manifold decomposition.

On two copies of \(\mathbb C^2\) use \(\Phi=\operatorname{diag}(J,-J)\), conjugating the second argument.
The three subspaces are the graphs of \(I,uI,T\) with \(u^3=1\).
Each has half dimension and is isotropic because the two contributions cancel.
For \(u=1\) the first two coincide, hence index zero.
For \(u\ne1\) write the first two sides as \((x,x),(y,uy)\).
The negative of their sum must lie on the third graph, so
\[
(uI-T)y=(T-I)x,\qquad y=(x_2/(u-1),0)^t.
\]
Consequently \(\psi=(1-\bar u)x^tJ\overline{y'}=x_2\overline{x'_2}\).
The first coordinate drops out. Each nontrivial character sees exactly one positive line.
The table is **\(0,1,1\)**, the regular character minus the trivial one in multiplicity coordinates.
This is the index before Wall’s outer minus sign, not the value of a character at the three group elements.

[COMPUTED] [Run the exact check](../checks/area01_maslov_meyer.py) from the repository root:

    python3 -B endgame-geometry/checks/area01_maslov_meyer.py

[COMPUTED] All six orders, six bundle examples, ten \(-I\) tests and the three graph indices pass.
The graph example reproduces the relevant row of [the corner holonomy calculation](../checks/corner_holonomy_maslov.py) without numerical thresholds.

### The theorem behind the picture

[CLASSICAL, OPENED] [Wall, Non-Additivity of the Signature, pp. 269–271, Theorem p. 271](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf).
For the oriented \(4k\)-dimensional gluing with \(\partial Y_-=X_0-X_-\), \(\partial Y_+=X_+-X_0\),
and common oriented rim \(Z=\partial X_j\), take the kernels \(A,B,C\) of inclusion from \(H_{2k-1}(Z;\mathbb R)\) into the three faces in that order.
The symmetric form above lives on \(A\cap(B+C)/((A\cap B)+(A\cap C))\).
Subtract its signature from the sum of the two signatures. An empty rim leaves no such term.

[CLASSICAL, OPENED] [Endo, Hasegawa, Kamada and Tanaka, §3.1, Definition 3.1, Figure 11 and Theorem 3.2, p. 248](https://msp.org/gtm/2015/19-1/gtm-v19-n1-p09-p.pdf).
Their account of Meyer identifies the bundle signature with the negative of the form signature in Example 3.
Gluing pants in two ways gives the cocycle identity \(\tau(A,B)+\tau(AB,C)=\tau(A,BC)+\tau(B,C)\).
I used this opened statement, not Meyer’s original paper.

### Where it touches the endgame

[DERIVED] In [the one-sector note, corner problem](../open-problems/ONE_SECTOR_BORDISM.md), the proposed geometric substitute must compare **total** weights.
The last example gives different local weights despite using the same three underlying maps. So “each corner contributes equally” fails for general algebraic triples.
It does not disprove cancellation for actual closed gluings. The total correction would need its own argument.
[HEURISTIC] This is the obstacle to replacing a global equality of parts by an informal count over trivializing patches. No geometric sector cycle follows.

### Three things to try next

1. Replace the diagonal by \((1,-2)\). Answer: determinant signs \(+,-,+\), so index \(-1\) in the original plane.
2. Repeat the twist \(T^2\) at both holes. Answer: \(4y_2y'_2\), hence bundle signature \(-1\).
3. Replace \(T\) by \(T^{-1}\) in the graph example. Answer: \(y\) changes sign, giving \(0,-1,-1\).

### What is still open here

[OPEN] Can one show cancellation of the unequal parts directly from the actual gluing relations, including kernels that are not graphs?
The graph calculation alone does not furnish that argument.


---

## Area 02. Toric four-manifolds, plumbing, lens spaces

Script: `endgame-geometry/checks/area02_toric_plumbing_lens.py`. It prints PASS lines, exits 0, and draws
the figure. Run it as `python3 -B endgame-geometry/checks/area02_toric_plumbing_lens.py` from the repo root.
Sources:
- Orlik–Raymond, Actions of the torus on 4-manifolds I, Trans. AMS 152 (1970) 531–559,
  [orlikraymond1.pdf](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/orlikraymond1.pdf): OPENED this
  session, §2.5, §3.6–3.9, §5.1–5.10.
- Milnor–Stasheff: RECALLED here; it was opened by another reader, see `sources/milnor_stasheff_digest.md`.
- My `sources/circle_lens_digest.md`, Loop 6.

### The one picture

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

### Worked examples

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

#### (a) CP²: a triangle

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

#### (b) Hirzebruch surfaces F_n and CP² # −CP²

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

#### (c) Linear plumbing and L(p, q): two full cases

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

#### (d) The disc bundles D(O(−p^k)) and the branched maps between them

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

#### (e) Orlik–Raymond: read the connected sum off the polygon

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

### The theorem behind the picture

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

### Where it touches the endgame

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

### Three things to try next

1. F₂ with normals (1,0), (0,1), (−1,2), (0,−1). Answer: self-intersections 0, −2, 0, 2; form
   [[0,1],[1,−2]], even, so S² × S²; σ = 0; the chord is L(2,1) = RP³. Script line "F_2".
2. The plumbing for L(7,2). Answer: 7/2 = [4, 2]; form [[−4,1],[1,−2]]; det 7; σ = −2; last normal
   (−2, 7); linking 2/7. Script line "L(7,2)".
3. Blow up two vertices of the CP² triangle. Answer: a pentagon with self-intersections −1, −1, −1, 0, 0;
   σ = −1; 3-sphere chords at edge pairs (0,2), (1,3), (1,4). Script lines "pentagon".

### What is still open here

Toric pictures have fixed points by necessity, and the endgame concerns free actions. How a polygon with
slopes survives when the circle subgroups are replaced by a free finite group, with sheet names around each
corner, is Problem B′ of the one-sector note. That question is [OPEN].


---

## Area 03. Fixed-point formulas, ρ and η invariants

Script: `checks/area03_fixed_points_rho_eta.py`. Figure: `figures/fig_area03_fixed_points_rho_eta.png`.
Run from the repo root: `python3 -B endgame-geometry/checks/area03_fixed_points_rho_eta.py`.

### The one picture

![bars on the circle of characters](../figures/fig_area03_fixed_points_rho_eta.png)

Put the m characters of the cyclic group C_m on a circle, with the trivial character at the top. Over each character, draw a bar for how much of the signature sits in that character. A rotation of CP² gives one spike, because Sign(g) = 1 for every g and all weight lies on the trivial character. A free action gives an even spread: Sign(g) = 0 for g ≠ 1, so every character carries the same weight. An isolated fixed point gives a product of cotangents, −cot(a/2)cot(b/2). Its Fourier transform is uneven, and for the disc that transform is exactly the APS ρ-invariant ρ_χ of the lens space on its boundary. The third panel shows these ρ_χ, which are not signature multiplicities. The figure is an exact drawing of the computed numbers for m = 7. Bar length is proportional to the value, and the right panel is drawn 1.4 times longer. [COMPUTED]

### Worked examples

Notation. Let ζ = e^{2πi/m}. The weight of a character χ_j(ζ^k) = ζ^{jk} is m(χ_j) = (1/m) Σ_k Sign(ζ^k) ζ^{−jk}. This is the multiplicity of χ_j in H⁺ minus its multiplicity in H⁻.

#### (a) C_m rotating CP²: three fixed points, sum 1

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

#### (b) The disc D⁴ with weights (1,q): the defect and ρ of L(p,q)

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

#### (c) A free action: no fixed points, an even spread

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

#### (d) η of the circle and of L(p,1), by hand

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

#### (e) The bars

The figure draws the signature multiplicities m(χ) for (a) and (c), and the APS ρ-invariants ρ_χ(L(7,2)) for (b), at m = 7. The bars are (1,0,0,0,0,0,0), (1,1,1,1,1,1,1) and (0, −1/7, 3/7, 5/7, 5/7, 3/7, −1/7). The last row sums to σ_1 = 2 = −7·η(L(7,2)) [COMPUTED].

### The theorem behind the picture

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

### Where it touches the endgame

- Uniform weights. In a closed free C_m-manifold the weights are uniform, as in (c) [DERIVED from (2-4) with empty boundary]. This is the one-sector picture: one number per character, all equal.
- Where unevenness comes from. In (a) the weights are maximally uneven despite the constant trace; only (c) is uniform. For a free action on a compact manifold with smooth boundary the departure from the quotient signature is −ρ; this does not describe general corner corrections. This is an illustration only (LOOP_LEDGER.md, Loop 13 #4). Neither D nor O mentions ρ or η, and nothing here is a step of either manuscript [HEURISTIC].
- What this area does not give.
  - It gives no bound on ρ in a tower. The ρ values above grow with p; for example, the largest ρ of L(p,1) is 7/5, 17/7, 49/11 at p = 5, 7, 11, roughly 0.45p [COMPUTED].
  - It gives no persistence statement.
  - It gives no control from small mesh [OPEN].
- Statements about D. Any statement about D depends on its Interface 7.1 and is not certified here.
- Multiplicativity. Signature multiplicativity is used only for unbranched finite covers of closed manifolds. The disc in (b) is branched at 0, which is why it has a defect.

### Three things to try next

1. Compute ρ(L(5,1)) by hand from σ_g = −cot²(πk/5). Answer: (0, 3/5, 7/5, 7/5, 3/5), summing to 4 = −5η.
2. Cut CP² in (a), with m = 7, into a ball B around [0:0:1] and its complement X. Identify the boundary and check that Sign(g, X) = 1 is recovered. Answer: ∂B=S³, not a lens space. At [0:0:1] the tangent weights are (−2,−1); after swapping coordinates and inverting the generator, ∂B/C₇=L(7,2). The complement has the opposite boundary defect, so the other two terms plus the defect of ∂B, which is the third term, sum to 1.
3. Show that ρ(L(p,p−1)) = −ρ(L(p,1)). Answer: replacing q by −q flips the sign of each cot(πkq/p). Compare rows L(7,6) and L(7,1).

### What is still open here

Whether ρ terms of this kind can be kept small along a tower of covers is [OPEN], and neither manuscript addresses it. General corner corrections, as opposed to smooth free boundaries, are not described by ρ at all.


---

## Area 04. Equivariant bordism: one handle, three projective planes

### The one picture

[DERIVED] Start with the black circle on the left: travelling once around the circle downstairs moves you to the next sheet upstairs.
The three green disks mark copies of the complex projective plane attached to a single connected cover.
In the middle a five-dimensional bordism fills in the handle and leaves three separate planes, still permuted by the group.
The green bars count one positive line for each character; the orange numbers are traces, not weights.
This is a schematic film of the first calculation below, not a drawing of a deformation through homeomorphic spaces.

![The connected three-sheet cover becomes three permuted projective planes. The quotient changes by bordism.](../figures/fig_area04_equivariant_bordism.png)

### Worked examples

#### The film you can build by hand

[DERIVED] Use smooth compact oriented manifolds, closed at the ends, and orientation-preserving actions throughout.
Write \(G=C_m=\langle g\rangle\), \(m>1\), and \(P=\mathbb{CP}^2\) with its complex orientation.
Take \(B=(S^1\times S^3)\#P\). Mark the circle by sending its generator to \(g\).
The corresponding cover over the handle wraps \(m\) times round the circle.
The ball removed for the connected sum lifts to \(m\) disjoint balls, so attach \(m\) punctured planes upstairs.
The result is \(M=(S^1\times S^3)\#\,mP\), where \(mP\) here means connected summands.

[DERIVED] For the film, take \(S^1\times D^4\) and \(P\times[0,1]\).
Join their boundaries by a five-dimensional 1-handle meeting the second piece at time 1.
With the indicated orientations the new boundary is \(B\sqcup(-P)\): the join makes the connected sum at one end only.
The circle map extends over the first piece, is constant on the plane cylinder, and the two can be joined across the 1-handle.
Thus the covering extends, including over the joining handle. Its restriction to the other end is \(G\times P\).
There the planes are disjoint, not connected summands. The generator shifts their names cyclically.

[DERIVED] Two transverse projective lines meet once positively. The handle contributes no middle homology.
The separating 3-spheres have no first or second homology, so the middle forms of these connected sums are orthogonal sums.
For \(m=3\) the numbers at the ends are:

| End | Quotient form | Upstairs form | Upstairs signature |
|---|---|---|---:|
| Connected | \(\langle1\rangle\) | \(\operatorname{diag}(1,1,1)\) | 3 |
| Separated | \(\langle1\rangle\) | \(\operatorname{diag}(1,1,1)\) | 3 |

#### Why the same final picture works for every free action in dimension four

[CLASSICAL] Write \(\Omega_j=\Omega_j^{SO}(\mathrm{pt})\). The low-degree coefficients are
\(\Omega_0=\mathbb Z,\ \Omega_1=\Omega_2=\Omega_3=0,\ \Omega_4=\mathbb Z[P]\).
This is the table after Corollary 17.5, not a consequence of the rank bound alone
([Milnor–Stasheff, §17, modernized edition pp. 206–207, OPENED](https://www.uio.no/studier/emner/matnat/math/MAT9580/v23/documents/characteristic-classes.pdf)).

[CLASSICAL] Picture \(BG=S^\infty/C_m\) with simultaneous scalar rotation of all complex coordinates.
Its lens-space cells have one generator in each dimension. Opposite faces cancel for an odd cell.
The attaching sphere of a positive even cell covers the preceding top cell \(m\) times with the same sign
([Hatcher, Example 2.43, pp. 144–146, OPENED](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf)).

[DERIVED] For \(m=3\), the integral cellular chain from dimension 5 down to 0 is

\[
\mathbb Z\xrightarrow{0}\mathbb Z\xrightarrow{3}\mathbb Z
\xrightarrow{0}\mathbb Z\xrightarrow{3}\mathbb Z\xrightarrow{0}\mathbb Z .
\]

Each positive even differential is injective. Each odd cycle group is \(\mathbb Z\), with boundaries \(3\mathbb Z\) from the next cell.
For every odd \(m\) replace 3 by \(m\), including the boundary from dimension 6 into dimension 5.

[CLASSICAL] Filter by skeleta. The homological Atiyah–Hirzebruch spectral sequence for oriented bordism has
\(E^2_{a,b}=H_a(BG;\Omega_b)\), with \(d_r:(a,b)\to(a-r,b+r-1)\).
The surviving groups are the successive quotients of the filtration on \(\Omega_{a+b}^{SO}(BG)\)
([Conner–Floyd, §7, pp. 16–17, OPENED](https://www.uio.no/studier/emner/matnat/math/MAT9580/v23/documents/conner-floyd-differentiable-periodic-maps-1964.pdf)).

[DERIVED] Read the five positions on the degree-four diagonal, from right to left.

| Position | Calculation | Result |
|---|---|---|
| \((4,0)\) | \(H_4(BG;\mathbb Z)=\ker(m:\mathbb Z\to\mathbb Z)\) | 0 |
| \((3,1)\) | \(H_3(BG;\Omega_1)\) | 0 |
| \((2,2)\) | \(H_2(BG;\Omega_2)\) | 0 |
| \((1,3)\) | \(H_1(BG;\Omega_3)\) | 0 |
| \((0,4)\) | \(H_0(BG;\mathbb Z[P])\) | \(\mathbb Z[P]\) |

[DERIVED] Nothing leaves column 0. The possible incoming sources for \(r=2,3,4\) are \((2,3),(3,2),(4,1)\), all zero.
For \(r=5\) the source is a subquotient of \(H_5(BG;\mathbb Z)=\mathbb Z/m\).
A map from a finite group into the still intact \(\mathbb Z\) is zero. For \(r>5\) the second index is negative.
There is only one surviving filtration quotient, hence no extension to decide.
As a check, inclusion of a point followed by collapse is the identity on the point summand.

[DERIVED] Now take \(m=2\). Every 3 in the cellular chain becomes 2, **not zero**: coefficients are integral.
The same three coefficient rows vanish, and \(d_5\) can only map a group of order at most 2 into \(\mathbb Z\).
For \(m=2u\) the same argument uses multiplication by \(2u\) and a finite source of order dividing \(2u\).
No extra mod-2 term occurs on this diagonal. Signature sends \([P]\) to \(1\), so for both parities

\[
\Omega_4^{SO}(BC_m)\xrightarrow[\cong]{[B,f]\mapsto\sigma(B)}\mathbb Z,
\qquad \widetilde\Omega_4^{SO}(BC_m)=0 .
\]

#### Where the torsion went: the circle and the three-dimensional lens

[DERIVED] In total degree 1 only \((1,0)\) survives. In degree 3 only \((3,0)\) can survive.
There is no incoming differential to row 0. The possible targets from \((3,0)\) are \((1,1)\) and \((0,2)\), both zero.
The edge map is therefore an isomorphism in both degrees.
[CLASSICAL] It sends \([B,f]\) to \(f_*[B]\)
([Conner–Floyd, (7.2), p. 17, OPENED](https://www.uio.no/studier/emner/matnat/math/MAT9580/v23/documents/conner-floyd-differentiable-periodic-maps-1964.pdf)).

[DERIVED] The one-skeleton is a circle classifying \(z\mapsto z^m\).
The three-skeleton is \(L(m;1,1)=S^3/C_m\), with the map classifying its sphere cover.
Each fundamental cycle uses its top cell once. Inside the infinite lens space the next cell kills exactly \(m\) copies.
The lens manifold alone bounds in oriented bordism; the obstruction is to extending the specified map.

| \(m\) | \(\Omega_1^{SO}(BC_m)\) | Order of the marked lens in \(\Omega_3^{SO}(BC_m)\) | Reduced degree 4 |
|---:|---|---:|---:|
| 2 | \(\mathbb Z/2\) | 2 | 0 |
| 3 | \(\mathbb Z/3\) | 3 | 0 |
| 4 | \(\mathbb Z/4\) | 4 | 0 |

#### Count the bars without the index theorem

[DERIVED] Let \(s=\sigma(B)\). The degree-four calculation replaces the marked quotient by \(s\) signed copies of \(P\) with constant map.
Lift the bordism to the covers. A negative copy reverses orientation.
Each positive block upstairs has basis \(e_0,\ldots,e_{m-1}\) of projective lines with \(ge_j=e_{j+1}\) cyclically.
Put \(\zeta=e^{2\pi i/m}\). The vector \(\sum_j\zeta^{-aj}e_j\) has eigenvalue \(\zeta^a\).
The \(m\) eigenvalues are distinct and all these lines are positive, so every signed multiplicity is \(s\).
The boundary argument below transports that answer back through the film.

\[
\operatorname{Sign}(g^r,M)=s\sum_{a=0}^{m-1}\zeta^{ar}
=\begin{cases}ms&m\mid r,\\0&m\nmid r.\end{cases}
\]

[COMPUTED] For \(m=3,s=1\) the bars are \((1,1,1)\); the traces are \((3,0,0)\).
The [offline check](../checks/area04_equivariant_bordism.py) tests the finite lens boundary matrices and exact Fourier identities for eight orders and four signs or sizes of \(s\).
It tests the algebra, not the existence of a bordism. Run from the repository root:

~~~sh
python3 -B endgame-geometry/checks/area04_equivariant_bordism.py
~~~

#### A fixed point that cannot be erased

[DERIVED] On \(P\) use the involution \([x:y:z]\mapsto[x:y:-z]\).
The fixed set consists of the projective line \(z=0\) and the point \([0:0:1]\).
The normal sign action along the line has real rank two. At the point, affine coordinates \((x/z,y/z)\) both change sign, giving rank four.
An invariant metric, obtained by averaging, makes the involution linear in exponential charts.
An equivariant collar gives the same local picture at a boundary. In any five-dimensional equivariant bordism the rank-four fixed stratum is thus a compact 1-manifold.
Its boundary has even cardinality. Consequently the parity of isolated fixed points survives the bordism.

[DERIVED] Compare with \(S^1\times S^3\) carrying a half-turn on \(S^1\), with two punctured planes attached at a free orbit of two balls.
The resulting free example has signature 2. Compare it with the disjoint union of the involution above and complex conjugation on a second \(P\).
Conjugation reverses two imaginary coordinate axes, hence preserves orientation. Its fixed points are precisely the real projective plane: in a chart normalized to one nonzero coordinate, both other coordinates must be real.
It adds signature 1 and no isolated point. Both examples thus have ordinary signature 2, but their isolated counts modulo 2 are \(0\) and \(1\).

[CLASSICAL] This uses the fixed-normal-data viewpoint of [Conner–Floyd, §24, pp. 61–62, (24.2), OPENED](https://www.uio.no/studier/emner/matnat/math/MAT9580/v23/documents/conner-floyd-differentiable-periodic-maps-1964.pdf).
Their theorem there computes an **unoriented** bordism class from a projectivized normal bundle. The parity argument above is direct, not a claim that (24.2) classifies oriented actions.

### The theorem behind the picture

- [CLASSICAL] **Principal bordism.** For finite \(G\), free oriented \(G\)-bordism is oriented bordism over \(BG\).
  Downstairs take the quotient and the classifying map. In reverse pull back \(EG\to BG\), on the ends and on the entire bordism
  ([Conner–Floyd, (19.1), p. 51, OPENED](https://www.uio.no/studier/emner/matnat/math/MAT9580/v23/documents/conner-floyd-differentiable-periodic-maps-1964.pdf)).
- [CLASSICAL] **Signature through a film.** The equivariant signature vanishes on oriented equivariant boundaries.
  A permutation moving every component has zero trace on the signed representation. Gordon uses this on a free cyclic action in dimensions two and four
  ([Gordon, §1 property (4), p. 162; §2 Lemmas 1 and 3, pp. 164, 166, OPENED](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/gordon1.pdf)).

[DERIVED] Here is the boundary argument in dimension four. On \(N=\partial W^5\) take the image \(L\) of \(H^2(W;\mathbb C)\) in \(H^2(N;\mathbb C)\).
Pairing a boundary class with every restriction is, by the cup boundary identity, pairing its connecting image in \(H^3(W,N)\) with every class in \(H^2(W)\).
Poincaré–Lefschetz duality makes this latter pairing perfect, so \(L^\perp=\ker\delta=L\) by exactness.
The image is invariant. Its projections to invariant positive and negative spaces are injective by isotropy and are isomorphisms by dimension.
The two representations cancel. Thus the signature character of one end equals that of the other.

### Where it touches the endgame

[DERIVED] In the [one-sector note, §§3 and 5.1](../open-problems/ONE_SECTOR_BORDISM.md), the film above supplies Proposition 3 in dimension four and the bar calculation gives Proposition 2.
For Proposition 1, diagonalize the local system of functions on the \(m\) sheets. The character vector has squared norm \(m\), so its pushdown pairing differs by a positive factor, not a signature factor.
To compare two twists use the film with one line bundle and return with the other. Glue the flat bundles over the common trivial end.
An undecorated cylinder forgets exactly the holonomy being compared.

[KILLED] **Taking one \(m\)-th of the film.** A single outgoing plane is a manifold, but the generator sends it to another plane.
In free bordism the upstairs signature map has image \(m\mathbb Z\), not \(\mathbb Z\).
Thus no integral free film can end in total signature \(1\). Even if rational coefficients permit division, the integer bar test would be lost.

[DERIVED] Conditional on Interface 7.1, [D, §§6–7, pp. 17–21 and §16.1, p. 43](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf) compares an extracted signature tail of \(+1\) with equal \(p\)-tuples of character weights.
This film explains the closed free model; it does not turn that controlled class into a manifold. The argument here also gives no sheaf-sector cycle for O.

### Three things to try next

1. [DERIVED] Reverse the orientation in the picture. Answer: weights \((-1,-1,-1)\), traces \((-3,0,0)\).
2. [DERIVED] Take \(m=4\) and quotient signature \(-2\). Answer: the half-turn trace is \(0\); the upstairs signature is \(-8\).
3. [DERIVED] Double the marked lens for \(m=6\). Answer: \(2\) in \(\mathbb Z/6\) has order \(3\).

### What is still open here

[OPEN] The missing comparison in this project is a controlled geometric realization retaining the original integral weights and the scalar normalization. The closed free computation cannot supply it.


---

## Area 05. Controlled topology and generalised manifolds

### The one picture

Draw a matrix over a metric space by placing each basis vector at a point of the space and drawing
an arrow from point j to point i whenever entry (i, j) is nonzero. The matrix is epsilon-controlled
when every arrow has length at most epsilon. For a quadratic or symmetric form, short arrows on the
form alone are not enough: control must hold for the form, its inverse, and all chain homotopies in
the duality package, not only for the mesh of a triangulation. Squeezing concerns representatives
of controlled cobordism classes under stability hypotheses. Quinn's index is a separate local
obstruction to a manifold resolution, not the entire zero-radius limit or a test of being locally
Euclidean.

![Controlled algebra: short arrows, non-local inverses and signs, and the squeezing threshold](../figures/fig_area05_controlled_topology.png)

Label: Panels 1 and 2 are exact drawings from `endgame-geometry/checks/area05_controlled_topology.py`;
Panel 3 is a schematic.

### Worked examples

All numerical checks below are reproduced by running
`python3 -B endgame-geometry/checks/area05_controlled_topology.py` [COMPUTED].

#### (a) A banded matrix whose inverse is not banded

Picture a line of integer sites Z with a shift S sending site j to j + 1. The operator
T = I - S/2 on l^2(Z) has only arrows of length 0 and 1 (bandwidth 1). Its inverse is the
geometric series T^(-1) = sum_{k >= 0} 2^(-k) S^k, which sends site 0 to every site k >= 0 with
weight 2^(-k) > 0. The inverse has arrows of every length and is not banded.

Now wrap the line into a finite 8-cycle C_8 of circumference 1 (spacing 1/8) with cyclic shift S_8.
Set T_8 = I - S_8/2. Every arrow of T_8 has cyclic distance at most 1/8 (cyclic bandwidth 1).
Because S_8^8 = I, we have (I - S_8/2)(sum_{k=0}^{7} 2^(-k) S_8^k) = (1 - 2^(-8)) I = (255/256) I,
so

(T_8^(-1))_{i,j} = (256/255) * 2^(-((i - j) mod 8)).

The first column of 255 * T_8^(-1) is [256, 128, 64, 32, 16, 8, 4, 2]. Every entry is nonzero, so
T_8^(-1) has cyclic bandwidth 4 (radius 1/2, the maximum on C_8; Panel 1).

Even controlling both a form and its inverse is not enough to keep the spectral sign local. In
`endgame-geometry/checks/models.py` ("counterexample: cyclic bands [7, 7], shift 8, trace 4") and
`endgame-geometry/figures/fig_locality_trace.png`, a 16-by-16 symmetric form B on C_16 and its
inverse B^(-1) both have cyclic bandwidth 7 and therefore vanish on the half-turn shift g = S_16^8,
giving tr(g B) = tr(g B^(-1)) = 0, yet the spectral sign sgn(B) puts nonzero entries on the shift 8
and has tr(g sgn(B)) = 4 [COMPUTED].

#### (b) A banded symmetric matrix whose positive spectral projection has long range

Picture the 66-cycle C_66 with its nearest-neighbour adjacency matrix A = S_66 + S_66^T. Every
arrow of A has cyclic distance 1 (bandwidth 1). Its eigenvalues are lambda_k = 2 cos(2 pi k / 66)
for k = 0, ..., 65. Because 4 does not divide 66, zero is not an eigenvalue
(min |lambda_k| = 2 sin(pi/66) = 0.0952), so A is invertible with 33 positive and 33 negative
eigenvalues.

Let P_+ = (I + sgn(A))/2 be the orthogonal projection onto the positive eigenspace. Because P_+ is
a step function of A with a jump at 0, its Fourier series is a Dirichlet kernel with exact entry
|(P_+)_{0,d}| = 1 / (66 sin(pi d / 66)) for every odd cyclic distance d (and 0 for even d > 0).
Measured values from the script [COMPUTED]:

| Cyclic distance d | \|A_{0,d}\| | \|(P_+)_{0,d}\| | 1 / (pi d) | Ratio |
|---:|---:|---:|---:|---:|
| 1 | 1.00000 | 0.31843 | 0.31831 | 1.000 |
| 3 | 0.00000 | 0.10646 | 0.10610 | 1.003 |
| 5 | 0.00000 | 0.06427 | 0.06366 | 1.010 |
| 9 | 0.00000 | 0.03647 | 0.03537 | 1.031 |
| 15 | 0.00000 | 0.02314 | 0.02122 | 1.090 |
| 25 | 0.00000 | 0.01632 | 0.01273 | 1.282 |
| 33 (antipode) | 0.00000 | 0.01515 | 0.00965 | 1.571 |

The matrix A stops at d = 1, while P_+ decays only as 1/(pi d) and reaches the antipode d = 33 with
exact height 1/66 = 0.01515 (Panel 2). Taking the positive spectral projection of a banded matrix
destroys bandedness.

#### (c) Controlled forms on the circle: one that squeezes and toy obstructions

Work on the 8-cycle C_8 of circumference 1 (spacing 1/8).

1. A form that squeezes to radius 0. Put the 2-by-2 block [[1, 1], [1, 2]] on the adjacent pair
   {0, 1} and the identity on vertices 2 through 7. Call this symmetric form B_short. Both B_short
   and B_short^(-1) have arrow length 1/8, which sits inside a contractible arc of the circle. The
   elementary shear E equal to [[1, -1], [0, 1]] on {0, 1} and I elsewhere also has arrow length
   1/8, and E^T B_short E = I_8. The arrows shrink from length 1/8 to length 0 without leaving the
   arc [COMPUTED].
2. Two heuristic toy obstructions [HEURISTIC; numerical traces COMPUTED]. First, take the antipodal
   swap B_anti = S_8^4, which is symmetric and self-inverse (B_anti^2 = I_8) with arrow length 1/2
   and half-turn signature tr(g sgn(B_anti)) = 8 for g = S_8^4. The half-turn signature prevents a
   g-equivariantly congruent form from having spectral sign of radius < 1/2, not necessarily the
   form itself. Second, for the cyclic shift S_8 on C_8, the shift's +1 counts oriented crossings
   of a chosen edge, unlike a diagonal permutation; this is not a proved invariant of controlled
   L-cobordism.
3. The genuine circle class in L-homology [CLASSICAL]. For the 4-periodic quadratic surgery
   spectrum, H_1(S^1; L) = L_1(Z) ⊕ L_0(Z) = Z, with no contribution from a point. A generator uses
   the circle class with a generator of L_0(Z) as coefficient; the bare differential I - S_N
   specifies no quadratic structure.

### The theorem behind the picture

#### (d) Controlled L-groups, stability, and why M/Z_p does not obviously meet the hypotheses

Picture a space X carrying a control map p_X : M -> X, a ring with involution R, and two radii
delta >= epsilon > 0. The controlled L-group L_n^{delta,epsilon}(X; p_X, R) consists of cobordism
classes of n-dimensional epsilon-connected, epsilon-quadratic, epsilon-Poincare complexes of
finitely generated free geometric R-modules over X, modulo delta-connected delta-Poincare
cobordisms [CLASSICAL; OPENED: [Ranicki–Yamasaki (2006), Controlled L-theory, Defs. 2.1–2.2, 3.6 and §§5–7](https://arxiv.org/html/math/0402217v2)].
For the open-cone counterpart see
[Ferry–Pedersen (1995), Epsilon Surgery Theory, §§1–2, pp. 167–171](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/epsilon.pdf)
[CLASSICAL; OPENED].

Stability (squeezing) says that once control is fine enough, shrinking it further changes nothing
[CLASSICAL; OPENED: [Pedersen–Yamasaki (2006), Stability in controlled L-theory, §1 Thm. 1, p. 67](https://arxiv.org/pdf/math/0402218)]:
Pedersen–Yamasaki Thm. 1 gives stability for fixed n and finite polyhedron X, for polyhedral
stratified systems of fibrations and any involutive ring: there exist delta_0 > 0 and kappa > 1
(depending on X and p_X) such that L_n^{delta,epsilon}(X; p_X, R) is independent of (delta,
epsilon) for all kappa * epsilon <= delta <= delta_0. It does not identify D's tail category with
those groups.

Identification with L-homology [CLASSICAL; OPENED]: For identity control and R = Z, assembly
identifies the stable group with H_n(X; L) for compact metric ENRs
([Mio–Ranicki (2006), Thm. 10.1](https://arxiv.org/html/math/0403261v3)).
[Ranicki–Yamasaki (2006), Thm. 8.5, p. 145](https://arxiv.org/html/math/0402217v2) treats finite
polyhedra and fibrations with path-connected fibre F and Wh(pi_1 F × Z^k) = 0 for all k >= 0, with
fibrewise integral L coefficients. Neither theorem gives this identification over Q.

Why the orbit space M/Z_p of a hypothetical free p-adic action on an n-manifold M does not
obviously meet these hypotheses [CLASSICAL / DERIVED]:

- M/Z_p (and every intermediate quotient M/p^i Z_p) is neither a finite polyhedron nor a compact
  metric ANR; it is not even locally 1-connected.
- Its integral cohomological dimension is n + 2 rather than n
  ([Yang 1960, RECALLED; summarized in Raymond 2022, OPENED](https://celebratio.org/Williams_RF/article/1023/)),
  though it is a rational cohomology n-manifold
  ([Biller 2003, §4 Thms. 4.1 & 4.4, OPENED](https://www.ams.org/journals/tran/2003-355-01/S0002-9947-02-03123-9/S0002-9947-02-03123-9.pdf)).
- The quotient map M -> M/Z_p has Cantor fibres Z_p, which are totally disconnected and therefore
  fail path-connectedness and UV^1.

#### (e) Quinn's local index and the BFMW examples

Quinn's local index [CLASSICAL; OPENED: [Hegenbarth–Repovs (2006), §1 Thm. 1.4](https://arxiv.org/html/math/0608654v3)]:
Every connected ANR homology n-manifold X (n >= 5) carries a canonical local integer I(X) in
1 + 8Z that is constant on every nonempty open subset (I(U) = I(X)) and invariant under finite
covers (I(cover) = I(X)). For connected ANR homology n-manifolds (n >= 5), I = 1 iff a manifold
resolution exists.

Bryant–Ferry–Mio–Weinberger (BFMW) examples [CLASSICAL; OPENED: [Hegenbarth–Repovs (2006), §§1–2 Thms. 1.1 & 1.4](https://arxiv.org/html/math/0608654v3)]:
BFMW examples (n >= 6) with I = 1 + 8k for k ≠ 0 have no manifold points; ordinary manifolds
realize k = 0 (realizing the full range of all 1 + 8k is [RECALLED]). They are built as inverse
limits of controlled eta_i-Poincare complexes with UV^1 bonding maps and satisfy delta-Poincare
duality for every delta > 0, showing that arbitrarily fine controlled duality alone does not force
local Euclidean structure.

### Where it touches the endgame

Dabrowski's manuscript (D), conditional on its Interface 7.1 package, does not run controlled
L-theory over M/Z_p; it maps into a fixed finite polyhedron X = T/C_p (a lens space) covered by a
sphere T, where Pedersen–Yamasaki stability applies to controlled L-groups over X
[DERIVED: `endgame-geometry/open-problems/ONE_SECTOR_BORDISM.md` §5.2]. The OpenAI manuscript (O)
bypasses metric control altogether: O uses categories generated by proper direct images under
arbitrary continuous maps; the images need not be constructible.

Problem B of `endgame-geometry/open-problems/ONE_SECTOR_BORDISM.md` (§5.2) sits right at the bridge
between controlled L-theory and D's detector lemma:

- Problem B(a) [HEURISTIC / OPEN] asks to verify that for X a lens space and
  kappa * epsilon <= delta <= delta_0, every class in L_4^{delta,epsilon}(X; Q) tensor Q is the
  controlled signature of a rational multiple of CP^2 mapped to a point of X. Because neither
  Mio–Ranicki Thm. 10.1 nor Ranicki–Yamasaki Thm. 8.5 gives the identification with H_4(X; L(Q))
  over R = Q, that rational assembly step must be checked explicitly.
- Problem B(b) [OPEN] is the genuine gap: D has no single fixed radius (delta, epsilon), only a
  tail sequence of G_i-equivariant algebraic duality packages whose propagation tends to 0 under
  an eventual relation (conditional on Interface 7.1), and comparing D's tail relation against
  controlled cobordism while keeping the growing sheet groups G_i separate from the fixed detector
  group C_p is not in the published literature.

What controlled topology does NOT give [KILLED / CLASSICAL]:

- Small mesh alone is not control (Example (a) and `fig_locality_trace.png`).
- Quinn's local index I(X) cannot produce a "1 vs. multiple of p" contradiction on M/p^i Z_p, both
  because I(X) is invariant rather than multiplicative under finite covers and because M/p^i Z_p
  is not an ANR homology manifold [DERIVED: `endgame-geometry/sources/controlled_lit_digest.md` Loop 2].

### Three things to try next

1. On C_8, replace T_8 = I - S_8/2 by T_8(a) = I - a S_8 for 0 < a < 1 and compute the antipodal
   entry (T_8(a)^(-1))_{4,0}.
   Answer: For 0 < a < 1 the entry a^4 / (1 - a^8) is positive and diverges like 1 / [8(1 - a)] as
   a -> 1^-.
2. On C_N with N = 66, verify why |(P_+)_{0,d}| = 0 for every nonzero even d while
   |(P_+)_{0,d}| = 1 / (N sin(pi d / N)) for every odd d.
   Answer: The positive modes k in (-N/4, N/4) form a symmetric block of length N/2 = 33, so the
   discrete Fourier sum is sin(pi d / 2) / (N sin(pi d / N)), which vanishes for even d > 0 and has
   modulus 1 / (N sin(pi d / N)) for odd d.
3. Explain in one line why the lens-space covering T -> X = T/C_m fails the fibre hypotheses of
   Ranicki–Yamasaki Thm. 8.5, and why Problem B(a) takes identity control over X instead.
   Answer: The fibres of T -> X are discrete sets of m points (not path-connected), whereas
   identity control X -> X has point fibres, so for R = Z Mio–Ranicki Thm. 10.1 identifies the
   stable group with H_4(X; L) (though the R = Q version still needs checking).

### What is still open here

For Problem B(a), proving the controlled assembly identification over R = Q on a lens space X
remains open, since Mio–Ranicki Thm. 10.1 and Ranicki–Yamasaki Thm. 8.5 are stated for R = Z
[OPEN]. For Problem B(b), matching D's eventual tail equivalence on G_i-equivariant algebraic
duality packages (conditional on Interface 7.1) to controlled L-theory cobordism over X is
completely open [OPEN].


---

## Area 06. Witt spaces, intersection homology, L-classes of singular spaces

### The one picture

Start with a space that looks like a smooth manifold almost everywhere, except along a thin
singular locus of codimension at least two. Around each singular point, the space looks like a
product of a Euclidean patch with an open cone on a smaller stratified space called the link.
Ordinary homology breaks Poincaré duality here because cycles can pass freely through the singular
cone points. Intersection homology fixes duality by restricting how much a cycle may touch each
singular stratum: in the middle perversity, low-dimensional cycles must stay away from a cone
vertex, while high-dimensional cycles may cone off into it. Whenever every even-dimensional link
has vanishing middle rational intersection homology (the Witt condition), the middle intersection
homology of a 4k-dimensional space carries a nondegenerate symmetric intersection form, a
bordism-invariant signature, and homological L-classes.

![Schematic of the pinched torus, the Witt link test, and Siegel's 4-dimensional Witt bordism](../figures/fig_area06_witt_spaces.png)

Schematic diagram generated by `endgame-geometry/checks/area06_witt_spaces.py`.

### Worked examples

In a stratified n-dimensional pseudomanifold, an i-chain ξ is allowable for a perversity p̄ if
dim(|ξ| ∩ S) ≤ i − k + p̄(k) on every codimension-k stratum S (and the same for ∂ξ). We use the
lower middle perversity m̄(k) = floor((k − 2)/2) and upper middle perversity n̄(k) = floor((k − 1)/2)
([Friedman §2](https://ar5iv.arxiv.org/html/0804.1933)) [CLASSICAL]. On an open cone cL of
dimension n with cone vertex v (codimension n), chains of dimension i can touch v only when
i ≥ n − p̄(n), so I^{p̄}H_i(cL; Q) equals I^{p̄}H_i(L; Q) for i < c and 0 for i ≥ c, where the
cutoff is c = n − 1 − p̄(n). For the suspension ΣL = c_+L ∪ c_-L, Mayer–Vietoris gives
I^{p̄}H_i(ΣL; Q) = I^{p̄}H_i(L; Q) for i < c, 0 for i = c, and I^{p̄}H_{i-1}(L; Q) for i > c
[DERIVED].

#### (a) Pinched torus and suspension of a torus

Picture first: take a 2-torus T² and crush one meridian circle to a single pinch point v. The link
of v is two disjoint circles S¹ ⊔ S¹ (codimension 2, m̄(2) = n̄(2) = 0, cutoff c = 1). In ordinary
homology the pinched torus P is homotopy equivalent to S² ∨ S¹, so H_*(P; Q) = (Q, Q, Q). Although
the Betti numbers (1, 1, 1) are symmetric, Poincaré duality fails because H_1(P; Q) has odd
dimension 1 and cannot carry a nondegenerate skew-symmetric intersection form (the cap product with
[P] kills H¹(P)). In intersection homology, an allowable 1-cycle satisfies
dim(|ξ| ∩ {v}) ≤ 1 − 2 + 0 = −1, so it cannot touch v; the longitude loop through v is forbidden,
while the fundamental 2-cycle is allowed. Every allowable chain lifts uniquely to the normalization
S², giving I^{m̄}H_*(P; Q) = (Q, 0, Q) and restoring duality.

Next take the 3-dimensional suspension ΣT² with two cone points v_± of odd codimension 3 and link
L = T². Here m̄(3) = 0 gives cutoff c_{m̄} = 2, while n̄(3) = 1 gives cutoff c_{n̄} = 1. In ordinary
homology the reduced suspension shifts H̃_*(T²) up by 1, giving (1, 0, 2, 1). The two middle
perversities differ in the same degree on ΣT²; complementary degrees are dual:

| Space | dim | Link L | H_*(X; Q) | I^{m̄}H_*(X; Q) | I^{n̄}H_*(X; Q) | Self-dual (Witt)? |
|---|---|---|---|---|---|---|
| Pinched torus P | 2 | S¹ ⊔ S¹ | (1, 1, 1) | (1, 0, 1) | (1, 0, 1) | Yes (even codim 2) |
| Suspension ΣT² | 3 | T² | (1, 0, 2, 1) | (1, 2, 0, 1) | (1, 0, 2, 1) | No (H_1(T²) = Q² ≠ 0) |

Because I^{m̄}H_*(ΣT²) and I^{n̄}H_*(ΣT²) disagree in degrees 1 and 2, ΣT² is not a Witt space
[COMPUTED: `checks/area06_witt_spaces.py`].

#### (b) Cones and suspensions of CP², CP¹ × CP¹, and a lens space L(p, 1)

At a cone vertex of codimension n = dim(L) + 1, the cutoffs c_{m̄} = ceil(n/2) and
c_{n̄} = floor(n/2) match automatically when n is even, and differ when n = 2r + 1 is odd, where
I^{m̄}H_r(ΣL) = I^{m̄}H_r(L) while I^{n̄}H_r(ΣL) = 0 [DERIVED]. Thus the Witt condition demands
I^{m̄}H_r(L; Q) = 0 for every even-dimensional link L^{2r}
([Siegel p. 7](https://dspace.mit.edu/bitstream/handle/1721.1/91309/07140379-MIT.pdf)) [CLASSICAL].

- Cone c(CP²) and suspension Σ(CP²) (dim 5, odd codim 5): link L = CP² has H_2(CP²; Q) = Q ≠ 0.
  Not Witt. Geometrically, if c(CP²) were an allowable Witt null-bordism of CP², the signature
  σ(CP²) = +1 could not be Witt-bordism invariant.
- Cone c(CP¹ × CP¹) and suspension Σ(S² × S²) (dim 5, odd codim 5): link L = S² × S² has
  H_2(S² × S²; Q) = Q² ≠ 0. Not Witt, even though σ(S² × S²) = 0. The Witt condition requires the
  whole middle homology of the link to vanish, not just its signature. (With a chosen Lagrangian
  span(S² × {pt}) ⊂ H_2, Σ(S² × S²) is a Banagl L-pseudomanifold, which is strictly broader than
  Witt; [Banagl §1](https://ar5iv.arxiv.org/html/1706.03578) [CLASSICAL].)
- Cone cL(p, 1) and suspension ΣL(p, 1) (dim 4, even codim 4): link L = L(p, 1) = S³/C_p has odd
  dimension 3, so codimension 4 is even and the Witt condition holds automatically. Moreover
  H_*(L(p, 1); Q) = H_*(S³; Q) because H_1(L(p, 1); Z) = Z/p is pure torsion, so ΣL(p, 1) is a
  rational homology 4-manifold with I^{m̄}H_*(ΣL(p, 1); Q) = (1, 0, 0, 0, 1)
  [COMPUTED: `checks/area06_witt_spaces.py`].

#### (c) Thom space of the Euler number −p disc bundle over S²

Picture: take the oriented 2-disc bundle D_{-p} → S² of Euler number −p (p ≥ 1). Its boundary is
the lens space L(p, 1). Collapse that boundary to one point v to form the Thom space
T_{-p} = D_{-p} ∪_{L(p,1)} cL(p, 1). It is a closed oriented 4-dimensional pseudomanifold with one
isolated singular point v of codimension 4 and link L(p, 1). Because L(p, 1) is rationally a
3-sphere, T_{-p} is both a Witt space and a rational homology 4-manifold, so ordinary and
intersection homology agree over Q with Betti numbers (1, 0, 1, 0, 1). Inside D_{-p}, the zero
section S² has self-intersection −p. On I^{m̄}H_2(T_{-p}; Q) = Q⟨[S²]⟩, the intersection form is
the 1 × 1 rational form ⟨−p⟩, whose signature is σ(T_{-p}) = −1 for every p ≥ 1
[COMPUTED: `checks/area06_witt_spaces.py`]. For p = 1 this is smooth CP²bar. For p = 2, T_{-2} has
the opposite orientation to the complex weighted projective plane P(1, 1, 2); the latter contracts
the −2 section in F_2 and retains the +2 class [DERIVED].

#### (d) Siegel's theorem and the geometric meaning of the torsion in W(Q)

By Siegel's theorem
([Siegel pp. 9–10](https://dspace.mit.edu/bitstream/handle/1721.1/91309/07140379-MIT.pdf))
[CLASSICAL], the Witt bordism groups of a point are Ω_0^{Witt}(pt) = Z, Ω_q^{Witt}(pt) = 0 for
q ≢ 0 (mod 4), and for every k ≥ 1 the middle intersection form gives an isomorphism
Ω_{4k}^{Witt}(pt) ≅ W(Q). Classically
([Siegel p. 10](https://dspace.mit.edu/bitstream/handle/1721.1/91309/07140379-MIT.pdf) [CLASSICAL];
prime-by-prime decomposition into Z ⊕ Z/2 ⊕ ⊕_{p≡1(4)} (Z/2)² ⊕ ⊕_{p≡3(4)} Z/4
[RECALLED: Milnor–Husemoller]), W(Q) splits as Z ⊕ T, where the free summand Z is detected by the
signature σ and T is a direct sum of cyclic 2-groups of order 2 or 4.

Here is the picture of what the torsion T means. Reversing orientation on T_{-p} gives
T_p = D_p ∪ cL(p, 1) with rational intersection form ⟨+p⟩ and signature +1. Form the disjoint union
X_p = T_p ⊔ (−CP²). X_p has zero signature and its L-class pushes to zero at a point, but the
L-class on X_p itself does not vanish. Its Witt class is nonzero since ⟨p, −1⟩ is anisotropic for
nonsquare p. For p = 5 ≡ 1 (mod 4), two copies 2(⟨5⟩ − ⟨1⟩) = ⟨5, 5, −1, −1⟩ admit the explicit
rational Lagrangian spanned by (1, 0, 2, 1) and (0, 1, 1, −2), so X_5 has order 2 in
Ω_4^{Witt}(pt). For p = 3 ≡ 3 (mod 4), two copies ⟨3, 3, −1, −1⟩ have no nontrivial rational
isotropic vector (mod 3 descent forces 3 to divide all four coordinates), while four copies
4⟨3⟩ − 4⟨1⟩ are hyperbolic via the 4 × 4 orthogonal matrix with entries in {0, ±1} satisfying
A A^T = 3 I_4, so X_3 has order 4 [COMPUTED: `checks/area06_witt_spaces.py`].

#### (e) Quotients M/C_m versus M/Z_p

Let a finite cyclic group C_m act smoothly and preserving orientation on a closed oriented
n-manifold M. Around any point x with stabilizer G_x ≤ C_m, the linear slice theorem gives a
neighborhood R^i × c(S^{n-i-1}/G_x). Because G_x preserves orientation, every fixed-point stratum
has even codimension n − i. The rational homology manifold assertion for a smooth finite quotient
follows by taking invariants in local rational homology, since transfer (1/|G_x|) Σ g_* identifies
H_*(S^{n-i-1}/G_x; Q) with H_*(S^{n-i-1}; Q)^{G_x} = H_*(S^{n-i-1}; Q) [DERIVED]. Banagl Thms
1.1–1.2 ([Banagl Thms 1.1–1.2](https://ar5iv.arxiv.org/html/1706.03578)) [CLASSICAL] concern finite
unbranched stratified topological coverings of closed Whitney-stratified L-pseudomanifolds, with
compatible orientations for the transfer; when C_m acts freely, they give p_* L_*(M) = m · L_*(M/C_m)
and σ(M) = m · σ(M/C_m). By contrast, a hypothetical free action of Z_p on M has quotient M/Z_p
with no manifold stratum and no known stratification (it is nowhere locally contractible with
integral cohomological dimension n + 2; see `open-problems/ONE_SECTOR_BORDISM.md` §8 item 3)
[CLASSICAL: Yang 1960, cited in `sources/milnor_stasheff_digest.md`], so no Witt-space model of
M/Z_p is available here.

### The theorem behind the picture

- **Siegel's Witt bordism theorem**
  ([Siegel pp. 7–10](https://dspace.mit.edu/bitstream/handle/1721.1/91309/07140379-MIT.pdf), OPENED):
  A compact oriented PL pseudomanifold X is a Witt space if I^{m̄}H_k(L; Q) = 0 for every link L of
  an odd-codimension (2k + 1) stratum. Every Witt space X^{4k} has a self-dual middle intersection
  homology I^{m̄}H_{2k}(X; Q) defining a Witt bordism invariant w(X) ∈ W(Q), and
  w : Ω_{4k}^{Witt}(pt) → W(Q) is an isomorphism for k ≥ 1, with Ω_q^{Witt}(pt) = 0 for
  q ≢ 0 (mod 4) [CLASSICAL].
- **Homological L-classes and finite-cover multiplicativity**
  ([Banagl–Cappell–Shaneson §2 pp. 594–595](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bacash.pdf),
  OPENED; [Banagl Thms 1.1–1.2](https://ar5iv.arxiv.org/html/1706.03578), OPENED): A Witt space X
  has homological L-classes L_k(X) ∈ H_k(X, ∂X; Q) defined by taking signatures of transverse
  preimages σ(f̃^{-1}(q)) of maps to spheres. Banagl Thms 1.1–1.2 concern finite unbranched
  stratified topological coverings p : X' → X of closed Whitney-stratified L-pseudomanifolds (with
  compatible orientations for the transfer), giving p_* L_*(X') = d · L_*(X) and
  p_! L_*(X) = L_*(X'); in degree 0, σ(X') = d · σ(X) [CLASSICAL].
- **Sheaf Witt groups and twisted signatures** ([Woolf §1](https://ar5iv.arxiv.org/html/math/0510196),
  OPENED; [Banagl–Cappell–Shaneson](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bacash.pdf)
  Introduction pp. 589–590 OPENED, body pp. 598, 604, 610, 614 RECALLED): On a finite polyhedron K,
  the constructible Witt groups W^c_*(K; Q) of Verdier self-dual sheaves agree with Ranicki's
  symmetric L-homology H_*(K; L^·(Q)) and with the 4-periodic colimit of Siegel's Witt bordism
  Ω_*^{Witt}(K). For a closed oriented Whitney-stratified normal Witt space X^{4k}, a
  finite-holonomy unitary line defined over all X gives a strongly transverse real Poincaré system
  by taking the real part of its metric (BCS Def. 1 p. 598, Prop. 3 p. 604). Its real rank is two
  and its rational characteristic character is 2 since it trivializes on a finite cover with
  injective rational pullback. BCS Thm 1 p. 610 therefore gives 2σ(X; L_χ) = 2σ(X); Thm 3 is on
  p. 614 [CLASSICAL / RECALLED as noted].

### Where it touches the endgame

- **Finite quotients and twisted sectors:** By Siegel's theorem and the reduced Atiyah–Hirzebruch
  spectral sequence (splitting off the point), Ω̃_4^{Witt}(BC_m) = 0, so Ω_4^{Witt}(BC_m) = W(Q)
  (`open-problems/ONE_SECTOR_BORDISM.md` §8 item 3) [DERIVED]. For a closed oriented
  Whitney-stratified normal Witt space X^{4k} with a finite-holonomy unitary line L_χ defined over
  all X, BCS Thm 1 p. 610 gives 2σ(X; L_χ) = 2σ(X), hence σ(X; L_χ) = σ(X) (this is not automatic
  for a local system defined only on the top stratum, nor for arbitrary non-normal Witt spaces)
  [DERIVED].
- **Why it does not reach O or D directly:** Woolf's comparison is for constructible complexes and
  periodicized Witt bordism. O's proper images need not be constructible, so it supplies no
  immediate representatives. On D's side (conditional on D's Interface 7.1), the rational assembly
  comparison in Problem B(a) remains to be checked and D's tail comparison in B(b) is separate
  (`open-problems/ONE_SECTOR_BORDISM.md` §5.2) [DERIVED].
- **Where Problem B′ sits, and what Witt bordism does not see:** Problem B′ of
  `ONE_SECTOR_BORDISM.md` (§5.3) asks for a direct cut-and-paste proof that the total equivariant
  Maslov defect around codimension-2 corners of a sheeted decomposition is regular, without bordism
  and without the index theorem. Witt bordism permits collared boundaries. The global bordism
  computation bypasses rather than proves the direct cancellation of corner terms required by B′
  [DERIVED].

### Three things to try next

1. Compute I^{m̄}H_*(Σ(S¹ × S²); Q) and I^{n̄}H_*(Σ(S¹ × S²); Q) by hand using the suspension
   formula, and decide whether Σ(S¹ × S²) is a Witt space.
   Answer: dim = 4 (even codim 4), cutoff c_{m̄} = c_{n̄} = 2, so
   I^{m̄}H_* = I^{n̄}H_* = (1, 1, 0, 1, 1); it is a Witt space.
2. Check whether T_7 ⊔ (−CP²) has order 2 or order 4 in Ω_4^{Witt}(pt) ≅ W(Q) by testing
   7(x² + y²) = z² + w² modulo 7.
   Answer: order 4 (since 7 ≡ 3 mod 4, −1 is a non-square mod 7, so z² + w² ≡ 0 mod 7 forces
   7 | z, w and 2(⟨7⟩ − ⟨1⟩) is anisotropic over Q).
3. For a smooth closed oriented 4-manifold M with a non-free orientation-preserving involution τ
   having k isolated fixed points, find the link of each singular point in M/⟨τ⟩ and decide whether
   M/⟨τ⟩ is a Witt space.
   Answer: each link is S³/C_2 = RP³ = L(2, 1), which is rationally S³, so M/⟨τ⟩ is a Witt rational
   homology 4-manifold (note: Banagl Thm 1.1 requires an unbranched covering, so
   σ(M) ≠ 2σ(M/⟨τ⟩) in general when fixed points exist).

### What is still open here

No construction here realizes O's sectors by geometric cycles (Problem A of
`ONE_SECTOR_BORDISM.md`) [OPEN]. Likewise, translating the Witt-bordism equality of twisted
signatures into a direct corner-by-corner Maslov cancellation without bordism (Problem B′) remains
open [OPEN].


---

## Area 07. L²-signatures and approximation: what survives division by the sheet count?

### The one picture

[COMPUTED] The circles are exact plots of the eigenvalues of a cyclic shift, coloured by the signs of a second operator.
Walk around the right-hand third in blue, then the remaining two thirds in orange.
[DERIVED below] The roots fill both arcs evenly, but the signed average tends to \(1/3-2/3=-1/3\).
The green line belongs to a different example, a closed unbranched manifold cover: its signature per sheet is **already one** at every plotted level.
The segments in the lower plot join discrete samples, not intermediate covers.

![Cyclic spectra and signature per sheet](../figures/fig_area07_l2_signatures.png)

### Worked examples

#### A cut that uncovers one projective plane per sheet

Start with \(B=(T^2\times S^2)\#\mathbb{CP}^2\).
Cut the first circle of the torus at a point away from the summing ball.
Lay \(m\) copies of the cut product end to end, then close the long circle.
Each copy has its own punctured projective plane. Translation by one length permutes them.
The resulting connected unbranched cover is
\[
X_m=(T^2\times S^2)\ \#\ m\,\mathbb{CP}^2.
\]
Why not \(m\) copies of the torus block? The longer circle is **one** circle.

Write \(a,b\) for the two factor surfaces, chosen away from the balls, and \(e_j\) for the lines in the projective planes.
The product cell structure has just the two degree-two generators, with zero cellular boundary.
Parallel factor surfaces miss each other; the two different factors meet once.
The projective coordinate filtration gives one two-cell and no odd cells, and two lines meet positively once.
Removing balls and summing along 3-spheres adds the middle groups directly, since \(H_1(S^3)=H_2(S^3)=0\).
The representatives on different sides are disjoint. Thus the form is
\[
\begin{pmatrix}0&1\\1&0\end{pmatrix}\oplus I_m.
\]
The first block has eigenvalues \(1,-1\). The generator of the cover acts trivially on its two classes: translates are homologous in the product block.
The \(e_j\) are cyclically permuted. Each Fourier combination \(\sum_j e^{-2\pi i sj/m} e_j\) has eigenvalue \(e^{2\pi i s/m}\) and positive square for the Hermitian extension.
The two trivial lines of opposite sign cancel. Each character has signed weight one.

| Sheets | Positive directions | Negative directions | Signature | Per sheet |
|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 | 1 |
| 4 | 5 | 1 | 4 | 1 |
| 16 | 17 | 1 | 16 | 1 |

[DERIVED] This is the translating example in [the finite character checks](../checks/gsign_examples.py).
Here the number that stays one is not the total. At depth \(k\) with \(m=p^k\) it is the total divided by \(p^k\).

#### A band matrix: count the points between two rays

Let \(S e_j=e_{j+1}\) on cyclic indices modulo \(m\). Apply the same rule at every position:
\[
A_m=S+S^{-1}-I,\qquad (A_m x)_j=x_{j-1}+x_{j+1}-x_j.
\]
Use exactly the Fourier combinations above. The shift still gives every root once.
But the new form has eigenvalue \(2\cos(2\pi j/m)-1\).
It is positive when \(\min(j,m-j)<m/6\), zero at equality, negative outside.
Count the root at one, then the positive roots in conjugate pairs:
\[
n_+=1+2\left\lfloor\frac{m-1}{6}\right\rfloor,\quad
n_0=2\,{\bf1}_{6\mid m},\quad
\sigma_m=2n_++n_0-m.
\]
For \(m=8\) take the indices \(0,1,7\). The answer is \(3-5=-2\).
At \(m=6\), the two boundary roots must not be counted with either sign.

| Period \(m\) | Positive | Negative | Zero | \(\sigma_m\) | \(\sigma_m/m\) |
|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 3 | 0 | −2 | −1/2 |
| 6 | 1 | 3 | 2 | −2 | −1/3 |
| 8 | 3 | 5 | 0 | −2 | −1/4 |
| 16 | 5 | 11 | 0 | −6 | −3/8 |
| 32 | 11 | 21 | 0 | −10 | −5/16 |
| 64 | 21 | 43 | 0 | −22 | −11/32 |

Divide the formula by \(m\). The floor contributes \(1/6\) in the limit and the zero directions contribute nothing.
This gives **\(-1/3\)** for the limiting signature per period position.
More precisely, testing against any continuous function \(f\) on the circle gives the Riemann sums
\[
\frac1m\sum_{j=0}^{m-1}f(e^{2\pi i j/m})\,\operatorname{sign}(2\cos(2\pi j/m)-1)
\longrightarrow\int_0^1 f(e^{2\pi it})\,\operatorname{sign}(2\cos(2\pi t)-1)\,dt .
\]
There are only two possible jumps. Omit short intervals about them, use uniform continuity elsewhere, then shrink the intervals.
This is convergence of signed distributions, not pointwise agreement of all finite weights.

#### One trace upstairs, taken at a single position

On the infinite integer line apply \(A=S+S^{-1}-I\) to square-summable sequences.
The deck trace of a translation-invariant projection \(P\) here means \(\langle P e_0,e_0\rangle\).
For the finite cycle every diagonal entry agrees by translation, so this same expression is \(\operatorname{rank}(P)/m\).

[DERIVED] To see the infinite computation without counting infinitely many eigenvectors, send \(e_j\) to \(e^{2\pi i jt}\).
Integration of exponentials preserves inner products of finite sums, so completion identifies the sequence space with their closed span.
The operator becomes multiplication by \(2\cos(2\pi t)-1\).
The positive and negative projections multiply by the indicators of its two sign regions.
Here is a direct check that such multiplications preserve the closed span.
Convolve an arc indicator with \(K_n(t)=|\sum_{j=0}^{n-1} e^{2\pi ijt}|^2/n\).
The result is a trigonometric polynomial between zero and one: \(K_n\ge0\) and its integral is one by orthogonality.
Outside any neighbourhood of \(0\bmod1\), the geometric sum gives \(K_n\le1/(n\sin^2\pi t)\).
Thus the convolutions approach the indicator uniformly away from the two endpoints, hence in mean square by making the excluded arcs small.
Their products with any fixed trigonometric polynomial converge there in mean square as well; extend by the norm bound one.
These orthogonal projections separate the two signs, and \(e_0\) is the constant one.
The two traces are the arc lengths \(1/3,2/3\). Subtraction gives **\(-1/3\)** again.

[DERIVED] This is an operator calculation in the spirit of approximation, not an assertion that the band matrix is a manifold intersection form.
In particular the inverse multiplier is unbounded at the two rays. No chain duality has been exhibited.

#### What a branch curve costs

Map \(\mathbb{CP}^1\times\mathbb{CP}^1\) to the projective plane of quadratic binary forms by multiplying the two linear factors.
Factorization gives precisely two ordered preimages away from a repeated root, and just one there.
In local affine coordinates \(z,w\), use the sum and squared difference as quotient coordinates.
In those coordinates the transverse map is \(v\mapsto v^2\); the diagonal is fixed by interchanging factors.
This is a branched double cover, not the cover in the first example.

The upstairs block is again \(\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
Interchange fixes \(a+b\) of square two and negates \(a-b\) of square minus two.
So the two signed weights are \(1,-1\) rather than \(1,1\).
The degree-one base has signature \(1\); upstairs the signature per generic sheet is **\(0/2=0\)**.

[COMPUTED] [The script](../checks/area07_l2_signatures.py) checks the middle forms, eigenvalue counts through period 256 and the two eigenspaces of the interchange.
It uses exact integer tests for the signs of the sampled symbol and checks them against numerical diagonalization.

    python3 -B endgame-geometry/checks/area07_l2_signatures.py

### The theorem behind the picture

[CLASSICAL, OPENED] [Lück–Schick, Various L²-signatures, Theorem 0.2, p. 2](https://arxiv.org/pdf/math/0209161).
For a normal cover of a closed connected oriented topological \(4n\)-manifold, the \(L^2\)-signature upstairs equals the ordinary signature of the base.
For a finite unbranched normal cover the group trace divides the ordinary trace by the sheet count, so this gives exact multiplicativity.
The smooth index ancestor is [Atiyah, §1, (1.1)–(1.3), pp. 44–45, OPENED](https://www.numdam.org/article/AST_1976__32-33__43_0.pdf).

[CLASSICAL, OPENED] [Lück–Schick, Approximating L²-signatures, Theorem 0.1 and definitions, pp. 1–3](https://arxiv.org/pdf/math/0110328).
Fix a finite rational \(4n\)-dimensional Poincaré CW pair with connected base, a normal \(\Gamma\)-cover, and nested finite-index normal subgroups \(\Gamma_i\) with trivial intersection.
For the induced covers the signatures divided by \([\Gamma:\Gamma_i]\) converge to the \(L^2\)-signature of that cover.
The pair condition includes a cap-product chain equivalence over the rational group ring on the universal cover.
The limiting signature means the von Neumann dimension of the positive part minus that of the negative part.
The authors distinguish this conclusion from finite multiplicativity for general pairs on p. 3.

### Where it touches the endgame

[DERIVED] In [the one-sector note, §§6–7](../open-problems/ONE_SECTOR_BORDISM.md), the solenoidal test asks which unit is fixed.
Example one really does have a discrete covering group \(\Gamma=\mathbb Z\): leave the cut copies strung out on the whole line.
Taking \(p^i\mathbb Z\) gives the finite levels, and their intersection is zero.
The compatible residues form \(\mathbb Z_p\), but the inverse limit is not that discrete cover:
its fibre has the inverse-limit topology, where fixing any finite number of digits leaves more digits free.
An ordinary covering fibre is discrete because an evenly covered neighbourhood isolates each lift.

[DERIVED] A wild quotient is not excluded just by the word “non-manifold”. The approximation theorem admits appropriate Poincaré pairs.
One must supply a fixed finite pair with the specified duality, a discrete normal cover giving those stages, and a comparison with the actual signatures of interest.
The profinite notation alone supplies none of these identifications.
Even granting convergence, totals \(1\) and \(0\) both tend to zero after division by \(p^i\).
They behave oppositely modulo \(p\). Thus a limiting average cannot replace the exact equal-parts test.

### Three things to try next

1. Take period 12 at the two rays. Answer: \(3\) positive, \(7\) negative, \(2\) zero; signature \(-4\).
2. Keep only periods \(3^i,\ i\ge1\). Answer: \(m=6r+3\) gives \(2r+1\) positive, no zeros and average \(-1/3\) exactly despite unequal weights.
3. Add one positive trivial line at every level. Answer: each total increases by one, the limit changes by zero and the residue changes by one modulo \(p\).

### What is still open here

[OPEN] Can a geometric representative in the one-sector problem retain the finite character comparison before normalization?
Neither the limiting calculation nor an honest tower with growing total constructs such a cycle.


---

## Area 08. Orbit spaces of p-adic actions and dimension theory

Labels: [CLASSICAL] standard, source opened this session; [RECALLED] standard, not opened; [COMPUTED] by
`checks/area08_padic_orbit_spaces.py`; [DERIVED] argument written here; [HEURISTIC]; [OPEN]; [KILLED].
Short names. BRW = [Bredon–Raymond–Williams 1961](https://www.ams.org/journals/tran/1961-099-03/S0002-9947-1961-0142682-8/S0002-9947-1961-0142682-8.pdf).
Ray = [Raymond 1961](https://www.ams.org/journals/proc/1961-012-01/S0002-9939-1961-0141730-4/S0002-9939-1961-0141730-4.pdf).
P2 = [Pardon, dimension two](https://arxiv.org/abs/1811.08748). P3 = [Pardon, dimension three](https://arxiv.org/abs/1112.2324).
Dr = [Dranishnikov](https://arxiv.org/abs/1504.07277). Lev = [Levin](https://arxiv.org/abs/1910.01476).
Bil = [Biller 2003](https://www.ams.org/journals/tran/2003-355-01/S0002-9947-02-03123-9/S0002-9947-02-03123-9.pdf).
D = [Dabrowski, expanded manuscript](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf),
O = [OpenAI preprint](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf),
as listed in `open-problems/ONE_SECTOR_BORDISM.md`. Statements about D depend on its Interface 7.1.
Nothing here proves or suggests a proof of Hilbert–Smith.

### The one picture

![Orbit spaces of p-adic actions](../figures/fig_area08_padic_orbit_spaces.png)

Panel A is the honest model. It shows a tower of circles, each wrapping three times around the one below it,
with a single fibre drawn in orange. The fibre has 1, 3, 9, 27 points and becomes the Cantor set Z_3 in the
limit. The limit is the solenoid. Panel B shows what a hypothetical free Z_p action on an n-manifold M would
give: finite quotients M/K_i that cover one another with p sheets, going down to the orbit space M/Z_p. Here
M → M/K_i is not a cover; its fibres are Cantor sets. Every space below M in the tower has rational dimension n and
integral dimension n + 2 (free action; Raymond Thm 2, BRW Thm 3). Panel C shows where the two extra dimensions live: in the Prüfer group
Z[1/p]/Z = H²(BZ_p), the only cohomology of BZ_p above degree 0. Panel A is exact in its fibre counts and
schematic in its circles. Panels B and C are schematic. Compare `figures/fig_prufer_tower.png`. That figure
tracks signed totals on roots of unity. This one tracks the spaces that carry those roots.

### Worked examples

#### (a) The solenoid, by hand

Picture first. Σ_p = lim (S¹ ← S¹ ← S¹ ← …), every map z ↦ z^p. A point of Σ_p is a sequence of points,
each a p-th root of the one below. Over one point of the bottom circle there are p^i choices at stage i, so
the fibre is lim Z/p^i = Z_p (panel A).

1. Čech H¹. Čech cohomology turns inverse limits into direct limits. H¹(S¹) = Z, and z ↦ z^p induces
   multiplication by p. So Ȟ¹(Σ_p) = colim (Z →p Z →p …). Send a at stage j to a/p^j. The maps are
   compatible, since a/p^j = pa/p^{j+1}, and every element of Z[1/p] is hit. So Ȟ¹(Σ_p) = Z[1/p].
   [COMPUTED for p = 2, 3, 5]
2. Singular H₁. Each path component of Σ_p is a one-to-one image of the line, and singular H₁(Σ_p) = 0.
   [RECALLED] So Čech sees a "circle-like" class that no loop carries.
3. Z_p acts freely on Σ_p. Σ_p is a compact group containing Z_p as a closed subgroup, with Σ_p/Z_p = S¹
   [CLASSICAL: BRW §2, p. 491]. Translation is free. The orbit space is the bottom circle: dimension 1 upstairs,
   dimension 1 downstairs.
4. The honest non-manifold model. Let N be any closed n−1-manifold and act on Σ_p × N through the first factor.
   The orbit space is S¹ × N, an n-manifold. Upstairs has covering dimension n. There is no jump [DERIVED].
   Yang's +2 needs a generalised manifold upstairs, and Σ_p × N is not one: it is not locally connected.

| space | dim upstairs | orbit space | dim_Z of orbit space |
|---|---|---|---|
| Σ_p, free Z_p | 1 | S¹ | 1 |
| Σ_p × N, free Z_p | n | S¹ × N | n |
| n-manifold, effective Z_p (hypothetical) | n | M/Z_p | n + 2 (BRW Thm 3) |

#### (b) H^•(BZ_p; Z) as a direct limit, by hand

BRW compute H^•(BZ_p) as a direct limit over lens spaces L_j = S^{2N+1}/(Z/p^j) [CLASSICAL: BRW §1,
pp. 489–491]. BRW use finite-dimensional approximations in a fixed cohomological range, increasing N as
needed; a fixed inverse limit of finite-dimensional lenses is not the full classifying space. The ingredients:

1. Lens space. Cellular cochains of L^{2N+1}(m) have one generator per degree. The differentials alternate
   0 and m. So H^{2r} = Z/m for 1 ≤ r ≤ N, the odd groups below the top vanish, and H^{2N+1} = Z.
   [COMPUTED for m = 3, 9, 27, N = 3]
2. Bonding maps. The generator v of H^{2r}(L_j) = Z/p^j goes to p^r times the generator at stage j+1
   [CLASSICAL: BRW p. 491, "f*(v_{j,r+1}) = p^{r+1} v_{j+1,r+1}"].
3. Degree 2 (r = 1). Z/p → Z/p² → Z/p³ → …, each map 1 ↦ p. This is injective, and a at stage j ↦ a/p^j mod 1
   gives the limit Z[1/p]/Z. [COMPUTED]
4. Degree 4 (r = 2). Each step multiplies by p². After s steps the generator of Z/p^j becomes p^{2s} in
   Z/p^{j+s}. That is zero as soon as 2s ≥ j + s, that is s ≥ j. Every class dies, and H⁴(BZ_p) = 0. The same
   holds in degree 2r for every r ≥ 2. [COMPUTED: the generator of Z/p^j dies after exactly j steps]

| degree | 0 | 1 | 2 | 3 | 4 | ≥ 5 |
|---|---|---|---|---|---|---|
| H^r(BZ_p; Z) | Z | 0 | Z[1/p]/Z | 0 | 0 | 0 |

This is BRW Theorem 1, p. 491. The same page gives the field cases: over a field of characteristic ≠ p,
H^r(BZ_p) = 0 for r > 0. In characteristic p it is the field in degrees 0 and 1.

The universal class and the caveat. H²(BZ_p) = Z[1/p]/Z is the character group of Z_p, the Prüfer group
μ_{p^∞} [CLASSICAL: BRW p. 491, remark after Thm 1]. Choose the degree-two generator as the integral Bockstein of the universal C_{p^i} cover class,
corresponding to 1/p^i. For a free action on X, the quotient X/K_i → X/Z_p is a C_{p^i} cover with class
[c_i] ∈ H¹(X/Z_p; Z/p^i). Pulling back along the finite-cover classifying map gives β[c_i] by naturality
[DERIVED]. No locally trivial Z_p-bundle need be assumed. The pullback has order dividing p^i, and it can be
smaller.
Smallest case: X = Σ_p, with X/Z_p = S¹ and H²(S¹) = 0. Every 1/p^i pulls back to zero, even though the
covers S¹ → S¹ are all nontrivial [DERIVED]. Also u² = 0 in H⁴(BZ_p) = 0, so no power of the class survives.
No class persists down the tower from this source alone. In the manifold case, what survives is a top-degree
statement (Theorem B below), not a pulled-back class.

#### (c) The Borel picture: why "fibre BZ_p" gives n + 2

The Borel construction gives two maps out of M_G = M ×_G EG: one to M/G and one to BG [CLASSICAL: Dr §2.2,
pp. 4–5]. When the action is free, the fibre of M_G → M/G over an orbit is EG, which is acyclic in the range
used. So M_G → M/G is a Vietoris map and H^•_c(M/G) = H^•_c(M_G) in that range [CLASSICAL: BRW Remark 3.2,
p. 495]. Now look at the other map, M_G → BG, whose fibre is M.

The sheaf of fibre cohomology need not be constant, because Z_p can act on H^•(M). BRW repair this by
suspension. They replace M by M' = M ×_G Σ_p, an (n+1)-dimensional generalised manifold with M'/G = M/G × S¹
[CLASSICAL: BRW Prop. 2.1, p. 492]. Now G extends to the connected group Σ_p, so it acts trivially on
H^•(M') [CLASSICAL: BRW Lemma 2.2, p. 492]. The E₂ page is H^s(BG; H^t_c(M')), with constant
coefficients A = H^t_c(M'). For constant coefficients A the possible columns are 0,1,2: H¹(BG;A)=Tor(Z[1/p]/Z,A)
may be nonzero. Rows run over t ≤ n + 1. So everything above total degree n + 3 vanishes. That gives n + 3 for
M/G × S¹, hence n + 2 for M/G.

| | s = 0 | s = 1 | s = 2 | s ≥ 3 |
|---|---|---|---|---|
| t = n+1 | H^{n+1}_c(M') = Z (orientable case) | Tor(Z[1/p]/Z, Z) = 0 | H²(BG; Z) = Z[1/p]/Z, the corner | 0 |
| t ≤ n | H^t_c(M') | Tor(Z[1/p]/Z, H^t_c) | H²(BG; H^t_c) | 0 |

[COMPUTED: the support s ∈ {0,1,2}, t ≤ n+1, and the top total degree n + 3, for n = 2, 3, 4, 7]. Compare a
finite group, where B(Z/p^i) has cohomology in every even degree and the differentials cancel it back down
to n. The corner (2,n+1) survives since any incoming differential starts above the top row and any outgoing
one ends beyond column 2. Its image in the cohomology of M/G is the content of BRW Lemma 4.2 (p. 497):
H^{n+3}_c(M'/G)/K ≅ Z[1/p]/Z for some p-primary torsion subgroup K. In the free case BRW's remark on p. 496
gives H^{m+2}_c(M'/G) ≅ H^{m+2}_c(M'_G) ≅ Z[1/p]/Z with m = n + 1, with no quotient by K. The bound is the easy part; identifying the corner with orbit-space
cohomology is the hard part.

#### (d) The finite quotients do cover each other

Let Z_p act freely on M and K_i = p^iZ_p. If h K_i fixes the point K_i x, then hx = kx for some k ∈ K_i.
By freeness h = k. So the finite group Z_p/K_i acts freely on the Hausdorff space M/K_i, and
M/K_i → M/Z_p is a regular p^i-sheeted covering [DERIVED]. The map that is not a cover is M → M/K_i, whose
fibres are copies of K_i, a Cantor set (panel B). Each M/K_i is again the orbit space of a free action of
K_i ≅ Z_p, so it has dim_Z = n + 2 by Theorem B.

### The theorem behind the picture

Theorem A [CLASSICAL: BRW Thm 1, p. 491]. H^•(BZ_p; Z) is Z in degree 0, Z[1/p]/Z in degree 2, and 0
otherwise. For the solenoid group, H^•(BΣ_p; Z) is Z[1/p] in each positive even degree.

Theorem B (Yang; proof in BRW) [CLASSICAL: BRW Thm 3, p. 497; Yang's own paper RECALLED, not opened]. Let Z_p
act effectively on an n-dimensional generalised manifold M over Z. Then dim_Z M/Z_p = n + 2. If M is
connected and orientable and the action preserves orientation, then H_c^{n+2}(M/G)/K ≅ Z[1/p]/Z for SOME
p-primary torsion subgroup K (not the quotient by all p-torsion). In the free case use the BRW p. 496 remark (example (c)).
BRW credit Yang for priority (p. 489). BRW Thms 2–3 were read from extracted text and their proofs, not from
page images; the extracted text garbles ≤ and =, and I read Thm 2 as upper bounds and Thm 3 as equality,
which agrees with Dr p. 1.

Field coefficients [CLASSICAL: BRW remarks after Thms 2 and 3, pp. 495, 497; Ray Thms 1(ii) and 2,
pp. 3–4]:
- dim_L M/Z_p = n over a field L of characteristic ≠ p.
- Ray Thm 1(ii) assumes M connected and orientable over L, char L≠p, and trivial top compact-support action;
  then M/Z_p is an orientable generalised n-manifold over L.
- Ray Thm 2 assumes a connected integral generalized manifold and a free action; then M/Z_p is a generalised
  n-manifold over fields of characteristic ≠ p and a generalised (n+1)-manifold over fields of
  characteristic p (Ray p. 4).
- The rational transfer is H^•(M/G; L) ≅ H^•(M; L)^G (BRW Lemma 5.1, p. 497).

Bil Thm 4.4 states the characteristic-0 version for any second-countable totally disconnected compact group.
I opened Bil pp. 407–416, which include Prop. 1.1 (cohomological dimension = covering dimension for coset
spaces) and Remark 1.3(a) (the solenoid as (R × Z_p)/⟨(1,1)⟩). Thm 4.4 itself I take from
`sources/controlled_lit_digest.md` [RECALLED here].

What the extra dimensions cannot do. Every (n+2)-compactum X with n ≥ 2 and dim_{Z[1/p]} X ≤ n is the orbit
space of a Z_p action on an n-dimensional compactum [CLASSICAL: Lev Thm 1.1, p. 2]. Levin's theorem supplies
the +2 jump under a localized dimension hypothesis; it does not assert rational cohomology-manifold
structure. Raymond–Williams gave the
first such examples (cited in Lev, p. 1, and P2, p. 4) [RECALLED]. So the +2 jump is not contradictory on its
own. Covering dimension of M/Z_p is n + 2 or ∞ (Alexandroff) [CLASSICAL: Dr §1, p. 1]. Raymond's closing
remark (Ray p. 5) is the honest motivation. He knew no space that is an n-manifold over some field but has a
different dimension over another coefficient domain, and he expected that constructing one for n = 3 "might
lead to the long sought for action".

### Where it touches the endgame

1. The spaces D works on. D supplies a free residual C_p on Z₊/H′, not a free H-action on a manifold Z₊
   (D §§8.3–5, pp. 23–24, via `sources/endgame_digest.md`). Neither the rational manifold conclusion nor the
   +2 dimension follows for that patch. The theorems of this area do not supply duality there, which is
   consistent with D's use of controlled chains and Interface 7.1 [HEURISTIC reading; D conditional on
   Interface 7.1].
2. The characters both manuscripts sum over. The roots of unity μ_{p^∞} indexing the sectors in D and O are
   exactly H²(BZ_p) = Z[1/p]/Z (Theorem A). Panel C is the cohomological face of the Prüfer circle in
   `fig_prufer_tower.png` [DERIVED identification].
3. Unit against equal parts. Under the hypotheses of Ray Thm 1(ii) or Thm 2, Raymond's theorem makes the
   orbit spaces generalised n-manifolds over fields of characteristic ≠ p, and in compatible rational
   orientations the covering M/K_i → M/Z_p has degree p^i. But p is a unit in Q, so this gives no
   divisibility (Loop 13, item 13). So the unit must come from an integral object upstairs. O uses the
   degree-one composite a∘q∘c on the sphere, not a degree assigned to the quotient (no CP²). In D it is the
   orientation-corrected scalar class, conditional on Interface 7.1.
4. Why the averaging proof of Newman does not extend. Pardon's proof for Z/p (P2, p. 3) averages,
   A(x) = (1/p) Σ g x. The average has degree 1 over 0, and it factors through the p-fold cover
   V → V/(Z/p) of manifolds near a free point, so p divides the degree. For small displacement the Haar
   average has degree one on the isolated test upstairs. For a free H-action it factors through M → M/K_i,
   with Cantor fibres, then the regular p^i-sheeted cover M/K_i → M/H (example (d)). No integral degree-one
   test on M/K_i follows, and in compatible rational orientations the covering degree p^i is a unit [DERIVED;
   matches the corrected Stage 10 of `LEARNING_PATH.md`]. Pardon notes the temptation to adapt this proof
   (P2, p. 3) [CLASSICAL].
5. What low dimensions add. In dimension 2, Pardon fills the complementary holes to get a punctured disk Q;
   after correcting near its outer boundary, the maps yield a nontrivial finite image in
   π₀ Homeo(Q,∂D)=B_n. Braid groups are torsion-free, a contradiction (P2, pp. 4–6) [CLASSICAL]. In
   dimension 3, least-area incompressible surfaces form a lattice, so a fixed isotopy class [F] exists (P3 Lemmas 2.19,
   4.10, pp. 8–9, 17). Then Nielsen realisation bounds the invariant intersection form mod p by rank 2,
   against a fixed rank 4 (P3 Lemmas 4.14, 5.1, pp. 18–20) [CLASSICAL]. Both arguments replace orbit-space
   dimension by a torsion-free or rigid mapping class group, which is unavailable for n ≥ 4.

What the area does not give: any contradiction. The +2 jump and the Prüfer degree-two class occur for
Levin's compacta, which are not manifolds.

### Three things to try next

1. Write the E₂ page for a free Z/p^i on S^{2N+1}, the stage-i lens tower, and find the differential that
   kills H^{2r}(BZ/p^i) above degree 2N+1. Answer: d_{2N+2} goes from row 2N+1 to row 0. It is multiplication by
   u^{N+1}, an isomorphism Z/p^i → Z/p^i in positive degrees, so it kills everything above total degree 2N+1.
   For Z_p the corner (2,n+1) survives since any incoming differential starts above the top row and any
   outgoing one ends beyond column 2.
2. Show that Σ_p × [0,1] with Z_p acting on the first factor is not locally connected, so Yang's theorem does
   not apply. Answer: Σ_p is locally (Cantor set) × (open interval), so small
   neighbourhoods are disconnected [DERIVED from panel A].
3. For X = Σ_p × S², compute the pullback of 1/p to H²(X/Z_p) = H²(S¹ × S²) = Z. Answer: zero. The
   p-sheeted cover is pulled back from S¹, and H²(S¹) = 0, so it maps to zero in H²(S¹ × S²).

### What is still open here

It is open whether the orbit space of a free Z_p action on a manifold can have finite covering dimension;
Dranishnikov reduces the weak conjecture with this hypothesis to two named problems (Dr Thms 1.3–1.4, p. 3).
No known invariant turns the Prüfer top class into an integral unit against equal parts [OPEN].
