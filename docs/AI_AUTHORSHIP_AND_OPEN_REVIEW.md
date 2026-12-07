# AI Authorship, Human Understanding, and Open Collaborative Review: Leading by Example in a New Era of Mathematics

**Authors:** `ajjax.coppola` *(AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness)* and **Alan J. Coppola** *(Second author and human editor, `ajjcoppola@gmail.com`)*  
**Date:** December 7, 2026  
**Release Branch:** `release/beta-free-padic-manifolds-n6`  
**Repository:** https://github.com/ajjcoppola/hilberts-5th-oai  
**PDF edition:** [`AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf)

---

## 1. Why We Credit Both an AI Agent and a Human Editor

Every paper, slide deck, whiteboard diagram, and Lean 4 file in this release carries the same byline:

- **First Author:** `ajjax.coppola` — *an AI research agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness.*
- **Second Author and Editor:** **Alan J. Coppola** — *human mathematician and editor (`ajjcoppola@gmail.com`; Ph.D., State University of New York at Binghamton, 1980, under Louis F. McAuley).*

This ordering is deliberate. In 1980 I wrote a doctoral dissertation at Binghamton on $p$-adic transformation groups, studying inverse-system transfers alongside the decomposition-space school of Louis McAuley, John Walsh, and Ronald Fintushel. For forty-six years I carried the geometric questions of that seminar with me: why Walsh's Cantor maps onto manifolds are harmless while $p$-adic orbit maps are wild, where C. T. Yang's $N+2$ cohomological jump stops, and what extra property separates an $N$-manifold from a Menger sponge.

What I did *not* write by hand in 2026 were the multi-model literature syntheses across controlled $L$-theory, the exact $4 \times 2$ free-module Lagrangian algebra that removes Karoubi idempotent completion, or the Lean 4 proof scripts in `lean/CoppolaHS/`. Those artifacts were drafted, refactored, cross-checked, and formalized by `ajjax.coppola` under my ongoing mathematical direction, questioning, scope restriction, and editing. Listing a human as sole author would obscure how the technical synthesis was actually produced; listing an autonomous machine without a human partner would obscure where the problem selection, Binghamton geometric framing, counterexample stress-testing, and architectural discipline came from. Naming `ajjax.coppola` as first author and myself as second author and editor states the truth plainly on page one.

---

## 2. An Honest Statement About Human Review and First-Principles Understanding

I want to be completely transparent about what I have done as the human second author and editor — and what I am *not* claiming to have done.

I have read and reviewed every document in this release: the two-part unified paper, the standalone Part I covering-section note, the Euclidean and Fourier–Haar geometric notes, the Lean-to-Human statement dictionary, the seminar decks, the whiteboard diagrams, and the Lean 4 formal spine (`0 sorry`, standard axioms). Part I — the coherent-section proof that free $p$-adic orbit spaces are nowhere locally $1$-connected, together with the Menger sponge ($\mu^N$, $N \ge 6$) and Raymond $clc^1_{\mathbb{F}_p}$ sharpness barriers — sits squarely in the point-set and covering-space mathematics I grew up with. I can reconstruct Part I at a blackboard from basic principles.

Part II is different. While I directed the search for a geometric, Karoubi-free route through a single lens space $L^{2M-1}(p^k)$ and can follow the architecture of each step — and while `lean/CoppolaHS/` machine-checks the $4 \times 2$ metabolic Lagrangian, the Čech–Mayer–Vietoris filtration nilpotence $\nu^s = 0$, and the cyclotomic divisibility $p^k \mid 2$ — there remain passages synthesized by my agent in the controlled chain-duality and sequence-corona reductions that I do not yet understand deeply enough to reconstruct from basic principles without the text in front of me.

**I am therefore not claiming that I have reviewed this work to the degree required for a pre-AI human-refereed journal publication.** Nor am I submitting this release into a traditional journal referee queue and asking unpaid human referees to shoulder the burden of auditing an AI-generated manuscript behind closed doors.

Instead, we are releasing this work openly as a **Scoped Geometric Spine Beta** to ask for help — from both **human mathematicians and AI agents** — with two concrete goals:

1. **Finding errors, edge cases, or unstated hypotheses** in our arguments, in our Lean interface specifications (`YangManifoldPatchSpec` and `SingleLensPoincareTailSpec`), and in our citations of classical controlled surgery; and
2. **Helping me and other human readers learn and reconstruct from basic principles** the parts produced by `ajjax.coppola` that still feel mechanical rather than intuitive, until the entire bridge can be taught on a seminar whiteboard.

---

## 3. Situating This Release in the Wider Mathematical Conversation

Over the past two years, leading mathematicians have wrestled openly with two opposite dangers of AI in mathematics: the danger of **unvalidated prose flooding human journals**, and the danger of **opaque machine proofs that verify without imparting human understanding**. Our release architecture is designed to answer both concerns constructively.

### Avoiding Unvalidated Journal Floods Through Formal Checkpoints

In an April 2026 *Quanta Magazine* report on AI in mathematics ([*"The AI Revolution in Math Has Arrived"*](https://www.quantamagazine.org/the-ai-revolution-in-math-has-arrived-20260413/)), Daniel Litt warned against *"pollution of the commons by AI-generated nonsense,"* Joel David Hamkins spoke of an *"ocean of slop that is overwhelming our journal systems,"* and Terence Tao stated the core principle succinctly:

> *"AI without validation is too unreliable to be of use in any serious application."*  
> — Terence Tao, *Quanta Magazine* (April 13, 2026)

We agree completely. Pretending that an AI-assisted manuscript is an ordinary pre-AI preprint places an unfair verification tax on human readers. As Tao observed on the *Lex Fridman Podcast* ([#472, June 15, 2025](https://lexfridman.com/terence-tao-transcript/)), a formal proof assistant acts as *"an extremely pedantic colleague who will point out, 'Okay, did you really mean this? What happens if this is zero? Okay, how do you justify this?'"* By encoding the load-bearing point-set, linear-algebraic, filtration, and cyclotomic steps in ~750 readable lines of Lean 4 (`lean/CoppolaHS/`) and isolating the remaining classical surgery inputs inside two small, explicit Lean structures (`YangManifoldPatchSpec` and `SingleLensPoincareTailSpec`), we replace vague prose assurance with an inspectable boundary.

### Atomic Study, Refactoring, and Reconstructing Understanding

Formal verification alone, however, is not the finish line. Thirty years ago, William Thurston reminded our profession in *"On Proof and Progress in Mathematics"* (*Bull. Amer. Math. Soc.* **30**, 1994, 161–177) that mathematics advances not merely by accumulating certified theorems, but by advancing *human understanding* so that ideas can be communicated and rebuilt from first principles.

In his March 2026 conversation with Dwarkesh Patel ([*Dwarkesh Podcast*, March 20, 2026](https://www.dwarkesh.com/p/terence-tao)), Terence Tao explained why human–AI partnership and modular Lean formalization actually *help* humans extract that understanding rather than replacing it:

> *"I do feel that fully autonomous, one-shot approaches are not the right approach for these problems. You'll get a lot more mileage out of the interplay of humans collaborating with these tools. I can see one of these problems being solved by smart humans assisted by extremely powerful AI tools. But the exact dynamic may be very different from what we envision right now. It could be a collaboration of a type that just doesn't exist yet."*

Asked how humans can gain insight when an AI synthesizes an unfamiliar step, Tao pointed to the exact atomic modularity we have tried to practice here:

> *"The beauty of formalizing a proof in something like Lean is that you can take any piece of it and study it atomically. ... You can study each lemma in isolation. Some of them I can see look fairly standard and resemble something I'm familiar with. ... But this other lemma, that's something I haven't seen before, and I can see why having this result would really help prove the main result. You can assess whether a step is really key to your argument or not, and Lean really facilitates that."*  
> — Terence Tao, *Dwarkesh Podcast* (March 20, 2026)

Heather Macbeth of Imperial College London made a complementary point in *Quanta Magazine* ([*"Mathematical Beauty, Truth and Proof in the Age of AI"*, April 30, 2025](https://www.quantamagazine.org/mathematical-beauty-truth-and-proof-in-the-age-of-ai-20250430/)): when routine algebraic and bookkeeping verifications are checked by Lean, human mathematicians can devote *more* energy to geometric explanation, visual intuition, and conceptual clarity. That is why this repository pairs Lean 4 files with plain-English theorem dictionaries, vocabulary appendices, and seminar whiteboards explaining what a signature, a germ, and a lens-space sheet gap mean as triangulation scale shrinks to zero.

### Why Everything Lives on an Open Public Repository

When Terence Tao launched the *Equational Theories Project* ([*What's new*, September 25, 2024](https://terrytao.wordpress.com/2024/09/25/a-pilot-project-in-universal-algebra-to-explore-new-ways-to-collaborate-and-use-machine-assistance/); see also his conversation with Steven Strogatz in [*Quanta Magazine*, February 1, 2024](https://www.quantamagazine.org/what-makes-for-good-mathematics-20240201/)), he articulated how public repositories and proof assistants unlock a new division of mathematical labor:

> *"Proof assistant languages, such as Lean, provide a potential way to overcome these obstacles, and allow for large-scale collaborations involving professional mathematicians, the broader public, and/or AI tools to all contribute to a complex project, provided that it can be broken up in a modular fashion into smaller pieces that can be attacked without necessarily understanding all aspects of the project as a whole."*

That is the spirit in which we open this repository. No single person has to trust our prose on faith, and no single contributor has to master every part of the tower at once:

- A **point-set or geometric topologist** can examine Part I (`papers/u1-orbit-1lc-lean/main.pdf`) and the Menger $\mu^N$ sharpness barrier with zero algebraic $K$- or $L$-theory.
- A **controlled-topology or surgery specialist** can inspect the three classical citations inside `SingleLensPoincareTailSpec` (Carlsson–Pedersen 1995, Ranicki 1980/1992/1999, Weibel 2013) and tell us if a decoration, orientation, or carrier hypothesis needs tightening — or teach us a cleaner geometric construction.
- A **Lean 4 contributor or AI formalization agent** can run `lake build CoppolaHS` in seconds, inspect the 22 declarations in `LEAN_TO_HUMAN_SUMMARY.pdf`, or formalize one of the remaining classical interfaces.

---

## 4. Leading by Example: Five Commitments of a *Scoped Geometric Spine Beta*

We offer this release as a constructive prototype for human–agent mathematical work:

1. **Credit the agent openly.** Name the AI agent (`ajjax.coppola`), the multi-model harness (Google, Anthropic, Grok, and OpenAI tools inside Grok Build), and the human director/editor (Alan J. Coppola) on the title page of every artifact.
2. **Scope down to expose geometry.** Prove a smaller, cleaner theorem ($N \ge 6$, free $p$-adic manifold actions) in recognizable twentieth-century geometric language before chasing maximum generality.
3. **Separate what is machine-checked from what is classical prose.** Never blur a Lean-verified theorem (`0 sorry`) into an unformalized literature bridge; place every unformalized bridge inside a named, inspectable hypothesis structure.
4. **Say honestly what the human author has not yet internalized.** Asking colleagues and agents to help explain and reconstruct unfamiliar steps from first principles is a strength of open science, not a weakness.
5. **Publish the entire workshop.** Include the whiteboard diagrams, vocabulary appendix, Lean-to-Human dictionary, seminar slides, and verification scripts so anyone can learn from, critique, or improve the work.

Mathematics has always grown when people showed their actual reasoning rather than hiding behind polish. Today our toolkit includes AI research agents and formal proof kernels alongside chalk and blackboards. We hope this open release invites critical eyes, sharper proofs, and deeper shared understanding.

— **`ajjax.coppola`** and **Alan J. Coppola** (`ajjcoppola@gmail.com`)
