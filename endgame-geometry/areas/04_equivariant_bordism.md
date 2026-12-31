# Area 04. Equivariant bordism: one handle, three projective planes

## The one picture

[DERIVED] Start with the black circle on the left: travelling once around the circle downstairs moves you to the next sheet upstairs.
The three green disks mark copies of the complex projective plane attached to a single connected cover.
In the middle a five-dimensional bordism fills in the handle and leaves three separate planes, still permuted by the group.
The green bars count one positive line for each character; the orange numbers are traces, not weights.
This is a schematic film of the first calculation below, not a drawing of a deformation through homeomorphic spaces.

![The connected three-sheet cover becomes three permuted projective planes. The quotient changes by bordism.](../figures/fig_area04_equivariant_bordism.png)

## Worked examples

### The film you can build by hand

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

### Why the same final picture works for every free action in dimension four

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

### Where the torsion went: the circle and the three-dimensional lens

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

### Count the bars without the index theorem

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

### A fixed point that cannot be erased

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

## The theorem behind the picture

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

## Where it touches the endgame

[DERIVED] In the [one-sector note, §§3 and 5.1](../open-problems/ONE_SECTOR_BORDISM.md), the film above supplies Proposition 3 in dimension four and the bar calculation gives Proposition 2.
For Proposition 1, diagonalize the local system of functions on the \(m\) sheets. The character vector has squared norm \(m\), so its pushdown pairing differs by a positive factor, not a signature factor.
To compare two twists use the film with one line bundle and return with the other. Glue the flat bundles over the common trivial end.
An undecorated cylinder forgets exactly the holonomy being compared.

[KILLED] **Taking one \(m\)-th of the film.** A single outgoing plane is a manifold, but the generator sends it to another plane.
In free bordism the upstairs signature map has image \(m\mathbb Z\), not \(\mathbb Z\).
Thus no integral free film can end in total signature \(1\). Even if rational coefficients permit division, the integer bar test would be lost.

[DERIVED] Conditional on Interface 7.1, [D, §§6–7, pp. 17–21 and §16.1, p. 43](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf) compares an extracted signature tail of \(+1\) with equal \(p\)-tuples of character weights.
This film explains the closed free model; it does not turn that controlled class into a manifold. The argument here also gives no sheaf-sector cycle for O.

## Three things to try next

1. [DERIVED] Reverse the orientation in the picture. Answer: weights \((-1,-1,-1)\), traces \((-3,0,0)\).
2. [DERIVED] Take \(m=4\) and quotient signature \(-2\). Answer: the half-turn trace is \(0\); the upstairs signature is \(-8\).
3. [DERIVED] Double the marked lens for \(m=6\). Answer: \(2\) in \(\mathbb Z/6\) has order \(3\).

## What is still open here

[OPEN] The missing comparison in this project is a controlled geometric realization retaining the original integral weights and the scalar normalization. The closed free computation cannot supply it.
