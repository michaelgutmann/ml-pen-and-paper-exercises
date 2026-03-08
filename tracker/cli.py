#!/usr/bin/env python3
"""
Learning tracker CLI.

Usage:
    python -m tracker.cli init                  Initialize database
    python -m tracker.cli status                Today's schedule + streak
    python -m tracker.cli schedule-day [DATE]   Generate schedule for a day
    python -m tracker.cli trigger               Fire pending scheduled events
    python -m tracker.cli quiz start <morning|evening>
    python -m tracker.cli quiz skip <session_id>
    python -m tracker.cli pog submit <pog_id> <image_path>
    python -m tracker.cli accuracy              Show 7-day rolling accuracy
    python -m tracker.cli remediate             Topics needing remediation
    python -m tracker.cli escalate              Topics ready to escalate
    python -m tracker.cli streak                Current streak
    python -m tracker.cli uncertainties         Open uncertainties
    python -m tracker.cli pog-retry             Proof-of-grok needing retry
    python -m tracker.cli artifact <day_number> Write daily artifact interactively
    python -m tracker.cli events [N]            Show last N events
"""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from . import db


def _conn():
    return db.init_db()


def cmd_init():
    conn = _conn()
    print("Database initialized at", db.DB_PATH)
    # Check if topics exist
    count = conn.execute("SELECT COUNT(*) FROM topics").fetchone()[0]
    if count == 0:
        _seed_topics(conn)
        print(f"Seeded {conn.execute('SELECT COUNT(*) FROM topics').fetchone()[0]} topics")
    else:
        print(f"{count} topics already exist")
    conn.close()


def _seed_topics(conn):
    """Seed the initial topic graph."""
    topics = [
        # Durable Core - Linear Algebra
        ("linalg.vectors_matrices", "Vectors and Matrices", "durable_core", "linear_algebra", 1, True),
        ("linalg.eigendecomp", "Eigendecomposition", "durable_core", "linear_algebra", 1, True),
        ("linalg.svd", "Singular Value Decomposition", "durable_core", "linear_algebra", 2, True),
        ("linalg.matrix_norms", "Matrix Norms", "durable_core", "linear_algebra", 2, False),
        ("linalg.positive_definite", "Positive Definite Matrices", "durable_core", "linear_algebra", 2, False),
        ("linalg.spectral_theory", "Spectral Theory", "durable_core", "linear_algebra", 3, False),
        ("linalg.fundamental_subspaces", "Four Fundamental Subspaces", "durable_core", "linear_algebra", 2, True),
        ("linalg.tensors", "Tensor Algebra and Multilinear Maps", "durable_core", "linear_algebra", 3, False),
        ("linalg.numerical", "Numerical Linear Algebra", "durable_core", "linear_algebra", 3, False),

        # Durable Core - Calculus / Diff Geo
        ("calc.multivar", "Multivariable Calculus", "durable_core", "calculus", 1, True),
        ("calc.jacobian", "Jacobians and Linear Maps", "durable_core", "calculus", 2, True),
        ("calc.diff_forms", "Differential Forms", "durable_core", "calculus", 3, False),
        ("geo.manifolds", "Smooth Manifolds", "durable_core", "diff_geo", 3, False),
        ("geo.tangent_spaces", "Tangent Spaces", "durable_core", "diff_geo", 3, False),
        ("geo.pullback_metric", "Pullback Metric", "durable_core", "diff_geo", 4, False),
        ("geo.christoffel", "Christoffel Symbols", "durable_core", "diff_geo", 4, False),
        ("geo.geodesics", "Geodesics", "durable_core", "diff_geo", 4, False),
        ("geo.curvature", "Curvature Tensors", "durable_core", "diff_geo", 5, False),
        ("geo.riemannian", "Riemannian Geometry", "durable_core", "diff_geo", 5, False),

        # Durable Core - Probability & Statistics
        ("prob.basics", "Probability Basics", "durable_core", "probability", 1, True),
        ("prob.distributions", "Common Distributions", "durable_core", "probability", 1, True),
        ("prob.bayes", "Bayesian Inference", "durable_core", "probability", 2, True),
        ("prob.estimation", "Estimation Theory", "durable_core", "probability", 2, False),
        ("stat.hypothesis", "Hypothesis Testing", "durable_core", "statistics", 2, False),
        ("stat.confidence", "Confidence Intervals", "durable_core", "statistics", 2, False),
        ("stat.bootstrap", "Bootstrap and Resampling", "durable_core", "statistics", 3, False),
        ("stat.causal", "Causal Inference Basics", "durable_core", "statistics", 3, False),
        ("stat.multiple_comparisons", "Multiple Comparisons", "durable_core", "statistics", 3, False),

        # Durable Core - Information Theory
        ("info.entropy", "Entropy", "durable_core", "info_theory", 1, True),
        ("info.kl_divergence", "KL Divergence", "durable_core", "info_theory", 2, True),
        ("info.mutual_info", "Mutual Information", "durable_core", "info_theory", 2, False),
        ("info.data_processing", "Data Processing Inequality", "durable_core", "info_theory", 2, False),
        ("info.fisher", "Fisher Information", "durable_core", "info_theory", 3, False),
        ("info.max_entropy", "Maximum Entropy", "durable_core", "info_theory", 3, False),

        # Durable Core - Optimization
        ("opt.gradient_descent", "Gradient Descent", "durable_core", "optimization", 1, True),
        ("opt.convexity", "Convexity", "durable_core", "optimization", 2, False),
        ("opt.sgd", "Stochastic Gradient Descent", "durable_core", "optimization", 2, False),
        ("opt.adam", "Adam and Adaptive Methods", "durable_core", "optimization", 2, False),
        ("opt.loss_landscapes", "Loss Landscapes", "durable_core", "optimization", 3, False),

        # Durable Core - ML Fundamentals
        ("ml.backprop", "Backpropagation", "durable_core", "ml_fundamentals", 2, False),
        ("ml.linear_regression", "Linear Regression", "durable_core", "ml_fundamentals", 1, True),
        ("ml.logistic_regression", "Logistic Regression", "durable_core", "ml_fundamentals", 1, True),
        ("ml.neural_nets", "Neural Networks", "durable_core", "ml_fundamentals", 2, False),
        ("ml.regularization", "Regularization", "durable_core", "ml_fundamentals", 2, False),

        # Durable Core - Transformers
        ("tx.attention", "Attention Mechanism", "durable_core", "transformers", 3, False),
        ("tx.multi_head", "Multi-Head Attention", "durable_core", "transformers", 3, False),
        ("tx.residual_stream", "Residual Stream", "durable_core", "transformers", 3, False),
        ("tx.layer_norm", "Layer Normalization", "durable_core", "transformers", 3, False),
        ("tx.positional_encoding", "Positional Encoding", "durable_core", "transformers", 3, False),

        # Thermodynamic Connections (spans durable core + frontier)
        ("thermo.boltzmann", "Boltzmann Distribution / Softmax", "durable_core", "thermo", 2, False),
        ("thermo.free_energy", "Free Energy and Loss Functions", "durable_core", "thermo", 3, False),
        ("thermo.partition_fn", "Partition Function / Normalizing Constant", "durable_core", "thermo", 3, False),
        ("thermo.langevin", "Langevin Dynamics / SGD", "durable_core", "thermo", 3, False),
        ("thermo.phase_transitions", "Phase Transitions in Training", "frontier_lens", "thermo", 4, False),
        ("thermo.fluctuation_response", "Fluctuation-Response (Fisher as Susceptibility)", "frontier_lens", "thermo", 4, False),

        # Frontier Lens - Interpretability
        ("interp.activation_patching", "Activation Patching", "frontier_lens", "interpretability", 3, False),
        ("interp.circuits", "Circuit Analysis", "frontier_lens", "interpretability", 4, False),
        ("interp.sae", "Sparse Autoencoders", "frontier_lens", "interpretability", 4, False),
        ("interp.superposition", "Superposition", "frontier_lens", "interpretability", 4, False),
        ("interp.probing", "Probing", "frontier_lens", "interpretability", 3, False),

        # Frontier Lens - Information Geometry
        ("infogeo.fisher_metric", "Fisher Metric", "frontier_lens", "info_geometry", 4, False),
        ("infogeo.statistical_manifold", "Statistical Manifolds", "frontier_lens", "info_geometry", 5, False),
        ("infogeo.natural_gradient", "Natural Gradient", "frontier_lens", "info_geometry", 4, False),

        # Frontier Lens - Generative Models
        ("gen.vae", "Variational Autoencoders", "frontier_lens", "generative", 3, False),
        ("gen.ebm", "Energy-Based Models", "frontier_lens", "generative", 3, False),
        ("gen.score_matching", "Score Matching", "frontier_lens", "generative", 4, False),
        ("gen.diffusion", "Diffusion Models", "frontier_lens", "generative", 4, False),
        ("gen.normalizing_flows", "Normalizing Flows", "frontier_lens", "generative", 4, False),
    ]

    for name, display, category, layer, difficulty, unlocked in topics:
        db.add_topic(conn, name, display, category, layer, difficulty, unlocked)

    # Key prerequisites
    prereqs = [
        ("linalg.svd", "linalg.eigendecomp"),
        ("linalg.spectral_theory", "linalg.eigendecomp"),
        ("linalg.positive_definite", "linalg.eigendecomp"),
        ("linalg.numerical", "linalg.svd"),
        ("linalg.tensors", "linalg.vectors_matrices"),
        ("calc.jacobian", "calc.multivar"),
        ("calc.diff_forms", "calc.jacobian"),
        ("geo.manifolds", "calc.jacobian"),
        ("geo.tangent_spaces", "geo.manifolds"),
        ("geo.pullback_metric", "geo.tangent_spaces"),
        ("geo.pullback_metric", "calc.jacobian"),
        ("geo.christoffel", "geo.pullback_metric"),
        ("geo.geodesics", "geo.christoffel"),
        ("geo.curvature", "geo.christoffel"),
        ("geo.riemannian", "geo.geodesics"),
        ("geo.riemannian", "geo.curvature"),
        ("info.kl_divergence", "info.entropy"),
        ("info.mutual_info", "info.entropy"),
        ("info.data_processing", "info.mutual_info"),
        ("info.fisher", "info.kl_divergence"),
        ("info.fisher", "prob.estimation"),
        ("info.max_entropy", "info.entropy"),
        ("info.max_entropy", "prob.basics"),
        ("opt.sgd", "opt.gradient_descent"),
        ("opt.loss_landscapes", "opt.sgd"),
        ("ml.backprop", "calc.jacobian"),
        ("ml.backprop", "opt.gradient_descent"),
        ("ml.neural_nets", "ml.backprop"),
        ("tx.attention", "linalg.vectors_matrices"),
        ("tx.attention", "ml.neural_nets"),
        ("tx.multi_head", "tx.attention"),
        ("tx.residual_stream", "tx.attention"),
        ("thermo.boltzmann", "info.max_entropy"),
        ("thermo.boltzmann", "prob.distributions"),
        ("thermo.free_energy", "thermo.boltzmann"),
        ("thermo.free_energy", "info.kl_divergence"),
        ("thermo.partition_fn", "thermo.boltzmann"),
        ("thermo.langevin", "opt.sgd"),
        ("thermo.langevin", "thermo.boltzmann"),
        ("thermo.phase_transitions", "thermo.free_energy"),
        ("thermo.phase_transitions", "opt.loss_landscapes"),
        ("thermo.fluctuation_response", "info.fisher"),
        ("thermo.fluctuation_response", "thermo.free_energy"),
        ("interp.circuits", "interp.activation_patching"),
        ("interp.sae", "ml.neural_nets"),
        ("interp.superposition", "linalg.svd"),
        ("infogeo.fisher_metric", "info.fisher"),
        ("infogeo.fisher_metric", "geo.riemannian"),
        ("infogeo.statistical_manifold", "infogeo.fisher_metric"),
        ("infogeo.natural_gradient", "infogeo.fisher_metric"),
        ("infogeo.natural_gradient", "opt.gradient_descent"),
        ("gen.vae", "thermo.free_energy"),
        ("gen.vae", "prob.bayes"),
        ("gen.ebm", "thermo.partition_fn"),
        ("gen.score_matching", "gen.ebm"),
        ("gen.diffusion", "gen.score_matching"),
        ("gen.diffusion", "thermo.langevin"),
        ("gen.normalizing_flows", "calc.jacobian"),
        ("gen.normalizing_flows", "prob.distributions"),
    ]

    for topic, requires in prereqs:
        db.add_prerequisite(conn, topic, requires)


def cmd_status():
    conn = _conn()
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    print(f"=== Learning Tracker — {today} ===\n")

    # Streak
    streak = db.get_streak(conn)
    print(f"Streak: {streak} day{'s' if streak != 1 else ''}\n")

    # Today's schedule
    pending = db.get_pending_schedule(conn, today)
    if pending:
        print("Pending today:")
        for row in pending:
            time = row["scheduled_time"] or "unscheduled"
            print(f"  [{time}] {row['event_type']}")
    else:
        print("No events scheduled for today.")
        print("  Run: python -m tracker.cli schedule-day")

    # Recent accuracy summary
    conn.execute("SELECT 1 FROM quiz_responses LIMIT 1")
    has_data = conn.execute("SELECT COUNT(*) FROM quiz_responses").fetchone()[0]
    if has_data:
        print("\n7-day accuracy:")
        for row in conn.execute("SELECT * FROM v_recent_accuracy").fetchall():
            print(f"  {row['topic']:30s} {row['question_type']:10s} {row['accuracy_pct']}%")

    # Failed PoGs needing retry
    retries = db.get_pog_needing_retry(conn)
    if retries:
        print(f"\nProof-of-grok needing retry: {len(retries)}")
        for row in retries:
            print(f"  {row['exercise_id']} ({row['topic_display']}) — grade {row['grade']}")

    conn.close()


def cmd_schedule_day(date=None):
    conn = _conn()
    date = date or datetime.now(timezone.utc).strftime("%Y-%m-%d")

    # Morning quiz at 08:00, Evening quiz at 19:00
    db.schedule_event(conn, "quiz_morning", date, "08:00")
    db.schedule_event(conn, "quiz_evening", date, "19:00")
    db.schedule_event(conn, "reading", date, "08:45")
    db.schedule_event(conn, "coding", date, "10:00")
    db.schedule_event(conn, "concept", date, "18:30")
    db.schedule_event(conn, "proof_of_grok", date, "14:00")
    db.schedule_event(conn, "artifact", date, "21:00")

    print(f"Scheduled 7 events for {date}:")
    for row in db.get_pending_schedule(conn, date):
        print(f"  [{row['scheduled_time']}] {row['event_type']}")

    conn.close()


def cmd_trigger():
    conn = _conn()
    now = datetime.now(timezone.utc)
    today = now.strftime("%Y-%m-%d")
    current_time = now.strftime("%H:%M")

    pending = conn.execute(
        """SELECT * FROM schedule
           WHERE scheduled_date = ? AND triggered = 0 AND scheduled_time <= ?
           ORDER BY scheduled_time""",
        (today, current_time),
    ).fetchall()

    if not pending:
        print("Nothing to trigger right now.")
        return

    for row in pending:
        db.trigger_scheduled(conn, row["id"])
        print(f"Triggered: [{row['scheduled_time']}] {row['event_type']}")

    conn.close()


def cmd_accuracy():
    conn = _conn()
    db.recompute_accuracy(conn)
    rows = conn.execute(
        """SELECT ta.*, t.name, t.display
           FROM topic_accuracy ta
           JOIN topics t ON ta.topic_id = t.id
           ORDER BY ta.accuracy ASC"""
    ).fetchall()

    if not rows:
        print("No quiz data yet.")
        return

    print(f"{'Topic':35s} {'Type':10s} {'Correct':>7s} {'Total':>5s} {'Accuracy':>8s}")
    print("-" * 70)
    for row in rows:
        acc = f"{row['accuracy']*100:.1f}%" if row['accuracy'] is not None else "N/A"
        print(f"{row['display']:35s} {row['question_type']:10s} {row['correct_count']:>7d} {row['total_questions']:>5d} {acc:>8s}")

    conn.close()


def cmd_remediate():
    conn = _conn()
    rows = db.get_topics_needing_remediation(conn)
    if not rows:
        print("No topics below 60% accuracy. Nice.")
        return
    print("Topics needing remediation (<60% accuracy):")
    for row in rows:
        print(f"  {row['display']:35s} {row['question_type']:10s} {row['accuracy']*100:.1f}%")
    conn.close()


def cmd_escalate():
    conn = _conn()
    rows = db.get_topics_ready_to_escalate(conn)
    if not rows:
        print("No topics above 85% accuracy yet.")
        return
    print("Topics ready to escalate (>85% accuracy):")
    for row in rows:
        print(f"  {row['display']:35s} {row['question_type']:10s} {row['accuracy']*100:.1f}%")
    conn.close()


def cmd_streak():
    conn = _conn()
    streak = db.get_streak(conn)
    print(f"Current streak: {streak} day{'s' if streak != 1 else ''}")
    conn.close()


def cmd_uncertainties():
    conn = _conn()
    rows = db.get_open_uncertainties(conn)
    if not rows:
        print("No open uncertainties in the last 14 days.")
        return
    print("Open uncertainties:")
    for row in rows:
        print(f"  [{row['artifact_date']}] {row['uncertainty']}")
    conn.close()


def cmd_pog_retry():
    conn = _conn()
    rows = db.get_pog_needing_retry(conn)
    if not rows:
        print("No proof-of-grok exercises need retry.")
        return
    print("Proof-of-grok needing retry:")
    for row in rows:
        print(f"  [{row['exercise_id']}] {row['topic_display']} — grade {row['grade']} ({row['graded_at']})")
    conn.close()


def cmd_events(n=20):
    conn = _conn()
    rows = conn.execute(
        "SELECT * FROM events ORDER BY id DESC LIMIT ?", (n,)
    ).fetchall()
    if not rows:
        print("No events yet.")
        return
    print(f"Last {len(rows)} events:")
    for row in rows:
        payload = ""
        if row["payload"]:
            payload = f" {row['payload']}"
        ref = ""
        if row["ref_table"]:
            ref = f" [{row['ref_table']}#{row['ref_id']}]"
        print(f"  {row['created_at']} {row['event_type']}{ref}{payload}")
    conn.close()


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return

    cmd = args[0]

    if cmd == "init":
        cmd_init()
    elif cmd == "status":
        cmd_status()
    elif cmd == "schedule-day":
        cmd_schedule_day(args[1] if len(args) > 1 else None)
    elif cmd == "trigger":
        cmd_trigger()
    elif cmd == "accuracy":
        cmd_accuracy()
    elif cmd == "remediate":
        cmd_remediate()
    elif cmd == "escalate":
        cmd_escalate()
    elif cmd == "streak":
        cmd_streak()
    elif cmd == "uncertainties":
        cmd_uncertainties()
    elif cmd == "pog-retry":
        cmd_pog_retry()
    elif cmd == "events":
        cmd_events(int(args[1]) if len(args) > 1 else 20)
    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)


if __name__ == "__main__":
    main()
