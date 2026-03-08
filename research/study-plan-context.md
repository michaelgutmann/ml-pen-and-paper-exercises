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

**1E. Daily Practice System**

The daily practice is structured around two adaptive quizzes, recommended reading,
coding exercises, conceptual focus, and a daily learning artifact. The quizzes
enforce honest feedback under time pressure; the rest builds depth.

#### Two Adaptive Quizzes (30 minutes each)

**Quiz 1: Morning — Foundations Drill**
Timed, 30 minutes. Starts basic and adapts upward based on accuracy. The time
limit is the point — it forces retrieval under pressure and exposes what you
actually know vs. what you think you know.

Question types (mixed within each quiz):
- **Recall** (warm-up, ~5 min): Definitions, formulas, standard results.
  "Write the KL divergence between two Gaussians." "State the data processing
  inequality." Start at textbook level — if you can't produce these cold, the
  later material won't stick.
- **Compute** (~10 min): Small numerical/symbolic problems done by hand.
  "Compute the eigenvalues of [[2,1],[1,2]]." "What is the entropy of a
  coin with p=0.3?" "Derive the gradient of cross-entropy loss w.r.t. logits."
  These are the pen-and-paper core.
- **Connect** (~10 min): Bridge questions that link two topics.
  "How does the Fisher information matrix relate to the Hessian of the
  log-likelihood? Show it." "The softmax function is a Boltzmann distribution.
  What plays the role of temperature in a transformer's attention?"
- **Debug** (~5 min): Spot the error in a derivation or code snippet.
  "This gradient computation has an error. Find it." "This proof that KL
  divergence is symmetric is wrong. Where?"

Adaptive logic:
- Track accuracy per topic and question type over a rolling 7-day window
- If accuracy > 85% on a topic, escalate difficulty or introduce connections
  to new topics
- If accuracy < 60% on a topic, drop back to fundamentals and increase
  frequency of that topic
- New topics enter at recall level and must reach >70% before compute
  questions appear

**Quiz 2: Evening — Integration & Application**
Timed, 30 minutes. Focuses on applying the day's learning and connecting it
to the broader project. More open-ended than the morning quiz but still timed.

Question types:
- **Apply** (~10 min): "You have a 3-layer MLP with ReLU activations. Sketch
  (describe) what the pullback metric looks like at a ReLU kink. What happens
  to the Jacobian?" "Given this loss curve [description], what phase of training
  is this? What thermodynamic analogue applies?"
- **Predict** (~10 min): "If you increase dropout rate, what happens to the
  effective temperature of training? Why?" "What would you expect the curvature
  of the activation manifold to look like at a layer where superposition is
  occurring?"
- **Critique** (~10 min): Given a short passage from a paper or blog post,
  identify an unstated assumption, a potential failure mode, or an alternative
  explanation. This builds the critical reading muscle.

#### Recommended Reading (15–30 min/day)

Assigned daily based on current phase and quiz performance. Not passive reading —
each assignment comes with 1–2 specific extraction questions:

- "Read Cover & Thomas §2.4. What is the relationship between conditional
  entropy and mutual information? Write the chain rule without looking."
- "Read the first 3 pages of Sohl-Dickstein et al. (2015). What thermodynamic
  process does the forward diffusion correspond to? What is being 'cooled'?"
- "Skim Trefethen & Bau Chapter 4. Why does the condition number matter for
  computing Jacobians numerically?"

Reading is sequenced to stay ~1 day ahead of quiz content, so the morning
quiz tests yesterday's reading.

#### Coding Exercise (30–60 min/day)

One focused implementation task per day. Small enough to finish, concrete enough
to test. These build the repository incrementally.

Examples by phase:
- **Month 1**: "Implement SVD from scratch using power iteration. Compare to
  numpy.linalg.svd on a 5×5 matrix. Plot the singular values."
- **Month 2**: "Implement KL divergence for discrete distributions. Verify
  KL(p‖q) ≠ KL(q‖p) on a concrete example. Compute both and explain
  geometrically why they differ."
- **Month 3**: "Implement a single attention head from scratch in PyTorch.
  Compute the Jacobian of the output w.r.t. the input using autograd."
- **Month 4**: "Compute the pullback metric J^T J for a 2-layer MLP at a
  specific input point. Visualize the metric ellipsoid."
- **Month 8**: "Extract residual stream activations from GPT-2 Small for 100
  prompts. Compute pairwise distances under Euclidean vs. pullback metric.
  Do the rankings change?"

Each exercise has:
- A **verification criterion** (numerical test, plot to produce, or comparison
  to library output)
- A **reflection prompt** ("What surprised you? What broke? What would you do
  differently?")

#### Conceptual Focus (15 min/day)

One concept per day, explored in a short written reflection (3–5 sentences).
No time pressure. The goal is depth, not breadth.

Format: "Today's concept: [X]. In your own words, explain it to someone who
knows the prerequisites but hasn't seen this specific idea. Then state one
thing you're uncertain about."

Examples:
- "Today's concept: the residual stream as the central object in a transformer."
- "Today's concept: why the partition function is intractable and what that
  forces us to do."
- "Today's concept: the difference between a coordinate chart and the manifold
  itself."
- "Today's concept: what 'superposition' means in the context of neural network
  representations, and how it differs from the quantum mechanics usage."

These accumulate into a personal glossary/wiki that serves as a reference
and reveals conceptual gaps over time.

#### Daily Learning Artifact

At the end of each day, produce a single structured artifact that summarizes
the day's learning. This is the accountability mechanism and the long-term
record.

Format (keep it short — 10 minutes max to write):

```
## Day [N] — [Date]

### Quiz Performance
- Morning: [score]/[total], [topics covered], [weakest area]
- Evening: [score]/[total], [topics covered], [weakest area]

### What I Built
[One sentence: what the coding exercise produced]

### Key Insight
[One sentence: the most important thing learned today]

### Uncertainty
[One sentence: something I'm still confused about or want to revisit]

### Tomorrow's Focus
[One sentence: what the adaptive system recommends, or what I want to prioritize]
```

These artifacts serve three purposes:
1. **Spaced repetition fuel**: The "Uncertainty" field feeds back into quiz
   generation — unresolved questions return as quiz items within 3 days
2. **Progress tracking**: Plot quiz scores over time by topic to see learning
   curves and plateaus
3. **Portfolio**: After 6 months, this is a dated record of exactly what you
   know and how you learned it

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

## Thermodynamic Connections to ML (Priority Thread)

The statistical mechanics ↔ machine learning correspondence is deeper than analogy.
Many ML constructs are literally thermodynamic objects, and exercises should make
this explicit for physics-trained learners.

### Exact Correspondences
- **Softmax is a Boltzmann distribution.** The logits are energies, temperature is the
  inverse scaling parameter. Exercise: derive softmax from the maximum entropy principle
  subject to mean energy constraints. Show that label smoothing corresponds to raising
  temperature.
- **The loss function is a free energy.** Cross-entropy loss = expected energy − entropy
  of the predictive distribution. The ELBO in VAEs is literally a variational free energy.
  Exercise: derive the ELBO starting from the Helmholtz free energy F = E − TS, making
  the partition function ↔ marginal likelihood identification explicit.
- **KL divergence is a free energy difference.** KL(q‖p) = F_q − F_p when p is the
  Boltzmann distribution. Exercise: prove this and show that variational inference is
  equivalent to minimizing free energy over a restricted family of distributions.
- **The partition function is the normalizing constant.** Z = ∫ exp(−E(x)/T) dx appears
  in energy-based models, Boltzmann machines, and any unnormalized model. Exercise:
  connect the intractability of Z to the motivation for contrastive divergence, NCE,
  and score matching — all of which avoid computing Z.

### Deep Structural Parallels
- **Gradient descent as cooling.** Learning rate ↔ temperature. Simulated annealing
  makes this literal. SGD noise ↔ thermal fluctuations. Exercise: derive the Langevin
  dynamics interpretation of SGD with noise, showing that SGD samples from a Gibbs
  distribution over parameters at an effective temperature proportional to
  learning_rate × batch_noise_variance.
- **Sharp vs flat minima as phase structure.** Low-temperature (small lr) → sharp minima,
  high-temperature (large lr) → flat minima. The PAC-Bayes generalization bound connects
  flatness to generalization, analogous to how entropy favors macrostates with many
  microstates. Exercise: compute the Hessian spectrum at a minimum and relate its trace
  to the "temperature" at which the system would escape that basin.
- **Batch normalization as a thermostat.** Maintains activation statistics (analogous to
  an intensive thermodynamic variable) despite changing parameters. Exercise: derive
  batch norm's forward pass and show how it constrains the first two moments of the
  activation distribution, analogous to a canonical ensemble constraint.
- **Dropout as quenched disorder.** Randomly zeroing units is analogous to quenched
  random fields in spin systems. The training objective is an annealed average over
  dropout masks. Exercise: show that dropout training minimizes an upper bound on the
  quenched free energy, and connect this to ensemble averaging.

### Phase Transitions in Training
- **Grokking as a phase transition.** Sudden generalization after prolonged memorization
  resembles a first-order phase transition. The order parameter is test accuracy.
  Exercise: train a small model on modular arithmetic, plot train/test loss, and identify
  the critical point. Compute a "specific heat" analogue (variance of loss) near the
  transition.
- **Loss of plasticity.** As training progresses, the effective dimensionality of the
  gradient can collapse — analogous to freezing. Exercise: track the rank of the gradient
  covariance matrix during training and relate it to the system's "degrees of freedom."
- **Double descent as non-monotonic phase behavior.** The test error curve (as a function
  of model size or training time) is non-monotonic, reminiscent of re-entrant phase
  transitions. Exercise: reproduce double descent on a simple model and plot it as a
  "phase diagram" in the (model_size, training_time) plane.

### Information-Theoretic ↔ Thermodynamic Bridge
- **Fisher information as susceptibility.** The Fisher information matrix is the second
  derivative of KL divergence (a free energy difference), analogous to how susceptibility
  is the second derivative of free energy with respect to an external field. Exercise:
  derive the Fisher information for an exponential family and show it equals the variance
  of the score (fluctuation-response relation).
- **The data processing inequality as the second law.** Information (negative entropy)
  cannot increase under processing, just as entropy cannot decrease in an isolated system.
  Exercise: prove the DPI from the chain rule of mutual information, then show that each
  layer of a neural network can only lose information about the input (with caveats about
  deterministic invertible layers).
- **Maximum entropy as equilibrium.** The maximum entropy distribution subject to
  constraints is the Boltzmann distribution — this is both the second law and the
  foundation of exponential family models. Exercise: derive the Boltzmann distribution
  from MaxEnt, then show that logistic regression, softmax classification, and Boltzmann
  machines all fall out as special cases.

### Key Resources for This Thread
- **Roberts & Yaida, The Principles of Deep Learning Theory** — Field-theoretic approach
  explicitly for physicists. The primary reference for connecting stat mech to neural
  network theory.
- **Bahri et al., "Statistical Mechanics of Deep Learning" (Annual Review of Condensed
  Matter Physics, 2020)** — Survey of the stat mech ↔ deep learning connection.
- **Mezard & Montanari, Information, Physics, and Computation** — The statistical physics
  of inference. Covers replica method, belief propagation, phase transitions in random
  constraint satisfaction. Advanced but deeply relevant.
- **Nishimori, Statistical Physics of Spin Glasses and Information Processing** — Classic
  reference for the physics of disordered systems applied to learning.
- **Sohl-Dickstein et al., "Deep Unsupervised Learning using Nonequilibrium
  Thermodynamics" (2015)** — The original diffusion model paper. Literally frames
  generative modeling as nonequilibrium thermodynamics. Exercise: work through the
  forward (diffusion) and reverse (denoising) processes as heating and cooling.

---

## Implications for Exercise Design

Exercises in this repo should:
1. Build from accessible foundations (Strang-level) toward research-grade tools
2. Emphasize computation alongside theory — "implement, then verify"
3. Connect threads explicitly (e.g., Fisher metric ↔ KL divergence ↔ pullback metric)
4. Include "where does this break down?" questions to build critical thinking
5. Support the Phase 1 mathematical foundations that are durable regardless of ML paradigm shifts
6. **Make thermodynamic connections explicit** — every time a free energy, partition function, or entropy appears in an ML context, include a sub-question that identifies the thermodynamic analogue and asks the student to check whether the correspondence is exact or merely suggestive
7. **Use physics notation alongside ML notation** — e.g., show both β (inverse temperature) and 1/T alongside the softmax temperature parameter, so physics-trained students can leverage existing intuition
