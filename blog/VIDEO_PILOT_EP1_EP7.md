# YouTube Pilot Production Plan: Episodes 1 & 7

**Author / Speaker:** Alan J. Coppola (first person, Binghamton geometric-topology voice)  
**Production Stack:** 80/20 Hybrid — OBS/Screen Studio + Descript (Alan's real voice) + zoomed 300-DPI whiteboards + already-rendered 1080p60 Manim clips (`free-hs/seminars/animations/rendered/`)

---

## Mandatory Honesty Rule for Both Pilot Episodes

- **At ~0:45 (on screen & spoken aloud):** State the three-bucket boundary clearly:
  1. *Proved & machine-checked in our Lean 4 algebraic skeleton (`free-hs/lean-spine/`, `0 sorry`)*: covering-tower / Yang-patch modus tollens schema, sheet-peeling filtration $\nu_k^s = 0$, 3-cylinder Lagrangian $\iota$ ($\sigma=+2$), 3-line $Q_i$-Fourier divisibility, finite-stage collision. *Not* Lean-checked: Haar / Fourier–Haar pullback classifying maps (classical geometry + Interface 7.1).
  2. *Explicit Classical Controlled-Surgery Interface 7.1 (`GeomPoincareTailSpec`)*: shrinking-mesh rational symmetric forms & additive Witt trace over $L^{2M-1}(p^k)$ (cross-mapped to Ranicki / Carlsson–Pedersen / Dabrowski's `tail_signatures_expanded.pdf`).
  3. *Open Frontiers:* geometric cobordism replacement of Interface 7.1, and full Mathlib formalization / extension beyond free actions.
- **Pinned Comment:** Direct link to `https://github.com/ajjcoppola/hilberts-5th-oai` (Pillar 1 `free-hs/` + Pillar 2 `audits/`), explicitly noting sole human authorship with AI drafting/animation/Lean-skeleton assistance.

---

## Pilot A — Episode 7 (~13 min): *The 3-Line Fourier Argument That Avoids Cyclotomic Polynomials ($4 \nmid 2$)*

*Film this first: highest visual clarity, strongest standalone payoff, and cleanest test of audience pacing.*

| Time | Beat | Visual Asset | Spoken Focus |
|---|---|---|---|
| `0:00–0:45` | Cold open + hook | `wb07` Panel B zoom (`4 | 2 => ⊥`) | *"How do you prove a prime power divides a manifold signature in 3 lines without a single cyclotomic polynomial?"* + **0:45 Honesty Boundary** |
| `0:45–3:00` | Synchronizing the two limits | `MicroscopeGateI0.mp4` + `fig08` | Fixed lens detector $L^{2M-1}(p^k)$ vs. shrinking meshes $\eta_i \downarrow 0$ and covering tower $G_i = C_{p^{a_i}}$ (Dabrowski §17.1 quantifier discipline) |
| `3:00–6:30` | The 3-line $Q_i$-Fourier restriction | **`CharacterWheelCollapse.mp4`** (Act 1: $C_9 \to C_3$) + `fig09` Panel A | Off-$Q_i$ vanishing $\implies$ character eigenspace integers $m_j \in \mathbb{Z}$ depend only on $\chi_j|_{Q_i}$ $\implies$ $3$-to-$1$ wheel forces $3 \mid \sigma_i$ |
| `6:30–9:00` | The $p = 2$ parity catch ($k = 2$) | **`CharacterWheelCollapse.mp4`** (Act 2: $C_8 \to C_2$) + `fig09` Panel B | Why $k=1$ fails for $\sigma = +2$ ($2 \mid 2$!), and why $L^{2M-1}(4)$ ($4$-to-$1$ wheel) gives $4 \mid 2 \implies \bot$ |
| `9:00–11:15` | Finite-stage collision & why freeness is essential | `fig10` (Panels A & B) | Single finite stage $i^* = \max(i_0, i_1)$; linear $C_p$-rotation on $\mathbb{CP}^2$ (3 fixed points, Atiyah–Singer 1968) breaking off-$Q_i$ vanishing |
| `11:15–13:00` | Lean 4 algebraic skeleton + call to action | Screen share `free-hs/lean-spine/GeomFreeHS/QiSubcoverFourier.lean` + `lean-study/` | Show `pow_prime_dvd_signature_of_Qi_restriction` (~15 lines of Lean, `0 sorry`) and invite viewers to try Exercise A in `free-hs/lean-study/` |

---

## Pilot B — Episode 1 (~14 min): *Five Paths to Hilbert–Smith (1960–2026): Why Free Actions in Dim $\ge 6$ Reveal the Geometry*

| Time | Beat | Visual Asset | Spoken Focus |
|---|---|---|---|
| `0:00–0:50` | Intro & Honesty Boundary | `blog/figures/padic_solenoid.png` + title slide | What Hilbert–Smith asks, the Sept/Oct 2026 OpenAI & Dabrowski claims, and our **0:45 Honesty Boundary** |
| `0:50–4:30` | Five Paths Head-to-Head | `wb01` + Seminar 1 Slide 3 (reveal 1 row at a time!) | Yang (1960) $\to$ Pardon (2013, 3D) $\to$ OpenAI (Sept 2026) $\to$ Dabrowski (Oct 2026 + 49-pp expanded) $\to$ Free $N \ge 6$ geometric reading |
| `4:30–8:30` | Covering tower & Cantor slice lift | **`CantorSliceLift.mp4`** + `fig01` | $M^N = \varprojlim E_k$, coherent lifts inside $\mathbb{R}^N$, Yang's $\dim_{\mathbb{Z}}(U) = N+2$ forces nowhere-$1$-LC |
| `8:30–11:30` | The Menger Sponge Wall | `fig02` + `wb02` | Why nowhere-$1$-LC alone cannot finish the proof: Menger $\mu^N$ ($N \ge 6$, Bestvina/Dranishnikov) admits a free $\mathbb{Z}_p$-action |
| `11:30–14:00` | Roadmap to Episodes 2–8 & Repo Tour | `wb08` bottom honesty strip + GitHub repo tour | Preview pullback lens bundles, ball-by-ball peeling, 3 cylinders, and link directly to `free-hs/` and `audits/` |
