# Sherlock: Geometric essence of the 2026 Hilbert–Smith engines

**AI disclaimer:** These notes are AI-assisted and AI-generated using Cursor, with Grok, Anthropic, and OpenAI models, under the direction of Alan J. Coppola. See [`AI_DISCLAIMER.md`](AI_DISCLAIMER.md).

**Date:** 2026-11-06  
**Repo:** https://github.com/ajjcoppola/hilberts-5th-oai  
**Honesty:** This note explains the shared geometry of two claimed engines. It does **not** certify either preprint, and it is **not** a classical Hilbert–Smith proof.

Companion packaging table: [`../dabrowski/docs/05_vs_openai.md`](../dabrowski/docs/05_vs_openai.md).  
Slide pack (Geometry first): [`../presentations/invariants-quinn-witt-dabrowski/`](../presentations/invariants-quinn-witt-dabrowski/).

---

## One picture (before Witt / \(L_4\))

Both 2026 writeups spend their geometric budget on the same shell.

1. **Newman chart.** A faithful continuous \(\mathbb{Z}_p\)-action on a manifold produces a small open subgroup that still moves some Euclidean ball nontrivially. Local Euclidean coordinates appear.
2. **Orbit map of a small open tail.** For an open tail \(H=p^j\mathbb{Z}_p\) small in the compact-open topology, the quotient map of a chart neighborhood (or its one-point compactification) is **light** in the classical sense: local fibers are finite \(p\)-sets refining toward a Cantor set, not positive-dimensional continua. The averaged test / pinch is \(H\)-invariant, so it **factors through that orbit space**.
3. **Haar unit.** Averaging over \(H\) manufactures a **unit**: a degree-one pinch (OpenAI) or a signature-one germ after \(\mathbb{CP}^2\) (Dabrowski). A lone finite cyclic group cannot do this: transfer forces degree / signature into \(p\mathbb{Z}\).
4. **Unbounded covering sheets.** Finer kernels give \(C_{p^k}\) of unbounded order. Character projectors / permutation forms split the unit into \(p^k\) equal rational pieces (or force a signature tail into \(p\mathbb{Z}\)). Integrality of a fixed lattice (OpenAI) or of an integer signature tail (Dabrowski) breaks.

Slogan: **light orbit map + Haar unit + covering-degree split**. The algebra is bookkeeping for that picture. Sponges and solenoids lack the chart (item 1–2), so both arguments stop before the arithmetic — correctly scoped.

```mermaid
flowchart LR
  subgraph geom [Shared geometric shell]
    chart[Newman_chart]
    haar[Haar_small_tail]
    unit[Degree1_or_sig1_unit]
    cover[Unbounded_C_pk_sheets]
  end
  subgraph oa [OpenAI packaging]
    witt[Witt_lattice_on_Sd]
    eq[Equal_parts_4_over_pk]
  end
  subgraph db [Dabrowski packaging]
    L4[L4_tail_on_AGT]
    cp2[CP2_after_Karoubi_Delta]
  end
  chart --> haar --> unit --> cover
  unit --> witt --> eq
  unit --> L4 --> cp2
```

---

## Packaging (same obstruction class)

| | OpenAI (2026-09-23) | Dabrowski (2026-10-08) |
|--|---------------------|------------------------|
| Unit | Deg-1 averaged pinch \(S^d\to Y\to S^d\) | Deg-1 coordinate pinch on \(S^n\); sig-1 after \(\mathbb{CP}^2\) |
| Bookkeeping | Sheaf Witt \(E_d(S^d)\); lattice \(L_d^{-1}\mathbb{Z}\,\overline{u}_d\) | \(L_4(A_G(T))\); integer signature **tail** |
| Split | \(p^k\) equal character pieces sum to \(4\overline{u}_d\) | \(\tau=\mathbb{Q}[G_i/P_i]\) locally \(p\cdot\mathrm{id}\); \(\nu\) nilpotent |
| Contradiction | \(4/p^k\notin L_d^{-1}\mathbb{Z}\) for large \(k\) | \(1\in p\mathbb{Z}\) |

Full divergence table: [`05_vs_openai.md`](../dabrowski/docs/05_vs_openai.md).

---

## Spectral sequences: what they do **not** buy

**Verdict:** Neither 2026 argument *is* a spectral sequence. Looking for a single Leray or Atiyah–Hirzebruch page that “is” the proof is the wrong condensation.

| Engine | Actual filtration / condensation | Not a cohomology SS of… |
|--------|----------------------------------|-------------------------|
| **OpenAI** | Witt localization / dense doubling on \(E_d(S^d)\); then character equal-parts arithmetic on a fixed orientation class | The orbit map \(W^+\to Y\). Orbit-space cohomology never carries the contradiction. |
| **Dabrowski** | Karoubi support filtration on asymptotic categories; iterated localization boundaries \(\Delta_T\) cutting \(S^n\times\mathbb{CP}^2\to\mathbb{CP}^2\) | A classical Serre/Leray SS of the manifold action. The \(\Delta_T\) sequence is controlled \(L\)-theory, not \(E_2^{p,q}=H^p(B;H^q(F))\). |
| **This repo’s HM-6 paper** | Leray of bonding \(\pi_i:E_i\to E_{i-1}\) *does* appear ([`papers/padic-homology-manifolds/main.tex`](../papers/padic-homology-manifolds/main.tex) ~907–911) to keep local \(n\)-manifold cohomology when fibers are highly connected | That Leray controls **construction** of a candidate HM-6 tower. It does not rewrite OpenAI or Dabrowski. |

Closest honest slogans:

- OpenAI \(\approx\) **Witt localization + equal parts vs bounded denominators**.
- Dabrowski \(\approx\) **Karoubi \(\Delta\) to \(\mathbb{CP}^2\) + signature-tail divisibility**.
- HM-6 bonding \(\approx\) **Leray of growing free-sphere fibers + EW kill of integral tops**.

If one wants a single spectral object for Dabrowski, the least wrong answer is the **Karoubi filtration spectral sequence of controlled \(L\)-theory** (Carlsson–Pedersen), not Leray of \(M\to M/\mathbb{Z}_p\). For OpenAI, the least wrong answer is the **localization cofiber sequence** in the Witt sheaf category, not orbit-space cohomology.

---

## Pardon contrast (not a rewrite)

Pardon’s 3-manifold argument finds an invariant set that behaves like a handlebody, extracts an approximate boundary surface, and produces a cyclic mapping-class contradiction (Nielsen). That is **surface / MCG geometry**.

The 2026 engines are **chart + signature arithmetic**. Useful Pardon-adjacent language here is only the orbit-map / light-fiber intuition (totally disconnected local sheets; factorization of invariant maps), not the MCG step. Do not translate OpenAI/Dabrowski into “incompressible surface ⇒ Nielsen.”

Yang / Bredon–Raymond–Williams dim-raising is a third classical line. Neither 2026 preprint uses it as the contradiction; both avoid needing a dimension bound on the orbit space.

---

## Pointers

| Resource | Role |
|----------|------|
| [`presentations/invariants-quinn-witt-dabrowski/`](../presentations/invariants-quinn-witt-dabrowski/) | Slide group 2: unit-producing germ + covering degree |
| [`POST_DRAFTS.md`](POST_DRAFTS.md) | MO question isolating Euclidean inputs (1)–(4) |
| [`library/constructions/stage_n5_p3_lens.md`](../library/constructions/stage_n5_p3_lens.md) | One geometric HM-6 stage (\(n=5\), \(p=3\)), not a proof condensation |
| Audits | [`Hilbert_Smith_Audit.pdf`](Hilbert_Smith_Audit.pdf), [`Dabrowski_HS_Audit.pdf`](../dabrowski/docs/Dabrowski_HS_Audit.pdf) |
