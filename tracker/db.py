"""
Learning tracker database layer.

Append-only event log with mutable state tables for adaptive learning.
All writes go through this module to enforce immutability constraints.
"""

import json
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Optional

DB_PATH = Path(__file__).parent / "learning.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"


def connect(db_path: Optional[Path] = None) -> sqlite3.Connection:
    """Get a connection with WAL mode and foreign keys enabled."""
    path = db_path or DB_PATH
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode = WAL")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path: Optional[Path] = None) -> sqlite3.Connection:
    """Initialize the database from schema.sql. Idempotent."""
    conn = connect(db_path)
    schema = SCHEMA_PATH.read_text()
    conn.executescript(schema)
    conn.commit()
    return conn


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _today() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


# ---------------------------------------------------------------------------
# Events (append-only)
# ---------------------------------------------------------------------------

def log_event(
    conn: sqlite3.Connection,
    event_type: str,
    ref_table: Optional[str] = None,
    ref_id: Optional[int] = None,
    payload: Optional[dict] = None,
) -> int:
    """Log an immutable event. Returns the event id."""
    cur = conn.execute(
        """INSERT INTO events (event_type, ref_table, ref_id, payload)
           VALUES (?, ?, ?, ?)""",
        (event_type, ref_table, ref_id, json.dumps(payload) if payload else None),
    )
    conn.commit()
    return cur.lastrowid


# ---------------------------------------------------------------------------
# Topics
# ---------------------------------------------------------------------------

def add_topic(
    conn: sqlite3.Connection,
    name: str,
    display: str,
    category: str,
    layer: str,
    difficulty: int = 1,
    unlocked: bool = False,
) -> int:
    cur = conn.execute(
        """INSERT OR IGNORE INTO topics (name, display, category, layer, difficulty, unlocked)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (name, display, category, layer, difficulty, int(unlocked)),
    )
    conn.commit()
    return cur.lastrowid


def add_prerequisite(conn: sqlite3.Connection, topic_name: str, requires_name: str):
    conn.execute(
        """INSERT OR IGNORE INTO topic_prerequisites (topic_id, requires_id)
           VALUES (
               (SELECT id FROM topics WHERE name = ?),
               (SELECT id FROM topics WHERE name = ?)
           )""",
        (topic_name, requires_name),
    )
    conn.commit()


def unlock_topic(conn: sqlite3.Connection, topic_name: str):
    conn.execute(
        "UPDATE topics SET unlocked = 1 WHERE name = ?", (topic_name,)
    )
    conn.commit()
    log_event(conn, "topic_unlocked", "topics", payload={"topic": topic_name})


def get_unlocked_topics(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    return conn.execute(
        "SELECT * FROM topics WHERE unlocked = 1 ORDER BY layer, name"
    ).fetchall()


# ---------------------------------------------------------------------------
# Quiz Sessions
# ---------------------------------------------------------------------------

def schedule_quiz(
    conn: sqlite3.Connection,
    session_type: str,
    scheduled_at: str,
    time_limit_sec: int = 1800,
) -> int:
    cur = conn.execute(
        """INSERT INTO quiz_sessions (session_type, scheduled_at, time_limit_sec)
           VALUES (?, ?, ?)""",
        (session_type, scheduled_at, time_limit_sec),
    )
    conn.commit()
    log_event(conn, "quiz_scheduled", "quiz_sessions", cur.lastrowid,
              {"type": session_type, "scheduled_at": scheduled_at})
    return cur.lastrowid


def start_quiz(conn: sqlite3.Connection, session_id: int):
    now = _now()
    conn.execute(
        "UPDATE quiz_sessions SET started_at = ?, status = 'in_progress' WHERE id = ?",
        (now, session_id),
    )
    conn.commit()
    log_event(conn, "quiz_started", "quiz_sessions", session_id)


def complete_quiz(conn: sqlite3.Connection, session_id: int, timed_out: bool = False):
    now = _now()
    conn.execute(
        """UPDATE quiz_sessions
           SET completed_at = ?, status = 'completed', timed_out = ?
           WHERE id = ?""",
        (now, int(timed_out), session_id),
    )
    conn.commit()
    log_event(conn, "quiz_completed", "quiz_sessions", session_id,
              {"timed_out": timed_out})


def skip_quiz(conn: sqlite3.Connection, session_id: int):
    conn.execute(
        "UPDATE quiz_sessions SET status = 'skipped' WHERE id = ?",
        (session_id,),
    )
    conn.commit()
    log_event(conn, "quiz_skipped", "quiz_sessions", session_id)


def add_quiz_question(
    conn: sqlite3.Connection,
    session_id: int,
    topic_id: int,
    question_type: str,
    prompt: str,
    reference_answer: Optional[str] = None,
    difficulty: int = 1,
    time_limit_sec: Optional[int] = None,
) -> int:
    cur = conn.execute(
        """INSERT INTO quiz_questions
           (session_id, topic_id, question_type, difficulty, prompt, reference_answer, time_limit_sec)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (session_id, topic_id, question_type, difficulty, prompt, reference_answer, time_limit_sec),
    )
    conn.commit()
    return cur.lastrowid


def log_response(
    conn: sqlite3.Connection,
    question_id: int,
    response_text: str,
    correct: Optional[bool] = None,
    partial_credit: Optional[float] = None,
    feedback: Optional[str] = None,
) -> int:
    now = _now()
    cur = conn.execute(
        """INSERT INTO quiz_responses
           (question_id, response_text, submitted_at, correct, partial_credit, feedback, graded_at)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (
            question_id, response_text, now,
            int(correct) if correct is not None else None,
            partial_credit, feedback,
            now if correct is not None else None,
        ),
    )
    conn.commit()
    return cur.lastrowid


# ---------------------------------------------------------------------------
# Proof-of-Grok
# ---------------------------------------------------------------------------

def assign_pog(
    conn: sqlite3.Connection,
    topic_id: int,
    exercise_id: str,
    prompt: str,
    time_limit_sec: int,
) -> int:
    cur = conn.execute(
        """INSERT INTO proof_of_grok (topic_id, exercise_id, prompt, time_limit_sec)
           VALUES (?, ?, ?, ?)""",
        (topic_id, exercise_id, prompt, time_limit_sec),
    )
    conn.commit()
    log_event(conn, "pog_assigned", "proof_of_grok", cur.lastrowid,
              {"exercise_id": exercise_id})
    return cur.lastrowid


def submit_pog(conn: sqlite3.Connection, pog_id: int, image_path: str):
    now = _now()
    conn.execute(
        """UPDATE proof_of_grok
           SET image_path = ?, submitted_at = ?, status = 'submitted'
           WHERE id = ?""",
        (image_path, now, pog_id),
    )
    conn.commit()
    log_event(conn, "pog_submitted", "proof_of_grok", pog_id,
              {"image_path": image_path})


def grade_pog(
    conn: sqlite3.Connection,
    pog_id: int,
    ocr_text: str,
    ocr_confidence: str,
    grade: str,
    feedback: str,
):
    now = _now()
    conn.execute(
        """UPDATE proof_of_grok
           SET ocr_text = ?, ocr_confidence = ?, grade = ?, feedback = ?,
               graded_at = ?, status = 'graded'
           WHERE id = ?""",
        (ocr_text, ocr_confidence, grade, feedback, now, pog_id),
    )
    conn.commit()
    log_event(conn, "pog_graded", "proof_of_grok", pog_id,
              {"grade": grade, "ocr_confidence": ocr_confidence})


# ---------------------------------------------------------------------------
# Reading, Coding, Conceptual Focus
# ---------------------------------------------------------------------------

def assign_reading(
    conn: sqlite3.Connection,
    source: str,
    extraction_q1: str,
    extraction_q2: Optional[str] = None,
    topic_id: Optional[int] = None,
    assigned_date: Optional[str] = None,
) -> int:
    date = assigned_date or _today()
    cur = conn.execute(
        """INSERT INTO reading_assignments (topic_id, source, extraction_q1, extraction_q2, assigned_date)
           VALUES (?, ?, ?, ?, ?)""",
        (topic_id, source, extraction_q1, extraction_q2, date),
    )
    conn.commit()
    log_event(conn, "reading_assigned", "reading_assignments", cur.lastrowid)
    return cur.lastrowid


def complete_reading(conn: sqlite3.Connection, reading_id: int, response_q1: str, response_q2: Optional[str] = None):
    conn.execute(
        """UPDATE reading_assignments
           SET completed = 1, response_q1 = ?, response_q2 = ?, completed_at = ?
           WHERE id = ?""",
        (response_q1, response_q2, _now(), reading_id),
    )
    conn.commit()
    log_event(conn, "reading_completed", "reading_assignments", reading_id)


def assign_coding(
    conn: sqlite3.Connection,
    prompt: str,
    verification: str,
    reflection_q: str,
    topic_id: Optional[int] = None,
    assigned_date: Optional[str] = None,
) -> int:
    date = assigned_date or _today()
    cur = conn.execute(
        """INSERT INTO coding_exercises (topic_id, prompt, verification, reflection_q, assigned_date)
           VALUES (?, ?, ?, ?, ?)""",
        (topic_id, prompt, verification, reflection_q, date),
    )
    conn.commit()
    log_event(conn, "coding_assigned", "coding_exercises", cur.lastrowid)
    return cur.lastrowid


def complete_coding(
    conn: sqlite3.Connection,
    coding_id: int,
    file_path: str,
    verified: bool,
    reflection: str,
):
    conn.execute(
        """UPDATE coding_exercises
           SET file_path = ?, verified = ?, reflection = ?,
               completed_at = ?, status = 'completed'
           WHERE id = ?""",
        (file_path, int(verified), reflection, _now(), coding_id),
    )
    conn.commit()
    log_event(conn, "coding_completed", "coding_exercises", coding_id)


def assign_concept(
    conn: sqlite3.Connection,
    concept: str,
    topic_id: Optional[int] = None,
    assigned_date: Optional[str] = None,
) -> int:
    date = assigned_date or _today()
    cur = conn.execute(
        """INSERT INTO conceptual_focus (topic_id, concept, assigned_date)
           VALUES (?, ?, ?)""",
        (topic_id, concept, date),
    )
    conn.commit()
    log_event(conn, "concept_assigned", "conceptual_focus", cur.lastrowid)
    return cur.lastrowid


def complete_concept(conn: sqlite3.Connection, concept_id: int, explanation: str, uncertainty: str):
    conn.execute(
        """UPDATE conceptual_focus
           SET explanation = ?, uncertainty = ?, completed_at = ?
           WHERE id = ?""",
        (explanation, uncertainty, _now(), concept_id),
    )
    conn.commit()
    log_event(conn, "concept_completed", "conceptual_focus", concept_id)


# ---------------------------------------------------------------------------
# Daily Artifacts
# ---------------------------------------------------------------------------

def write_artifact(
    conn: sqlite3.Connection,
    day_number: int,
    morning_score: Optional[str] = None,
    morning_topics: Optional[str] = None,
    morning_weakest: Optional[str] = None,
    evening_score: Optional[str] = None,
    evening_topics: Optional[str] = None,
    evening_weakest: Optional[str] = None,
    pog_summary: Optional[str] = None,
    what_built: Optional[str] = None,
    key_insight: Optional[str] = None,
    uncertainty: Optional[str] = None,
    tomorrow_focus: Optional[str] = None,
) -> int:
    date = _today()
    cur = conn.execute(
        """INSERT INTO daily_artifacts
           (day_number, artifact_date, morning_score, morning_topics, morning_weakest,
            evening_score, evening_topics, evening_weakest, pog_summary,
            what_built, key_insight, uncertainty, tomorrow_focus)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (day_number, date, morning_score, morning_topics, morning_weakest,
         evening_score, evening_topics, evening_weakest, pog_summary,
         what_built, key_insight, uncertainty, tomorrow_focus),
    )
    conn.commit()
    log_event(conn, "artifact_written", "daily_artifacts", cur.lastrowid)
    return cur.lastrowid


# ---------------------------------------------------------------------------
# Schedule
# ---------------------------------------------------------------------------

def schedule_event(
    conn: sqlite3.Connection,
    event_type: str,
    scheduled_date: str,
    scheduled_time: Optional[str] = None,
    payload: Optional[dict] = None,
) -> int:
    cur = conn.execute(
        """INSERT INTO schedule (event_type, scheduled_date, scheduled_time, payload)
           VALUES (?, ?, ?, ?)""",
        (event_type, scheduled_date, scheduled_time,
         json.dumps(payload) if payload else None),
    )
    conn.commit()
    return cur.lastrowid


def trigger_scheduled(conn: sqlite3.Connection, schedule_id: int):
    conn.execute(
        "UPDATE schedule SET triggered = 1, triggered_at = ? WHERE id = ?",
        (_now(), schedule_id),
    )
    conn.commit()
    log_event(conn, "cron_trigger", "schedule", schedule_id)


def get_pending_schedule(conn: sqlite3.Connection, date: Optional[str] = None) -> list[sqlite3.Row]:
    d = date or _today()
    return conn.execute(
        """SELECT * FROM schedule
           WHERE scheduled_date = ? AND triggered = 0
           ORDER BY scheduled_time""",
        (d,),
    ).fetchall()


# ---------------------------------------------------------------------------
# Adaptive State
# ---------------------------------------------------------------------------

def recompute_accuracy(conn: sqlite3.Connection):
    """Recompute rolling 7-day accuracy per topic and question type."""
    window_end = _now()
    window_start = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")

    conn.execute("DELETE FROM topic_accuracy")

    conn.execute(
        """INSERT INTO topic_accuracy (topic_id, question_type, window_start, window_end,
                                        total_questions, correct_count, accuracy)
           SELECT
               qq.topic_id,
               qq.question_type,
               ?,
               ?,
               COUNT(*),
               SUM(CASE WHEN qr.correct = 1 THEN 1 ELSE 0 END),
               ROUND(1.0 * SUM(CASE WHEN qr.correct = 1 THEN 1 ELSE 0 END) / COUNT(*), 3)
           FROM quiz_responses qr
           JOIN quiz_questions qq ON qr.question_id = qq.id
           JOIN quiz_sessions qs ON qq.session_id = qs.id
           WHERE qs.completed_at >= ?
           GROUP BY qq.topic_id, qq.question_type""",
        (window_start, window_end, window_start),
    )
    conn.commit()


def get_topics_needing_remediation(conn: sqlite3.Connection, threshold: float = 0.6) -> list[sqlite3.Row]:
    """Topics with accuracy below threshold in the last 7 days."""
    recompute_accuracy(conn)
    return conn.execute(
        """SELECT ta.*, t.name, t.display
           FROM topic_accuracy ta
           JOIN topics t ON ta.topic_id = t.id
           WHERE ta.accuracy < ?
           ORDER BY ta.accuracy ASC""",
        (threshold,),
    ).fetchall()


def get_topics_ready_to_escalate(conn: sqlite3.Connection, threshold: float = 0.85) -> list[sqlite3.Row]:
    """Topics with accuracy above threshold — ready for harder questions."""
    recompute_accuracy(conn)
    return conn.execute(
        """SELECT ta.*, t.name, t.display
           FROM topic_accuracy ta
           JOIN topics t ON ta.topic_id = t.id
           WHERE ta.accuracy >= ?
           ORDER BY ta.accuracy DESC""",
        (threshold,),
    ).fetchall()


# ---------------------------------------------------------------------------
# Queries
# ---------------------------------------------------------------------------

def get_streak(conn: sqlite3.Connection) -> int:
    """Current consecutive-day streak of completed artifacts."""
    rows = conn.execute(
        "SELECT artifact_date FROM daily_artifacts ORDER BY artifact_date DESC"
    ).fetchall()
    if not rows:
        return 0

    streak = 0
    expected = datetime.now(timezone.utc).date()
    for row in rows:
        d = datetime.strptime(row["artifact_date"], "%Y-%m-%d").date()
        if d == expected:
            streak += 1
            expected -= timedelta(days=1)
        elif d == expected - timedelta(days=1):
            # allow checking from yesterday if today's not done yet
            expected = d
            streak += 1
            expected -= timedelta(days=1)
        else:
            break
    return streak


def get_open_uncertainties(conn: sqlite3.Connection, days: int = 14) -> list[sqlite3.Row]:
    """Unresolved uncertainties from recent daily artifacts and conceptual focus."""
    return conn.execute(
        """SELECT artifact_date, uncertainty FROM daily_artifacts
           WHERE uncertainty IS NOT NULL
             AND artifact_date >= date('now', ?)
           ORDER BY artifact_date DESC""",
        (f"-{days} days",),
    ).fetchall()


def get_pog_needing_retry(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    """Proof-of-grok exercises graded D or F — need retry within 1 week."""
    return conn.execute(
        """SELECT p.*, t.name AS topic_name, t.display AS topic_display
           FROM proof_of_grok p
           JOIN topics t ON p.topic_id = t.id
           WHERE p.grade IN ('D', 'F')
             AND p.graded_at >= datetime('now', '-7 days')
             AND p.exercise_id NOT IN (
                 SELECT exercise_id FROM proof_of_grok
                 WHERE grade IN ('A', 'B', 'C')
                   AND graded_at > p.graded_at
             )
           ORDER BY p.graded_at ASC"""
    ).fetchall()
