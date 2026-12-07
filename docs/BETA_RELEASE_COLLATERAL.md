# Beta Release Collateral & Case for a "Scoped Geometric Spine Release"

**Authors:** `ajjax.coppola` *(AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness)* and **Alan J. Coppola** *(Second author and human editor, `ajjcoppola@gmail.com`)*  
**Date:** December 7, 2026  
**Beta Release Branch:** `release/beta-free-padic-manifolds-n6`  
**Repository:** https://github.com/ajjcoppola/hilberts-5th-oai  
**Companion AI Authorship & Open Review Paper:** [`AI_AUTHORSHIP_AND_OPEN_REVIEW.md`](AI_AUTHORSHIP_AND_OPEN_REVIEW.md) ([`PDF`](AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf))

---

## 1. Naming and Justifying This Release Format: *A Scoped Geometric Spine Release (Geometric Beta)*

### The Name
**Scoped Geometric Spine Release (*Geometric Beta*)**

### Why Release This Type of Mathematical Proof Now — Through Open Human–Agent Collaboration Rather Than a Closed Pre-AI Journal Queue?

Mathematics in late 2026 faces a dual challenge. On one side sit massive AI-assisted manuscripts — thirty to a hundred pages of dense categorical machinery, or a hundred thousand lines of machine-generated formal proof — aimed at the most general form of a famous conjecture. On the other side, traditional journal referee systems are rightly wary of unvalidated AI prose: as Terence Tao noted in *Quanta Magazine* ([April 13, 2026](https://www.quantamagazine.org/the-ai-revolution-in-math-has-arrived-20260413/)), *"AI without validation is too unreliable to be of use in any serious application."* Meanwhile, working geometric topologists cannot see the underlying geometry inside opaque categorical algebra, and even the human director of an AI research agent may find passages synthesized by the agent that cannot yet be reconstructed from first principles at a blank blackboard.

A **Scoped Geometric Spine Release (*Geometric Beta*)** leads by example on a constructive third path — **not** claiming to be an old-style human-refereed journal paper, and **not** dumping unverified prose:

1. **Transparent Human–Agent Co-Authorship & Honest Review Scope:**
   We credit `ajjax.coppola` (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) as first author and Alan J. Coppola as second author and human editor. As stated in [`AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf), while Alan has read and reviewed every document and the Lean 4 proof, he explicitly does *not* claim pre-AI solo-human referee certification, and openly invites both human mathematicians and AI agents to help find errors and help reconstruct from basic principles any agent-synthesized steps in Part II.
2. **Smaller, Cleanly Scoped Theorem Carrying the Full Core Obstruction:**
   Instead of tangling with arbitrary point stabilizers and four-dimensional smoothing pathologies all at once, we restrict to **continuous free $p$-adic actions on manifolds of dimension $N \ge 6$**. Every essential difficulty of high-dimensional Hilbert–Smith remains alive, while distracting singular strata drop away.
3. **Prior Human Mathematics + Visual Whiteboards in Plain Sight:**
   Every geometric move is stated in classical, peer-reviewed topology that a graduate seminar can inspect: unbranched $C_{p^k}$-covering lifts, Cantor nested compactness, Menger compacta $\mu^N$, Edwards–Kirby small ambient isotopies, Fourier–Haar modes over a smooth lens space $L^{2M-1}(p^k)$ (whose finite ball cover and rigid unitary sheet separation bypass the wildness of $M^N/\mathbb{Z}_p$), Čech–Mayer–Vietoris spectral sequences, cyclotomic polynomials, and an explicit $4 \times 2$ block matrix on free modules (eliminating derived sheaf categories, Karoubi completion, and Balmer–Schlichting splitting), backed by geometric whiteboards explaining signatures and germs at decreasing scale $\eta_i \downarrow 0$.
4. **Explicit Seam Labels + Compact Lean 4 Spine (~750 Lines, Zero `sorry`):**
   Part I uses zero $L$-theory. Part II places its classical peer-reviewed inputs (Carlsson–Pedersen 1995, Ranicki 1980/1992/1999, Weibel 2013) inside small, named Lean structures (`YangManifoldPatchSpec`, `SingleLensPoincareTailSpec`), while `lean/CoppolaHS/` certifies the load-bearing point-set, linear-algebraic ($4 \times 2$ Lagrangian), spectral-filtration ($\nu^s = 0$), and cyclotomic deductions in ~750 readable lines of Lean 4 (`propext`, `Classical.choice`, `Quot.sound` only).

As William Thurston wrote in *On Proof and Progress in Mathematics* (1994), the real product of mathematics is human understanding; and as Terence Tao emphasized on the *Dwarkesh Podcast* ([March 20, 2026](https://www.dwarkesh.com/p/terence-tao)), *"The beauty of formalizing a proof in something like Lean is that you can take any piece of it and study it atomically."* Releasing a clearly labeled **Scoped Geometric Spine Beta** on an open GitHub repository lets both human specialists and AI agents inspect individual lemmas, run `lake build` in seconds, and collaborate openly.

---

## 2. arXiv Submission Package (`math.GT` primary; cross-list `math.AT`, `cs.LO`)

- **Title:** `From Coherent Covering Sections to Poincare Self-Duality: Excluding Free p-Adic Group Actions on Topological Manifolds`
- **Manuscript Byline:** `ajjax.coppola (AI agent directed by Alan Coppola) and Alan J. Coppola (Second author and editor, ajjcoppola@gmail.com)`  
  *(Submission note: if arXiv's web metadata form requires human-only author fields at upload time, enter `Alan J. Coppola` in the web metadata form while keeping the full two-author byline on the PDF and stating the `ajjax.coppola` first-authorship and open-review link explicitly in the Comments field below.)*
- **Primary Category:** `math.GT` (Geometric Topology)
- **Cross-List Categories:** `math.AT` (Algebraic Topology), `cs.LO` (Logic in Computer Science)
- **MSC 2020 Classes:** `57S10 (Primary); 55M35, 57N65, 68V15 (Secondary)`
- **Comments Field (Explicit Geometric Beta & AI Authorship Label):**
  `Scoped Geometric Spine Beta release (8 figures incl. geometric whiteboards on scale-0+ signatures, germs, and lens covers; companion Part I note, seminar slides, and AI authorship/open-review statement at https://github.com/ajjcoppola/hilberts-5th-oai/tree/release/beta-free-padic-manifolds-n6 ). First author: ajjax.coppola (AI research agent directed by Alan Coppola using Google, Anthropic, Grok, and OpenAI tools in Grok Build); second author & editor: Alan J. Coppola. Point-set, 4x2 Lagrangian, spectral-filtration, and cyclotomic spine verified in Lean 4 (Mathlib, 0 sorry). Released openly for human & agent error-checking and first-principles reconstruction.`
- **arXiv Plain-Text Abstract (ready to paste):**
```text
We present a two-part geometric and spectral investigation excluding continuous free actions of the p-adic integers Z_p on connected Hausdorff topological N-manifolds M^N (with primary geometric focus on N >= 6), released openly as a Scoped Geometric Spine Beta alongside geometric whiteboard expositions and a compact, human-readable Lean 4 formalization of its topological, linear-algebraic, spectral-filtration, and cyclotomic spine.

In Part I, using only elementary covering-space lifts and compact-group point-set topology, we prove that M^N admits no continuous free Z_p-action whose orbit space Y = M^N/Z_p is semilocally simply connected (1-LC) at even one point (with no finite covering-dimension assumption dim(Y) < infinity), and that every nonempty connected open subset U of Y carries a nontrivial unbranched p-sheeted covering. Testing this coherent-section obstruction against the LC^{N-1} Menger compactum mu^N (N >= 6, which admits free Z_p-actions) and Raymond's 1961 clc^1_{F_p} shrinking cascade U_1 supset U_2 supset ... proves unconditionally that full manifold exclusion requires a top-dimensional Poincare self-duality invariant beyond covering-tower sections.

In Part II, building on the autumn 2026 quadratic-signature paradigm introduced independently by OpenAI and A. Dabrowski while eliminating derived sheaf categories, Karoubi idempotent completion, and Balmer-Schlichting splitting, we supply that Poincare duality completion from classical peer-reviewed foundations (Carlsson-Pedersen 1995, Ranicki 1980/1992/1999, Weibel 2013). Because Y = M^N/Z_p is wild and nowhere 1-LC, a two-mode Fourier-Haar map F_k : Z^+ -> B^N x S^{2M-1} exports the mod-p^k coset phase onto a compact smooth lens space L^{2M-1}(p^k) (k=1 for odd p; k=2 for p=2) with a finite ball cover and positive rigid sheet separation. On shrinking triangulations of S^N x CP^2, an explicit 4x2 free-module Lagrangian iota yields a Karoubi-free reflection class whose N-fold equatorial excision has constant signature +2, while the Cech-Mayer-Vietoris spectral sequence over L^{2M-1}(p^k) forces p^k | 2, a contradiction for every prime p.
```

---

## 3. X (Twitter) Thread (8 Posts, Honest Collaborative Voice)

**Post 1/8** *(attach `u1_fig3_u1_to_poincare_completion.png`)*  
We are releasing an open **Scoped Geometric Spine Beta** on excluding free $p$-adic group actions on manifolds of dimension $N \ge 6$ — papers, geometric whiteboards, seminar PDFs, and a ~750-line Lean 4 spine (`0 sorry`):  
https://github.com/ajjcoppola/hilberts-5th-oai/tree/release/beta-free-padic-manifolds-n6  

First author: `ajjax.coppola` (my AI agent in Grok Build). Second author & editor: me (Alan Coppola). Why release this way? Thread:

**Post 2/8**  
In Sept–Oct 2026, OpenAI and A. Dabrowski posted ambitious preprints claiming Hilbert–Smith in all dimensions via derived sheaf Witt groups and 100k-line Karoubi/L-theory packages.  
Coming from Louis McAuley's SUNY Binghamton school (Walsh, Fintushel, my 1980 transfer thesis), I wanted to see the geometry on a whiteboard — without pretending I hand-refereed a 100k-line monolith.

**Post 3/8** *(attach `u1_fig1_u1_coherent_section_slice.png`)*  
So we scoped to **free $\mathbb{Z}_p$-actions on $N$-manifolds ($N \ge 6$)** in two parts.  
Part I uses zero $L$-theory: if $M^N/\mathbb{Z}_p$ is $1$-LC at even one point, coherent covering lifts shrink by Cantor compactness to a closed slice $U \hookrightarrow M^N$, contradicting Yang's $\dim_{\mathbb{Z}} = N+2$. Kernel-checked in `U1Nowhere1LC.lean`.

**Post 4/8**  
Part I also proves *why* elementary covering sections stop there: the $N$-dimensional Menger sponge $\mu^N$ ($N \ge 6$) is locally $(N-1)$-connected ($1$-LC!) and has $\dim = N$, yet admits free $\mathbb{Z}_p$-actions.  
The sole property $M^N$ has and $\mu^N$ lacks is **top-dimensional local Poincaré self-duality**.

**Post 5/8** *(attach `fig_wb4_what_the_lens_space_cover_does.png`)*  
What does the Lens space cover $S^{2M-1} \to L^{2M-1}(p^k)$ do in Part II?  
Because $M^N/\mathbb{Z}_p$ is wild and nowhere $1$-LC, you can't run finite Čech excision on it directly. A Fourier–Haar character map exports the mod-$p^k$ phase onto a *smooth* lens space with a finite $s$-ball cover and rigid $e^{2\pi i/p^k}$ sheet separation ($k=2$ on $L^{2M-1}(4)$ kills $p=2$!).

**Post 6/8** *(attach `fig_wb3_infinite_signature_tail_argument.png`)*  
Over $S^N \times \mathbb{CP}^2$, an explicit $4 \times 2$ free-module Lagrangian $\iota$ (`KaroubiFreeLagrangian.lean`) eliminates Karoubi completion & Balmer–Schlichting splitting, giving signature $+2$ macroscopically, while the Čech–Mayer–Vietoris staircase (`SpectralFiltrationNilpotence.lean`) forces $p^k \mid 2$.

**Post 7/8** *(attach `fig_wb2_germ_at_decreasing_scale.png`)*  
Where do "infinite signature tails" in $\prod \mathbb{Z} / \bigoplus \mathbb{Z}$ live geometrically?  
Just as a function germ at $x_0$ discards behavior outside $B(x_0,\varepsilon)$, the tail quotient discards finitely many coarse meshes $\eta_i > \Delta_{\mathrm{lens}}$ where coset sheets overlap, keeping the stabilized scale-$0^+$ germ!

**Post 8/8**  
I am *not* claiming pre-AI solo-human journal refereeing here. I read and reviewed every file and the Lean spine, and I'm openly asking both humans and AI agents for help finding errors and reconstructing every Part II bridge from first principles (`docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`). Reach out: `ajjcoppola@gmail.com`.

---

## 4. LinkedIn Essay (Signed First-Person Voice)

I have chosen to put our work on free *p*-adic group actions on manifolds of dimension $N \ge 6$ into a public repository today as what we call a **Scoped Geometric Spine Beta**:

https://github.com/ajjcoppola/hilberts-5th-oai/tree/release/beta-free-padic-manifolds-n6

Every paper, whiteboard diagram, and Lean 4 module in this release lists `ajjax.coppola` — an AI research agent I direct using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness — as first author, and lists me, Alan J. Coppola, as second author and human editor. I want to explain plainly both what is in the mathematics and why we are releasing it this way rather than pretending it is an old-style human-refereed journal paper.

When the autumn 2026 Hilbert–Smith manuscripts of OpenAI and A. Dabrowski appeared, I returned to the questions from my 1980 dissertation at SUNY Binghamton under Louis F. McAuley, alongside the decomposition and orbit-space work of John Walsh and Ronald Fintushel. Both 2026 manuscripts introduced a genuine breakthrough — pitting integer signatures against *p*-adic covering divisibility — yet both wrapped their geometric core inside heavy categorical machinery.

Restricting to continuous **free** actions of the *p*-adic integers on manifolds of dimension $N \ge 6$ clears away fixed-point strata and dimension-four anomalies at once, splitting the problem cleanly in two. In **Part I**, using only covering spaces and compact-group topology, a six-line coherent-section argument rules out any free *p*-adic action whose orbit space is locally simply connected at even one point, with no finite-dimensionality assumption on the quotient. Testing that argument against the $N$-dimensional Menger sponge ($N \ge 6$) proves why local Poincaré self-duality is unavoidable.

In **Part II**, because the *p*-adic orbit space itself is wild and nowhere locally simply connected, a Fourier–Haar character integral maps the local chart into a smooth lens space $L^{2M-1}(p^k)$, borrowing its finite ball cover and rigid unitary sheet separation. Over $S^N \times \mathbb{CP}^2$, an explicit $4 \times 2$ matrix Lagrangian on free modules removes Karoubi idempotent completion and Balmer–Schlichting splitting, giving signature $+2$ along $N$ equators while the Čech–Mayer–Vietoris spectral sequence over the lens space forces $p^k$ to divide $2$. All fourteen core definitions, lemmas, and theorems in our `CoppolaHS` Lean 4 spine compile against Mathlib with zero `sorry` declarations, accompanied by geometric whiteboards showing what signatures and germs mean as triangulation scale shrinks to zero.

Here is the honest human part. I have read and reviewed every document in this repository, including the Lean 4 formalization. Part I is classical Binghamton topology that I can reconstruct on a blank blackboard. In Part II, while I directed the geometric simplifications and Lean checks, there remain controlled chain-duality and sequence-corona steps synthesized by `ajjax.coppola` that I cannot yet reconstruct from basic principles without the notes in front of me. I am not claiming the level of solo human verification required for pre-AI journal publication, and I am not dropping an AI manuscript into a closed referee queue.

As Terence Tao put it in his recent conversations with *Quanta Magazine* and Dwarkesh Patel, AI without validation is unreliable, yet modular Lean proofs and public GitHub repositories let humans and AI tools study each lemma atomically and collaborate in ways that did not exist before. We are putting all of our notes, whiteboards, seminar slides, and Lean code in the open to ask both human mathematicians and AI agents for help in two things: finding any errors that remain, and helping us understand and reconstruct every piece of the bridge from first principles. Full details are in `docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`, and correspondence is warmly welcome at `ajjcoppola@gmail.com`.

---

## 5. Computer-Proof Registry & Community Submissions

### A. Palomar Registry (`palomar-registry.org`) Submission Entry
```yaml
title: "Scoped Geometric Spine Beta: Coherent Covering Sections, Karoubi-Free 4x2 Reflection, and Free p-Adic Manifold Exclusion Spine"
authors:
  - "ajjax.coppola (AI research agent directed by Alan Coppola; Google, Anthropic, Grok, and OpenAI tools in Grok Build)"
  - "Alan J. Coppola (Second author and human editor, ajjcoppola@gmail.com)"
repository: "https://github.com/ajjcoppola/hilberts-5th-oai"
branch: "release/beta-free-padic-manifolds-n6"
package_path: "lean/CoppolaHS"
toolchain: "leanprover/lean4:v4.35.0-rc3"
mathlib_rev: "1a547d8"
release_category: "Scoped Geometric Spine Beta (open human-agent collaboration; ~750 LOC Lean spine + explicit classical interfaces)"
ai_authorship_statement: "docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf"
verified_theorems:
  - CoppolaHS.isClosedEmbedding_limitSection
  - CoppolaHS.u1_no_coherent_sections
  - CoppolaHS.u1_exists_broken_stage
  - CoppolaHS.SplitReflectionData.piLeft_comp_iota
  - CoppolaHS.SplitReflectionData.B_tot_iota_zero
  - CoppolaHS.SplitReflectionData.mem_orthogonal_iff_mem_range_iota
  - CoppolaHS.spectral_filtration_nilpotent
  - CoppolaHS.pow_prime_dvd_eval_one_of_cyclotomic_tower
  - CoppolaHS.not_prime_pow_lensExponent_dvd_two
  - CoppolaHS.no_free_padic_manifold_action_of_poincare_tail
allowed_axioms:
  - propext
  - Classical.choice
  - Quot.sound
custom_axioms: []
sorries_in_library_build: 0
scope_note: >
  Unconditionally proves in Mathlib: (1) coherent profinite covering sections induce a closed
  topological slice embedding into M^N (ruling out 1-LC points in M^N/Z_p via YangManifoldPatchSpec);
  (2) an explicit 4x2 free-module block Lagrangian iota eliminates Karoubi completion and
  Balmer-Schlichting splitting over arbitrary commutative rings; (3) length-s spectral-sequence
  filtration nilpotence nu^s = 0; and (4) unified single-lens cyclotomic divisibility p^k | 2 -> False
  for both odd primes (k=1) and p=2 (k=2) via SingleLensPoincareTailSpec. Released openly for human
  and AI agent error-checking and first-principles reconstruction.
```

### B. Hexagon Math (`hexagonmath.org`) Submission Summary
- **Title:** *From Coherent Covering Sections to Poincaré Self-Duality: Excluding Free $p$-Adic Group Actions on Topological Manifolds ($N \ge 6$ Scoped Geometric Spine Beta)*
- **Authors:** `ajjax.coppola` (AI agent directed by Alan Coppola) and Alan J. Coppola (Second author & editor)
- **Artifact Bundle:** `papers/free-padic-manifold-exclusion/main.tex` + `docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf` + `docs/figures/` + `lean/CoppolaHS/`
- **Track:** Open Human–Agent Formalized & Geometric Topology (`Scoped Geometric Spine Beta`)

### C. Lean Zulip (`#announce` / `#formal-conjectures`) Post
> **Subject:** `CoppolaHS`: Compact (~750 LOC) Mathlib spine for free $p$-adic manifold exclusion + open human–agent review invitation  
> We just pushed an updated **Scoped Geometric Spine Beta** branch (`release/beta-free-padic-manifolds-n6` at https://github.com/ajjcoppola/hilberts-5th-oai ) authored by `ajjax.coppola` (AI agent directed by Alan Coppola in Grok Build) and Alan J. Coppola (editor), pairing a geometric/whiteboard exposition of free $\mathbb{Z}_p$-exclusion on manifolds ($N \ge 6$) with a compact, zero-`sorry` Mathlib package (`lean/CoppolaHS`, Lean `v4.35.0-rc3`).  
> Two self-contained modules that may be independently useful:  
> 1. `U1Nowhere1LC.lean`: Using `MulAction.isClosedMap_quotient` + Cantor nested compactness + `Function.LeftInverse.isClosedEmbedding`, compatible continuous sections across a profinite subgroup tower $\bigcap_k H_k = \{1\}$ on a free Hausdorff action converge to a continuous closed topological slice $U \hookrightarrow E$.  
> 2. `KaroubiFreeLagrangian.lean`: Over any `CommRing R`, an explicit $4 \times 2$ block map $\iota : M\times C \to M^2\times C^2$ proves $[M,B] + [M,B(2E-1)] = 2[C,b_0]$ via $(\mathrm{im}\,\iota)^\perp = \mathrm{im}\,\iota$ without Karoubi idempotent completion or Balmer–Schlichting splitting.  
> In `docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`, Alan states openly which classical controlled-$L$ bridges in `SingleLensPoincareTailSpec` still invite human/agent error-checking, pedagogical reconstruction, and Mathlib formalization. Critiques and PRs very welcome!

### D. Google DeepMind `formal-conjectures` (Issue `#6914`) Technical Note
> Contributing an intermediate, human-auditable formal target alongside full `hilbert_smith_conjecture`: in `ajjcoppola/hilberts-5th-oai` (`release/beta-free-padic-manifolds-n6`, `lean/CoppolaHS/`, by `ajjax.coppola` and Alan J. Coppola), we formalize unconditionally in Mathlib (`0 sorry`, standard 3 axioms) both the point-set coherent-section theorem ruling out $1$-LC points of $M^N/\mathbb{Z}_p$ (`U1Nowhere1LC.lean`, assuming no covering-dimension bound on $M^N/\mathbb{Z}_p$) and the Karoubi-free $4 \times 2$ free-module Lagrangian + single-lens cyclotomic reduction (`KaroubiFreeLagrangian.lean`, `SingleLensFullExclusion.lean`) covering both odd primes and $p = 2$, isolating the classical surgery interface in `SingleLensPoincareTailSpec`.
