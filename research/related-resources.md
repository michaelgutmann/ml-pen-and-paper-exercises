# Related Resources for Potential New Topics

Research compiled for extending the pen-and-paper exercises collection.

## Existing Coverage in This Repo

The repo already covers foundational topics that serve as prerequisites:
- Variational inference, sampling, unnormalized models
- Score matching for exponential families (`topics/model-based-learning.tex`)
- Michael Gutmann is a co-inventor of NCE, so contrastive learning is a natural extension

---

## Transformers / Attention

### Pen-and-Paper Exercises
- **AI by Hand** — Worksheet-style exercises walking through attention, positional encoding, etc. by hand with small numeric examples. Closest match to this repo's format for transformers.
- **Jurafsky & Martin, Speech and Language Processing (3rd ed., Ch. 10)** — Exercises on self-attention computation, multi-head attention. Free online draft.

### Course Materials with Analytical Components
- **Stanford CS224N** — Homework includes deriving attention gradients, proving properties of softmax attention. Some solutions available.
- **CMU 11-711/11-747** — Advanced NLP courses with mathematical exercises on transformer architectures.

### Reference Derivations
- **Jay Alammar's "The Illustrated Transformer"** — Visual walkthrough, not exercises, but useful for creating them.
- **Lilian Weng's "The Transformer Family"** blog post — Comprehensive mathematical treatment.
- **Phuong & Hutter, "Formal Algorithms for Transformers" (arXiv 2207.09238)** — Pseudocode-level formalization of transformer components. Good source for deriving exercises.

---

## Reinforcement Learning

### Pen-and-Paper Exercises with Solutions
- **Sutton & Barto, "Reinforcement Learning: An Introduction" (2nd ed.)** — Gold standard. Extensive exercises with community-maintained solutions (e.g., ShangtongZhang/reinforcement-learning-an-introduction on GitHub).
- **David Silver's UCL RL Course** — Problem sheets ("Easy 21" assignment) with analytical components.

### Course Materials
- **Stanford CS234** — Homework with both analytical and coding components. Some solutions circulate.
- **Berkeley CS285 (Deep RL)** — Homework includes policy gradient derivations, value function approximation proofs.
- **Emma Brunskill's Stanford CS234 assignments** — Include Bellman equation derivations, policy evaluation convergence proofs.

---

## Diffusion Models / Score Matching

### Course Materials with Exercises
- **Ernest Ryu's "Generative AI and Foundation Models" (Seoul National University)** — [ernestryu.com/courses/FM.html](https://ernestryu.com/courses/FM.html) — 30% homework + 40% final exam. Mathematical depth matches this repo's style. Covers denoising score matching, Ornstein-Uhlenbeck, SDEs.
- **Stanford CS236 (Deep Generative Models)** — [deepgenerativemodels.github.io](https://deepgenerativemodels.github.io/) — Lecture 13 on score-based models. Homework with analytical components. Unofficial solutions: [Subhajit135/CS236_DGM](https://github.com/Subhajit135/CS236_DGM).
- **UW CSE 599 (Generative Models, Autumn 2020)** — Mix of analytical and computational exercises. Reading list includes Yang Song's score-based SDE paper.

### Self-Contained Mathematical References
- **MIT 6.S184: Introduction to Flow Matching and Diffusion Models** — [diffusion.csail.mit.edu](https://diffusion.csail.mit.edu/) — Self-contained from first principles (SDEs, ODEs, score functions). Lecture notes PDF suitable for working through derivations.
- **Columbia Tutorial (Tang & Zhao)** — [columbia.edu/~wt2319/DMTut.pdf](http://www.columbia.edu/~wt2319/DMTut.pdf) — Proofs sketched for most results. Statistical focus.
- **Yang Song's Blog** — [yang-song.net/blog/2021/score/](https://yang-song.net/blog/2021/score/) — Exceptionally clear walkthrough of the mathematics.

### Existing Coverage in This Repo
- Score matching for exponential families is already covered in `topics/model-based-learning.tex` — a natural foundation for extending to diffusion models.

---

## Normalizing Flows

### Exercises
- **Eric Jang's Tutorial — Distributions and Determinants** — [blog.evjang.com/2018/01/nf1.html](https://blog.evjang.com/2018/01/nf1.html) — Explicit exercises (PReLU as bijector, inverse log-det Jacobians).
- **Stanford CS236 — Flow Lectures 7 & 8** — [Lecture 7 PDF](https://deepgenerativemodels.github.io/assets/slides/cs236_lecture7.pdf), [Lecture 8 PDF](https://deepgenerativemodels.github.io/assets/slides/cs236_lecture8.pdf) — Change-of-variables, Jacobian determinants, composability.

### Survey Papers (Derivation-Heavy)
- **Papamakarios et al., "Normalizing Flows for Probabilistic Modeling and Inference" (JMLR)** — [jmlr.org/papers/volume22/19-1028/19-1028.pdf](https://jmlr.org/papers/volume22/19-1028/19-1028.pdf) — 64-page survey. Detailed derivations of coupling layers, autoregressive flows, residual flows.
- **Kobyzev et al., "Normalizing Flows: An Introduction and Review"** — [arXiv 1908.09257](https://arxiv.org/pdf/1908.09257)

### Blog References
- **Lil'Log — Flow-based Deep Generative Models** — [lilianweng.github.io/posts/2018-10-13-flow-models/](https://lilianweng.github.io/posts/2018-10-13-flow-models/) — Derivations of NICE, RealNVP, Glow.
- **Stanford CS236 Course Notes on Flows** — [deepgenerativemodels.github.io/notes/flow/](https://deepgenerativemodels.github.io/notes/flow/)

---

## Contrastive Learning / NCE

### Direct Connection to This Repo
- Michael Gutmann co-invented NCE (Gutmann & Hyvarinen, 2010). The repo already covers unnormalized models and score matching, making contrastive learning a natural extension.

### Course/Tutorial Materials
- **Neuromatch Academy** — Exercise-based tutorials with discussion questions on generative models.
- **Cornell CS 6784/6785 (Deep Generative Models, Kuleshov)** — Covers contrastive methods with analytical homework components.

---

## Gap Analysis

There is **no single pen-and-paper exercise collection with detailed solutions** for:
- Diffusion models
- Normalizing flows
- Contrastive learning
- Transformers/attention

...that matches the quality and format of this repo. This is a real gap in the educational landscape. Students currently stitch together derivations from blog posts, surveys, and course notes. Extending this repo could fill that void.
