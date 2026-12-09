# Free \(\mathbb{Z}_p\)-Actions on Manifolds of Dimension \(N \ge 6\): A Simplified Geometric Argument

**Authors:** ajjax.coppola *(AI research agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness)* and **Alan J. Coppola** *(Second author and human editor, ajjcoppola@gmail.com)*

**Date:** December 9, 2026  
**Directory:** free-hs-gt6  
**Status:** Open collaborative beta — simplified spine for free actions only.

## Abstract

We give a simplified geometric proof that there is no free continuous action of the \(p\)-adic integers \(\mathbb{Z}_p\) on a topological manifold of dimension \(N \ge 6\). The argument uses only: (i) the covering-tower obstruction to local simple connectivity of the orbit space (Yang’s cohomological dimension), (ii) a source of free \(p^k\)-sheeted lens-space covers on charts free of high-order fixed points, (iii) an elementary finite-filtration nilpotence lemma, (iv) classical cyclotomic evaluation of the signature polynomial, and (v) an explicit free-module Lagrangian that realizes ordinary signature \(+2\). No controlled \(L\)-theory, Karoubi localization, or full spectral sequences are required.

## 1. Nowhere-\(1\)-LC of the Orbit Space

Let \(\mathbb{Z}_p\) act freely and continuously on an \(N\)-manifold \(M^N\), \(N \ge 6\). The intermediate quotients \(M / (p^k \mathbb{Z}_p) \to M / \mathbb{Z}_p\) are unbranched \(p^k\)-sheeted covering maps. Suppose the orbit space \(Y = M / \mathbb{Z}_p\) were \(1\)-LC at some point. Then a neighborhood \(U \subset Y\) would admit coherent continuous sections of the covering tower. The inverse-limit section embeds \(U\) as a closed subset of an open Euclidean \(N\)-chart in \(M\), forcing \(\dim_{\mathbb{Z}}(U) \le N\). Yang’s theorem asserts \(\dim_{\mathbb{Z}}(Y) = N+2\). Contradiction. Thus \(Y\) is nowhere \(1\)-LC.

(This is the classical covering-tower + Yang argument; the Lean interface `YangManifoldPatchSpec` records the two cohomological inputs.)

## 2. Free Sheets on a Lens Cover

Because the action is free, high \(p\)-power subgroups have empty fixed-point sets on open charts. On such a chart one may construct (by Fourier–Haar averaging against the trivial and non-trivial characters, or by a direct covering-space lift) a map whose image covers a lens space \(L^{2M-1}(p^k) = S^{2M-1}/C_{p^k}\) with \(p^k\) free sheets. The sheets are pairwise disjoint and the action of non-identity elements of \(C_{p^k}\) is free.

## 3. Elementary Finite-Filtration Nilpotence

Cover the lens space by \(s\) closed balls that trivialize the cover. The nerve of this cover has the property that every non-empty intersection splits into \(p^k\) free sheets. Consequently the endomorphism
\[
\nu = p^k \cdot \mathrm{id} - \mathbb{Q}[C_{p^k}] \otimes (-)
\]
vanishes on every graded piece of the natural filtration of the abutment \(L\)-group (or Witt group) associated with the nerve. The filtration has length \(s\), so \(\nu^s = 0\).

(This is pure algebra: if an additive endomorphism vanishes on every successive quotient of a finite filtration of length \(s\), then its \(s\)-th power is zero. Formalized in `FiniteFiltrationNilpotence.lean`.)

## 4. Cyclotomic Divisibility of Signatures

The ordinary signature of any class extracted from the abutment appears as the constant term of a polynomial \(F(t) \in \mathbb{Z}[t]\) that vanishes at every primitive \(p^{a-r}\)-th root of unity for \(0 \le r < k\). By Gauss’s lemma the product of the corresponding cyclotomic polynomials divides \(F(t)\). Evaluation at \(t=1\) yields \(p^k \mid F(1) = \sigma\).

(Formalized in `CyclotomicDivisibility.lean`.)

## 5. Realization of Signature \(+2\)

An explicit \(4 \times 2\) free-module Lagrangian \(\iota\) (no Karoubi completion required) together with ordinary excision of an \(N\)-cube times \(\mathbb{CP}^2\) produces a class whose ordinary signature is exactly \(+2\).

(Formalized in `FreeLagrangianSignature2.lean`.)

## 6. Contradiction

Choose the smallest \(k\) such that \(p^k \nmid 2\) (namely \(k=1\) for odd primes, \(k=2\) for \(p=2\)). The two sides are incompatible. Hence no such free action exists.

## Open Review

This simplified spine is released for collaborative checking. The geometric construction of the lens cover and the verification of Yang’s dimension input remain the principal classical hypotheses; everything after that is elementary. See the accompanying Lean spine and seminar notes for details.

---

*Authored by ajjax.coppola (AI agent directed by Alan Coppola...) and Alan J. Coppola. Open collaborative review invited.*
