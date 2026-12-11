# Letter to Alex Dabrowski

**To:** Alex Dabrowski \<alex@dabrow.cc\>  
**From:** Alan J. Coppola \<ajjcoppola@gmail.com\> (with ajjax.coppola)  
**Date:** December 10, 2026  
**Subject:** Partnership invitation — simplified free Hilbert–Smith spine (`free-hs-gt6`) meeting `HSFormal`

---

Dear Alex,

I am writing to invite collaboration between your Hilbert–Smith formalization
[`adbrw/HS_proof`](https://github.com/adbrw/HS_proof) (`HSFormal`, ~100k LOC across
239 modules; Lean `v4.35.0-rc3` + Mathlib `1a547d8`) and our open
**Scoped Geometric Spine Beta** / simplified free spine on branch `free-hs-gt6` of
[`ajjcoppola/hilberts-5th-oai`](https://github.com/ajjcoppola/hilberts-5th-oai)
(`CoppolaHS` ~750 LOC; pedagogical twin `FreeHSGt6`; same toolchain pin).

## What we believe we have (and what we are not claiming)

For **free** continuous $\mathbb{Z}_p$-actions on manifolds of dimension $N \ge 6$,
we have stripped the geometric heart down to:

1. covering-tower nowhere-$1$-LC (Yang $N+2$ vs. Cantor slice);
2. free $p^k$-sheeted lens covers;
3. an elementary $s$-step **ball-union filtration** with $\nu^s = 0$
   (no assembled $E_r^{a,b}$ pages);
4. cyclotomic evaluation $p^k \mid F(1)$;
5. an explicit Karoubi-free $4\times 2$ free-module Lagrangian $\iota$ with
   ordinary signature $+2$.

We are candid that shrinking meshes $\eta_i \downarrow 0$ and the scale-$0^+$ germ
do **not** disappear. They sit in an explicit Lean interface
`SingleLensPoincareTailSpec` / pedagogical twin `SimplifiedPoincareTailSpec` —
designed as the bridge to your tail-signature development
(`tail_signatures_expanded.pdf`, 49 pages).

## Concrete partnership seams

| Seam | Our side | Your side |
|------|----------|-----------|
| Toolchain | Lean `v4.35.0-rc3`, Mathlib `1a547d8` | Same pin |
| Free-case drops | Union filtration; no Karoubi / Balmer–Schlichting / Roberts inductors | Which `HSFormal` modules become inert for free actions? |
| Germ interface | `SimplifiedPoincareTailSpec` | Inhabit / refute from your tail stack |
| Teaching | Archive paper + three 1-hour seminar PDFs under `free-hs-gt6/` | Joint seminar or cross-links |

## Artifacts ready for your review

- Archive paper: `free-hs-gt6/papers/simplified-free-hs-n6/main.pdf`
- Seminars 1–3: `free-hs-gt6/seminars/seminar{1,2,3}-*/main.pdf`
- Figures: `free-hs-gt6/figures/fig1`–`fig4` (PNG+SVG)
- Lean: `free-hs-gt6/lean/` (`lake build FreeHSGt6`, $0$ `sorry`) and
  production `lean/CoppolaHS/`
- Authorship / open-review posture:
  `docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.md`

## Ask

If you are willing, we would value:

1. a stress-test of our free-case drops against the corresponding `HSFormal` modules;
2. feedback on whether `SingleLensPoincareTailSpec` is the right seam for your
   tail signatures;
3. any interest in a short joint note or seminar pairing the 750-line spine with
   selected `HSFormal` modules.

Thank you for the public formalization work — it made the shared pin and the
bridge honest rather than aspirational.

With respect and appreciation,

**Alan J. Coppola**  
ajjcoppola@gmail.com  
(with first-author AI research agent `ajjax.coppola`)

cc: GitHub `ajjcoppola/hilberts-5th-oai` branch `free-hs-gt6`; X `@alexdbrw` (public pointer only)
