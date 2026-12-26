# The eight areas, worked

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
