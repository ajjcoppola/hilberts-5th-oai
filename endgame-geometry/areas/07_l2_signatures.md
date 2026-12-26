# Area 07. L²-signatures and approximation: what survives division by the sheet count?

## The one picture

[COMPUTED] The circles are exact plots of the eigenvalues of a cyclic shift, coloured by the signs of a second operator.
Walk around the right-hand third in blue, then the remaining two thirds in orange.
[DERIVED below] The roots fill both arcs evenly, but the signed average tends to \(1/3-2/3=-1/3\).
The green line belongs to a different example, a closed unbranched manifold cover: its signature per sheet is **already one** at every plotted level.
The segments in the lower plot join discrete samples, not intermediate covers.

![Cyclic spectra and signature per sheet](../figures/fig_area07_l2_signatures.png)

## Worked examples

### A cut that uncovers one projective plane per sheet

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

### A band matrix: count the points between two rays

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

### One trace upstairs, taken at a single position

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

### What a branch curve costs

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

## The theorem behind the picture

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

## Where it touches the endgame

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

## Three things to try next

1. Take period 12 at the two rays. Answer: \(3\) positive, \(7\) negative, \(2\) zero; signature \(-4\).
2. Keep only periods \(3^i,\ i\ge1\). Answer: \(m=6r+3\) gives \(2r+1\) positive, no zeros and average \(-1/3\) exactly despite unequal weights.
3. Add one positive trivial line at every level. Answer: each total increases by one, the limit changes by zero and the residue changes by one modulo \(p\).

## What is still open here

[OPEN] Can a geometric representative in the one-sector problem retain the finite character comparison before normalization?
Neither the limiting calculation nor an honest tower with growing total constructs such a cycle.
