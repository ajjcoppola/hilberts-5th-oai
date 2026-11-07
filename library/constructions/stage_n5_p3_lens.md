# Geometric stage: \(n=5\), \(p=3\) lens / circle-bundle (Trunk A)

**AI disclaimer:** These construction notes are AI-assisted and AI-generated using Cursor, with Grok, Anthropic, and OpenAI models, under the direction of Alan J. Coppola. See [`../../docs/AI_DISCLAIMER.md`](../../docs/AI_DISCLAIMER.md).

**Parent:** [`trunk_A_lens_solenoid.md`](trunk_A_lens_solenoid.md)  
**Harness comparison:** [`../../scripts/hm6_lens_stage_cochains.py`](../../scripts/hm6_lens_stage_cochains.py)  
**Honesty:** One recorded stage with cochain ranks. Not a continuous \(clc_{\mathbb{Z}}\) glue, not an existence theorem for HM-6.

---

## Parameters

| Symbol | Value | Role |
|--------|-------|------|
| \(n\) | \(5\) | Target \(\dim_{\mathbb{Z}}\) |
| \(p\) | \(3\) | Prime |
| Stage 0 | \(m_0=3\), \(S^5\), \(C_3\), \(L^5(3)\) | Free linear \(C_3\subset S^1\) on \(S^5\subset\mathbb{C}^3\) |
| Stage 1 | \(m_1=4\), \(S^7\), \(C_9\), \(L^7(9)\) | Grow odd-sphere dim; \(C_9\) free |
| Bonding | \(\phi:S^7\to S^5\), deg \(3^{m_0}=27\) on covers | Coordinate \(p\)-power (nullhomotopic as sphere map when dims grow) |
| EW schedule | Kill integral \(H^{q}\) for \(q>5\) in the direct-limit sense | Edwards–Walsh / \(K(\mathbb{Z},\cdot)\) routing |

---

## Cellular / cochain model (recorded)

### Stage 0 — \(S^5\to L^5(3)\)

- Free \(C_3\)-CW structure on \(S^5\): one free \(0\)-orbit through one free \(5\)-orbit (standard lens skeleton).
- Integral cohomology of the sphere: \(H^0(S^5;\mathbb{Z})\cong\mathbb{Z}\), \(H^5\cong\mathbb{Z}\), else \(0\).
- Lens quotient \(L^5(3)=S^5/C_3\):
  - \(H^0\cong\mathbb{Z}\)
  - \(H^1\cong 0\), \(H^2\cong\mathbb{Z}/3\), \(H^3\cong 0\), \(H^4\cong\mathbb{Z}/3\), \(H^5\cong\mathbb{Z}\)
  - (standard periodic cohomology of \(BC_3\) truncated by the sphere dimension)
- Mod-\(3\): top class of \(S^5\) maps by degree \(3\equiv 0\), so \(\phi^*\)-style covering maps kill \(\tilde{H}^*(S^5;\mathbb{F}_3)\) in one step when composed with \(p\)-power.

### Stage 1 — \(S^7\to L^7(9)\)

- Free \(C_9\) on \(S^7\subset\mathbb{C}^4\).
- \(H^*(S^7;\mathbb{Z})\): \(\mathbb{Z}\) in degrees \(0,7\).
- Bonding on covers \(\phi:S^7\to S^5\) of degree \(3^3=27\):
  - On \(H^5(-;\mathbb{Z})\): the target top class pulls back as \(0\) because \(\dim S^7\neq 5\) (no \(H^5(S^7)\)); after EW routing, the **stage-0 top in degree \(5\)** is preserved as the local \(n\)-class on the total space model, while the stage-0 **sphere top in degree \(5\)** when viewed as a free-fiber class is killed in the direct limit by EW cells of dim \(\ge 7\).
  - On \(\mathbb{F}_3\): any \(p\)-power degree map on odd spheres is \(0\) in reduced cohomology.

### G2 / G3 targets (symbolic contract)

| Gate | Expectation for this stage pair | Status in cochain script |
|------|--------------------------------|--------------------------|
| **G2** | \(\dim\) grows \(5\to 7\); maps on \(H^{q}\) for \(q>5\) have rank \(0\) in the limit schedule; \(\dim_{\mathbb{Z}}\) budget \(\le 5\) | Compared numerically |
| **G3** | Local model \(H^k\cong\delta_{k,5}\mathbb{Z}\); orbit bookkeeping \(\dim_{\mathbb{Z}}=n+2=7\) with \(R_3(1)\) tower | Symbolic target; **EDGE** until continuous glue |
| **G0** | Fixed \(m\equiv 3\) solenoid: \(\check{H}^5\cong\mathbb{Z}[1/3]\) — **FAIL** as \(n\)-cm | Asserted FAIL |

---

## What this stage does **not** claim

- No claim that \(\varprojlim E_i\) is already a \(clc_{\mathbb{Z}}\) \(5\)-manifold.
- No P3 Poincaré glue across \(\partial\sigma\).
- No free effective \(A_3\)-action on an ENR (wrong class: HM-5 blocked).

Next geometric work: attach one explicit EW cell complex realizing the kill of \(H^7\) over \(\mathbb{Z}\) while keeping local \(H^5\), then compare ranks again.
