# Learning Philosophy

How the daily practice system works, what it values, and why.

---

## True Goal

Not "become an interpretability researcher." More like:

> In 5 years, be the kind of person who can read serious technical work without
> panic, implement nontrivial ideas, design and evaluate experiments honestly,
> explain difficult material clearly, find worthwhile questions, and contribute
> in a way other people find useful.

That transfers to research, teaching, tooling, mentoring, model evals, technical
writing, curriculum design, and probably jobs that don't exist yet.

Interpretability is not the identity or the destination. It is a **forcing
function** — an unusually good training ground because it demands several
valuable habits at once:

- Abstraction without drifting into emptiness
- Implementation without becoming a mere library user
- Statistics without losing causal ambition
- Theory without losing contact with artifacts
- Skepticism about explanations, including your own

### The Useful Test

At any point, ask: *"Even if this subfield vanished tomorrow, would the person
I am becoming still be valuable?"* The answer should be yes.

### Four Compass Points

**Proficiency** — You can do things, not just admire them. Evidence:
implementations, reproductions, derivations, explanations under pressure.

**Meaning** — The work connects to something larger than status. Evidence: you
still care when progress is slow; the questions feel alive.

**Community** — Other people can work with you and benefit from you. Evidence:
discussions, collaborations, shared notes, reading groups, useful feedback.

**Utility** — Your effort cashes out in the world. Evidence: a tool, a tutorial,
a course module, a research note, a cleaned dataset, a replication, a framework
that helps someone else think.

The repo is not just storage. It is the visible trace of becoming useful.

### Three Curriculum Layers

**1. Durable Core** — Worth learning even if interpretability cools off:
linear algebra, multivariable calculus, probability and statistics, optimization,
Python and scientific computing, ML fundamentals, transformers, experiment design,
technical writing.

**2. Frontier Lens** — Where interpretability lives, giving studies edge and
excitement: representation learning, mechanistic interpretability, sparse
autoencoders, causal intervention methods, probing and patching, information
theory, geometry where it actually helps.

**3. Meaning and Community Layer** — The part people neglect: public notes,
a repo, small reproductions, teaching summaries, discussion groups, open-source
contributions, maybe a reading group. Without this layer, study becomes private
hoarding. With it, knowledge becomes social and useful.

### The Landmark

"Understand motivated reasoning in models geometrically" is a good landmark not
because it must succeed, but because it forces you to learn model internals,
rigorous definitions, causal claims vs. stories, statistical validation,
representation geometry, and how to fail productively.

The thing you're really building is taste and strength.

### The Loop

Structure studies around a repeating cycle:

> **Learn → Implement → Explain → Test → Share → Revise**

Not just learn. That loop is how proficiency becomes meaning, and how private
fascination becomes community and utility. It protects against a common trap:
building a beautiful internal world that never becomes legible or helpful to
anyone else.

---

## Core Principles

1. **Time-limited honesty over open-ended comfort.** Quizzes are timed because
   unlimited time lets you confuse "I could figure this out" with "I know this."
   The 30-minute wall is the feedback mechanism.

2. **Proof of grok, not proof of exposure.** Reading a chapter is not learning.
   Watching a lecture is not learning. The only evidence of understanding is
   producing correct work under constraints — on paper, by hand, from memory.

3. **Adaptive, not linear.** Topics don't follow a fixed sequence. The system
   responds to demonstrated weakness and strength. You spend time where you
   need it, not where the syllabus says you should be.

4. **Thermodynamic grounding.** For physics-trained learners, every ML concept
   that has a thermodynamic analogue should be taught through that analogue first,
   then generalized. The Boltzmann distribution is not a metaphor for softmax —
   softmax *is* a Boltzmann distribution. Start there.

5. **Daily artifacts over periodic exams.** Learning is tracked continuously
   through structured daily outputs, not through high-stakes checkpoints.
   The artifacts accumulate into a portfolio and feed back into the adaptive
   system.

6. **Implementation seals understanding.** Every concept gets a coding exercise.
   If you can't implement it, you don't understand it. If your implementation
   disagrees with the library, you learn something either way.

---

## Daily Structure

### Two Adaptive Quizzes (30 minutes each)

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

### Adaptive Logic

- Track accuracy per topic and question type over a rolling 7-day window
- If accuracy > 85% on a topic, escalate difficulty or introduce connections
  to new topics
- If accuracy < 60% on a topic, drop back to fundamentals and increase
  frequency of that topic
- New topics enter at recall level and must reach >70% before compute
  questions appear

---

## Proof-of-Grok Exercises

These are the hard evidence that learning happened. Not typed. Not multiple
choice. Handwritten, on paper, photographed or scanned, and agent-graded.

### What They Are

A proof-of-grok exercise is a pen-and-paper derivation or computation that
must be completed by hand, captured as an image (photo/scan saved as GIF or
PNG), and submitted to an OCR-based grading agent.

### Why Handwritten

1. **No autocomplete, no copy-paste.** Writing by hand forces you to produce
   every symbol from memory. You can't tab-complete a Christoffel symbol.
2. **Spatial reasoning.** Matrix layouts, commutative diagrams, and geometric
   sketches are naturally handwritten. Forcing them into LaTeX is overhead
   that obscures whether you understand the structure.
3. **Authentic retrieval.** Handwriting is slower than typing, which means
   you're forced to think about what you're writing rather than transcribing.
   This is the desirable difficulty that makes retrieval practice work.

### Format

Each proof-of-grok has:

- **A prompt**: Clear, self-contained problem statement. No ambiguity about
  what's being asked.
- **A time limit**: Varies by difficulty (5–20 minutes). Enforced by the
  student on the honor system; the timestamp on the image file serves as
  a soft check.
- **A submission**: Handwritten work photographed/scanned and saved as a
  GIF or PNG in the daily artifacts directory.
- **Agent grading via OCR**: The image is processed by an OCR pipeline
  (e.g., Mathpix, Google Cloud Vision, or a local model) that extracts
  the mathematical content, then an LLM-based grading agent evaluates
  correctness, identifies errors, and provides feedback.

### Grading Agent Design

The grading agent operates in three stages:

1. **OCR Extraction**: Convert handwritten image to structured text/LaTeX.
   Use Mathpix API or similar for math-aware OCR. Accept that OCR will
   make errors — the agent must distinguish OCR artifacts from student
   errors.
2. **Solution Comparison**: Compare extracted work against the reference
   solution. The agent checks:
   - Correct final answer (exact or within tolerance for numerical work)
   - Key intermediate steps present (not just the answer — the derivation
     matters)
   - Valid reasoning chain (steps follow logically from each other)
   - Common errors flagged specifically (sign errors, dropped terms,
     incorrect index contractions)
3. **Feedback Generation**: Produce structured feedback:
   ```
   ## Proof-of-Grok: [Exercise ID]

   ### OCR Confidence: [high/medium/low]
   [If low, flag specific regions where OCR may have misread]

   ### Result: [correct/partially correct/incorrect]

   ### What's Right
   [Specific steps that are correct]

   ### Errors Found
   [Specific errors with line references to the handwritten work]
   [For each error: what was written, what it should be, why]

   ### Grade: [A/B/C/D/F]
   - A: Correct derivation, all key steps present
   - B: Correct answer, minor gaps in reasoning or notation
   - C: Partially correct, one significant error
   - D: Attempted but fundamentally wrong approach
   - F: Not attempted or incomprehensible

   ### Follow-Up
   [If errors found: specific remediation — which concept to revisit,
   which exercise to retry, or a simpler prerequisite exercise]
   ```

### Example Proof-of-Grok Exercises by Topic

**Linear Algebra (Month 1)**
- "Compute the SVD of the matrix [[3,2],[2,3]] by hand. Show all steps:
  find A^T A, its eigenvalues, eigenvectors, and construct U, Σ, V^T."
  Time: 15 min.
- "Given the matrix A = [[1,2,3],[4,5,6],[7,8,9]], find a basis for each
  of the four fundamental subspaces." Time: 10 min.

**Information Theory (Month 2)**
- "Prove that KL(p‖q) ≥ 0 using Jensen's inequality. Then show by explicit
  example that KL(p‖q) ≠ KL(q‖p)." Time: 10 min.
- "Derive the entropy of a multivariate Gaussian N(μ, Σ) from the definition.
  Show every step." Time: 15 min.

**Thermodynamic Connections (Month 2–3)**
- "Starting from the canonical partition function Z = Σ_i exp(−βE_i), derive
  the softmax function. Identify what plays the role of β, E_i, and Z in a
  neural network's output layer." Time: 10 min.
- "Derive the ELBO. Label each term with its thermodynamic analogue
  (energy, entropy, free energy). Show that maximizing the ELBO is equivalent
  to minimizing a variational free energy." Time: 15 min.

**Differential Geometry (Month 3–4)**
- "Compute the Christoffel symbols for the 2-sphere metric
  ds² = dθ² + sin²θ dφ². Then find the geodesic equations."
  Time: 15 min.
- "Given a map f: R² → R² defined by f(x,y) = (x², xy), compute the
  Jacobian J and the pullback metric g = J^T J at the point (1,1).
  Describe the metric ellipse." Time: 10 min.

**Score Matching / Diffusion (Month 5–6)**
- "For a 1D exponential family model p(x;θ) = exp(θx − A(θ)), derive
  the score function and the score matching objective. Show that the
  score matching objective avoids computing the normalizing constant."
  Time: 15 min.
- "Write the forward SDE for Ornstein-Uhlenbeck diffusion. Compute the
  marginal distribution at time t. Show that as t → ∞ it converges to
  a Gaussian. Identify the temperature." Time: 20 min.

### File Organization

```
daily-artifacts/
  day-001/
    quiz-morning.md          # Auto-generated quiz + typed answers
    quiz-evening.md          # Auto-generated quiz + typed answers
    proof-of-grok-001.gif    # Handwritten derivation scan
    proof-of-grok-001-grade.md  # Agent grading output
    coding-exercise.py       # Day's coding exercise
    daily-summary.md         # Structured learning artifact
  day-002/
    ...
```

### Integration with Adaptive System

Proof-of-grok grades feed back into the adaptive quiz system:

- **A grades**: Topic marked as solid; reduce frequency, introduce harder
  connections
- **B grades**: Topic understood but needs polish; maintain current frequency
- **C grades**: Specific gap identified; quiz the gap within 2 days
- **D/F grades**: Fundamental issue; drop back to recall-level questions on
  that topic, assign remedial reading, schedule a retry proof-of-grok within
  1 week
- **OCR confidence low**: Don't penalize the grade, but flag for manual
  review. Ask the student to re-photograph if critical.

---

## Recommended Reading (15–30 min/day)

Assigned daily based on current phase and quiz performance. Not passive
reading — each assignment comes with 1–2 specific extraction questions:

- "Read Cover & Thomas §2.4. What is the relationship between conditional
  entropy and mutual information? Write the chain rule without looking."
- "Read the first 3 pages of Sohl-Dickstein et al. (2015). What thermodynamic
  process does the forward diffusion correspond to? What is being 'cooled'?"
- "Skim Trefethen & Bau Chapter 4. Why does the condition number matter for
  computing Jacobians numerically?"

Reading is sequenced to stay ~1 day ahead of quiz content, so the morning
quiz tests yesterday's reading.

---

## Coding Exercise (30–60 min/day)

One focused implementation task per day. Small enough to finish, concrete
enough to test. These build the repository incrementally.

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

---

## Conceptual Focus (15 min/day)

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

---

## Daily Learning Artifact

At the end of each day, produce a single structured artifact that summarizes
the day's learning. This is the accountability mechanism and the long-term
record.

Format (keep it short — 10 minutes max to write):

```
## Day [N] — [Date]

### Quiz Performance
- Morning: [score]/[total], [topics covered], [weakest area]
- Evening: [score]/[total], [topics covered], [weakest area]

### Proof-of-Grok
- [Exercise ID]: [grade], [1-sentence summary of what was tested]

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
2. **Progress tracking**: Plot quiz scores and proof-of-grok grades over time
   by topic to see learning curves and plateaus
3. **Portfolio**: After 6 months, this is a dated record of exactly what you
   know and how you learned it — including photographic evidence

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
8. **Include proof-of-grok variants** — for key derivations, provide a "do this by hand" version with a clear time limit, suitable for handwritten completion and OCR grading
