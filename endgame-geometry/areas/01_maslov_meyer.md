# Area 01. Maslov index, Wall non-additivity, Meyer's cocycle

## The one picture

[DERIVED below] Put a pencil along the horizontal blue line and turn it counterclockwise through half a turn.
It meets the diagonal before the vertical, so the order you see is \(A,C,B\), not \(A,B,C\).
Identify opposite sides of the square: each line now records a loop that can bound a disk in a different solid torus.
[HEURISTIC] The right panel changes the question: instead of asking which loop dies, carry the whole torus around each hole and ask how it returns.
The directions are exact; the bundle over the pair of pants is schematic.

![Three lines, three meridians and a torus bundle](../figures/fig_area01_maslov_meyer.png)

## Worked examples

### Three lines, six orders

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

### The torus that contributes a projective plane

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

### Two twists over a pair of pants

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

### Two tori, three ways to identify their loops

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

## The theorem behind the picture

[CLASSICAL, OPENED] [Wall, Non-Additivity of the Signature, pp. 269–271, Theorem p. 271](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf).
For the oriented \(4k\)-dimensional gluing with \(\partial Y_-=X_0-X_-\), \(\partial Y_+=X_+-X_0\),
and common oriented rim \(Z=\partial X_j\), take the kernels \(A,B,C\) of inclusion from \(H_{2k-1}(Z;\mathbb R)\) into the three faces in that order.
The symmetric form above lives on \(A\cap(B+C)/((A\cap B)+(A\cap C))\).
Subtract its signature from the sum of the two signatures. An empty rim leaves no such term.

[CLASSICAL, OPENED] [Endo, Hasegawa, Kamada and Tanaka, §3.1, Definition 3.1, Figure 11 and Theorem 3.2, p. 248](https://msp.org/gtm/2015/19-1/gtm-v19-n1-p09-p.pdf).
Their account of Meyer identifies the bundle signature with the negative of the form signature in Example 3.
Gluing pants in two ways gives the cocycle identity \(\tau(A,B)+\tau(AB,C)=\tau(A,BC)+\tau(B,C)\).
I used this opened statement, not Meyer’s original paper.

## Where it touches the endgame

[DERIVED] In [the one-sector note, corner problem](../open-problems/ONE_SECTOR_BORDISM.md), the proposed geometric substitute must compare **total** weights.
The last example gives different local weights despite using the same three underlying maps. So “each corner contributes equally” fails for general algebraic triples.
It does not disprove cancellation for actual closed gluings. The total correction would need its own argument.
[HEURISTIC] This is the obstacle to replacing a global equality of parts by an informal count over trivializing patches. No geometric sector cycle follows.

## Three things to try next

1. Replace the diagonal by \((1,-2)\). Answer: determinant signs \(+,-,+\), so index \(-1\) in the original plane.
2. Repeat the twist \(T^2\) at both holes. Answer: \(4y_2y'_2\), hence bundle signature \(-1\).
3. Replace \(T\) by \(T^{-1}\) in the graph example. Answer: \(y\) changes sign, giving \(0,-1,-1\).

## What is still open here

[OPEN] Can one show cancellation of the unequal parts directly from the actual gluing relations, including kernels that are not graphs?
The graph calculation alone does not furnish that argument.
