# Study Plan Context: Physics-to-Interpretability Pipeline

This document captures the broader learning trajectory that motivates extending
the pen-and-paper exercises collection. It represents a self-study plan for
someone with a physics BS moving toward ML interpretability research, with
emphasis on geometric and information-theoretic approaches.

The exercise design should support learners at various points along this path.

---

## Book Recommendations by Thread

### Linear Algebra
1. **Strang, Introduction to Linear Algebra** — Floor level. Focus on computation problems, not just proofs. Geometric intuition for fundamental subspaces matters for thinking about directions in activation space.
2. **Trefethen & Bau, Numerical Linear Algebra** — Bridge to computation. Changes how you think about algorithms as operating on geometric objects rather than arrays of numbers. Underappreciated.
3. **Kolda & Bader, "Tensor Decompositions and Applications" (SIAM Review)** — For tensor extension. More useful than any textbook; self-contained and directly applicable.

### Calculus and Differential Geometry
1. **Hubbard & Hubbard, Vector Calculus, Linear Algebra, and Differential Forms** — Treats everything in terms of maps between spaces from the start. Sets up differential geometry naturally. Differential forms connect to pullbacks.
2. **do Carmo, Differential Geometry of Curves and Surfaces** — Strang-level entry for diff geo. Builds intuition in 2D/3D before abstraction.
3. **Lee, Introduction to Smooth Manifolds** — Standard graduate text. Dry without do Carmo intuition first.
4. **Lee, Riemannian Manifolds: An Introduction to Curvature** — Key chapters: metrics, connections, geodesics, curvature. Christoffel symbols and Riemann tensor must be computable, not just definable.

### Information Theory
1. **Cover & Thomas, Elements of Information Theory** — The Strang of the field. Focus on chapters 2 (entropy, mutual information), 3 (AEP), and KL divergence material. Skip channel coding unless interested.
2. **MacKay, Information Theory, Inference, and Learning Algorithms** — Bridges to ML more explicitly. Free online. Probabilistic thinking that connects information theory to what neural networks actually do.

### Information Geometry
- No true Strang-level book exists (a problem and an opportunity for exercises).
- **Amari, Information Geometry and Its Applications** — Canonical reference, but assumes substantial diff geo background. Read after do Carmo → Lee sequence.
- **Murray & Rice, Differential Geometry and Statistics** — More accessible entry. Fisher metric and its meaning without full Amari machinery.
- **Nielsen's survey papers on information geometry (arXiv)** — Good orientation before committing to a 400-page book.

### Probability and Statistics
1. **Blitzstein & Hwang, Introduction to Probability** — Genuinely good at Strang level. Well-designed exercises.
2. **Wasserman, All of Statistics** — Compact reference for statistical methodology: hypothesis testing, confidence intervals, bootstrap, basic Bayesian inference.
3. **Pearl, The Book of Why** → **Pearl, Causality** — Conceptual framework first, then do-calculus.
4. **Hernán & Robins, Causal Inference: What If** — Freely available, more practical alternative.

### Machine Learning
1. **Bishop, Pattern Recognition and Machine Learning** — Strang-level ML textbook. Bayesian outlook, connects to probability and information theory.
2. **Zhang et al., Dive into Deep Learning (d2l.ai)** — Free, interactive, implementation-first. Not deep on theory but gets you training models fast.

### Programming
- No textbook. JAX/PyTorch official docs and tutorials.
- **TransformerLens**: Neel Nanda's tutorials and ARENA curriculum.

### Physics Connections
- **Roberts & Yaida, The Principles of Deep Learning Theory** — Connects physics to neural networks. Explicitly for physicists entering ML. Field-theoretic approach.
- **Watanabe, Algebraic Geometry and Statistical Learning Theory** — Primary source for singular learning theory. Hard. Start with Alignment Forum summaries.

---

## Phased Syllabus Overview

### Phase 1: Durable Foundations (Months 1–6)
Skills that remain valuable regardless of how the field evolves.

**1A. Mathematical Foundations**
- Linear algebra reactivation (eigendecomposition, SVD, spectral theory, matrix norms, PD matrices)
- Tensor algebra and multilinear maps (from GR background)
- Differential geometry refresh (manifolds, tangent spaces, Jacobian as linear map, pullback metric, Christoffel symbols, geodesics, curvature)
- Probability and information theory (entropy, KL divergence, mutual information, data processing inequality)
- Statistics (hypothesis testing, confidence intervals, effect sizes, multiple comparisons, bootstrap, permutation tests, causal inference basics)

**1B. Programming (Months 1–3)**
- Python/PyTorch (implement math from 1A)
- einops/einsum fluency
- Git, reproducible experiments

**1C. ML Foundations (Months 2–5)**
- Backpropagation from scratch
- Loss landscapes, gradient descent as flow
- Transformer architecture (attention, residual stream, MLP blocks, layer norm)
- Train GPT-2 Small from scratch

**1D. Research Reading and Communication**
- 2–3 papers/week with structured summaries
- Community engagement (Mech Interp Discord, EleutherAI, Alignment Forum)
- Writing practice (blog posts/notes on implementations)

**1E. Daily Practice: Morning Quiz Agent**
- 3–5 questions daily, 2 min each, tracked over time
- Definitional, connection, and implementation questions
- Spaced repetition with variation

### Phase 2: Interpretability Core (Months 7–12)

**2A. Mechanistic Interpretability Tooling (Months 7–9)**
- TransformerLens and NNsight
- Sparse autoencoders (train on GPT-2 Small, understand limitations)
- Circuit analysis (replicate induction heads)

**2B. Information Geometry (Months 8–11)**
- Pullback metric: g = JᵀJ, implement for simple maps then transformer layers
- Fisher information matrix as Riemannian metric on statistical manifold
- Curvature computation and approximation (Hutchinson's trace estimator, random projections)

**2C. Motivated Reasoning Literature (Months 9–12)**
- CoT faithfulness (Lanham et al.)
- Biased reasoning (Turpin et al.)
- Sycophancy datasets and representation engineering
- "When Models Manipulate Manifolds" (Gurnee et al.)

**2D. Lean Introduction (Months 10–12)**
- Lean 4 casually, Natural Number Game, formalize simple diff geo statements

### Phase 3: Research Execution (Months 13–18)

**3A. The Experiment (Months 13–16)**
- Dataset: paired factual vs sycophancy-inducing prompts
- Geometric measurement: layer-by-layer trajectories, pullback metric, curvature
- Central hypothesis: motivated reasoning trajectories show geometric signatures

**3B. Controls and Rigor (Months 15–17)**
- Compare against simpler baselines (cosine similarity, PCA, activation norms)
- Multiple comparisons corrections
- Replication across architectures
- Effect sizes, not just p-values

**3C. Writeup (Months 16–18)**
- Positive or negative results written up rigorously
- Target: Alignment Forum → ICML/NeurIPS workshops → ICLR

---

## Falsification Milestones

| Month | Milestone |
|-------|-----------|
| 6 | Reimplement a published interpretability result, understand every math step, explain in geometric and information-theoretic terms |
| 10 | Read new interpretability paper cold, follow math, reproduce key claims, identify questionable assumptions |
| 14 | Compute pullback metric on transformer activation space, produce curvature measurements along layer trajectories, compare across prompt categories |
| 18 | Preprint, meaningful open-source tool, or course syllabus demonstrating original synthesis |

---

## Where Physics Transfers (and Where It Doesn't)

### Directly Transferable
- Tensor calculus → multilinear maps, pullback metrics, Jacobians
- Riemannian geometry from GR → metrics on activation spaces, geodesics, curvature
- Statistical mechanics → loss landscapes, phase transitions, temperature/learning-rate
- Partition functions → softmax as Boltzmann distribution, free energy → variational inference
- Perturbation theory → sensitivity analysis of activations
- Symmetry/conservation laws → equivariant architectures

### Partially Transferable (Caution)
- Field theory → wide network limits (formalism maps, intuition can mislead)
- Renormalization group → layer-by-layer coarse-graining (suggestive but not tight)
- Thermodynamic vs information-theoretic entropy (same math, different meaning)

### Not Transferable (Watch for Motivated Reasoning)
- Elegance as guide (neural networks have no obligation to be elegant)
- Conservation laws as default (information is not conserved like energy)
- Assuming continuity (discrete layers, ReLU, phase transitions)

---

## Month 1 Shelf
- Strang (skim/refresh)
- Trefethen & Bau (start)
- Cover & Thomas (chapters 2–3)
- d2l.ai (start)
- JAX/PyTorch documentation

> "The danger with a big book list is that reading becomes a substitute for doing.
> Every book on this list is in service of something you're implementing."

---

## Implications for Exercise Design

Exercises in this repo should:
1. Build from accessible foundations (Strang-level) toward research-grade tools
2. Emphasize computation alongside theory — "implement, then verify"
3. Connect threads explicitly (e.g., Fisher metric ↔ KL divergence ↔ pullback metric)
4. Include "where does this break down?" questions to build critical thinking
5. Support the Phase 1 mathematical foundations that are durable regardless of ML paradigm shifts
