-- Learning Tracker Schema
-- Immutable event log + mutable state tables for adaptive learning system
--
-- Design principles:
--   - Events are append-only (INSERT, never UPDATE/DELETE)
--   - State tables are derived views or materialized for performance
--   - All timestamps are UTC ISO-8601
--   - Foreign keys enforced

PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

--------------------------------------------------------------------------------
-- TOPICS
--------------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS topics (
    id          INTEGER PRIMARY KEY,
    name        TEXT NOT NULL UNIQUE,       -- e.g. 'linear_algebra.svd'
    display     TEXT NOT NULL,              -- e.g. 'Singular Value Decomposition'
    category    TEXT NOT NULL,              -- durable_core | frontier_lens | community
    layer       TEXT NOT NULL,              -- e.g. 'linear_algebra', 'info_theory', 'thermo'
    difficulty  INTEGER NOT NULL DEFAULT 1, -- 1-5, current adaptive difficulty
    unlocked    INTEGER NOT NULL DEFAULT 0, -- 0 = locked, 1 = available
    created_at  TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

-- Prerequisite graph: topic A requires topic B
CREATE TABLE IF NOT EXISTS topic_prerequisites (
    topic_id    INTEGER NOT NULL REFERENCES topics(id),
    requires_id INTEGER NOT NULL REFERENCES topics(id),
    PRIMARY KEY (topic_id, requires_id),
    CHECK (topic_id != requires_id)
);

--------------------------------------------------------------------------------
-- QUIZ SESSIONS (immutable event log)
--------------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS quiz_sessions (
    id              INTEGER PRIMARY KEY,
    session_type    TEXT NOT NULL CHECK (session_type IN ('morning', 'evening')),
    scheduled_at    TEXT NOT NULL,              -- when it was supposed to start
    started_at      TEXT,                       -- when student actually started
    completed_at    TEXT,                       -- when student submitted
    time_limit_sec  INTEGER NOT NULL DEFAULT 1800, -- 30 min
    timed_out       INTEGER NOT NULL DEFAULT 0,
    status          TEXT NOT NULL DEFAULT 'scheduled'
                    CHECK (status IN ('scheduled', 'in_progress', 'completed', 'skipped')),
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE TABLE IF NOT EXISTS quiz_questions (
    id              INTEGER PRIMARY KEY,
    session_id      INTEGER NOT NULL REFERENCES quiz_sessions(id),
    topic_id        INTEGER NOT NULL REFERENCES topics(id),
    question_type   TEXT NOT NULL
                    CHECK (question_type IN (
                        'recall', 'compute', 'connect', 'debug',   -- morning types
                        'apply', 'predict', 'critique'              -- evening types
                    )),
    difficulty      INTEGER NOT NULL DEFAULT 1,  -- 1-5
    prompt          TEXT NOT NULL,
    reference_answer TEXT,                       -- expected answer (for grading agent)
    time_limit_sec  INTEGER,                     -- per-question limit if any
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

-- Immutable: once a response is logged, it stays
CREATE TABLE IF NOT EXISTS quiz_responses (
    id              INTEGER PRIMARY KEY,
    question_id     INTEGER NOT NULL REFERENCES quiz_questions(id) UNIQUE,
    response_text   TEXT,                       -- student's typed answer
    started_at      TEXT,
    submitted_at    TEXT,
    correct         INTEGER CHECK (correct IN (0, 1)),  -- NULL if not yet graded
    partial_credit  REAL CHECK (partial_credit BETWEEN 0.0 AND 1.0),
    feedback        TEXT,                       -- agent grading feedback
    graded_at       TEXT,
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

--------------------------------------------------------------------------------
-- PROOF-OF-GROK (immutable event log)
--------------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS proof_of_grok (
    id              INTEGER PRIMARY KEY,
    topic_id        INTEGER NOT NULL REFERENCES topics(id),
    exercise_id     TEXT NOT NULL,              -- e.g. 'linalg.svd.001'
    prompt          TEXT NOT NULL,
    time_limit_sec  INTEGER NOT NULL,
    image_path      TEXT,                       -- path to GIF/PNG of handwritten work
    ocr_text        TEXT,                       -- extracted text from OCR
    ocr_confidence  TEXT CHECK (ocr_confidence IN ('high', 'medium', 'low')),
    grade           TEXT CHECK (grade IN ('A', 'B', 'C', 'D', 'F')),
    feedback        TEXT,                       -- structured grading agent output
    submitted_at    TEXT,
    graded_at       TEXT,
    status          TEXT NOT NULL DEFAULT 'assigned'
                    CHECK (status IN ('assigned', 'submitted', 'graded')),
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

--------------------------------------------------------------------------------
-- READING ASSIGNMENTS (immutable event log)
--------------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS reading_assignments (
    id              INTEGER PRIMARY KEY,
    topic_id        INTEGER REFERENCES topics(id),
    source          TEXT NOT NULL,              -- e.g. 'Cover & Thomas §2.4'
    extraction_q1   TEXT NOT NULL,              -- first extraction question
    extraction_q2   TEXT,                       -- optional second
    assigned_date   TEXT NOT NULL,              -- YYYY-MM-DD
    completed       INTEGER NOT NULL DEFAULT 0,
    response_q1     TEXT,                       -- student's answer to extraction q
    response_q2     TEXT,
    completed_at    TEXT,
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

--------------------------------------------------------------------------------
-- CODING EXERCISES (immutable event log)
--------------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS coding_exercises (
    id              INTEGER PRIMARY KEY,
    topic_id        INTEGER REFERENCES topics(id),
    prompt          TEXT NOT NULL,
    verification    TEXT NOT NULL,              -- what counts as "done"
    reflection_q    TEXT NOT NULL,              -- reflection prompt
    assigned_date   TEXT NOT NULL,
    file_path       TEXT,                       -- path to student's code
    verified        INTEGER CHECK (verified IN (0, 1)),
    reflection      TEXT,                       -- student's reflection answer
    completed_at    TEXT,
    status          TEXT NOT NULL DEFAULT 'assigned'
                    CHECK (status IN ('assigned', 'in_progress', 'completed')),
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

--------------------------------------------------------------------------------
-- CONCEPTUAL FOCUS (immutable event log)
--------------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS conceptual_focus (
    id              INTEGER PRIMARY KEY,
    topic_id        INTEGER REFERENCES topics(id),
    concept         TEXT NOT NULL,              -- e.g. 'residual stream'
    assigned_date   TEXT NOT NULL,
    explanation     TEXT,                       -- student's 3-5 sentence explanation
    uncertainty     TEXT,                       -- what they're still confused about
    completed_at    TEXT,
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

--------------------------------------------------------------------------------
-- DAILY ARTIFACTS (one per day, immutable once written)
--------------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS daily_artifacts (
    id              INTEGER PRIMARY KEY,
    day_number      INTEGER NOT NULL UNIQUE,
    artifact_date   TEXT NOT NULL UNIQUE,       -- YYYY-MM-DD
    morning_score   TEXT,                       -- e.g. '7/10'
    morning_topics  TEXT,                       -- comma-separated
    morning_weakest TEXT,
    evening_score   TEXT,
    evening_topics  TEXT,
    evening_weakest TEXT,
    pog_summary     TEXT,                       -- proof-of-grok summary
    what_built      TEXT,
    key_insight     TEXT,
    uncertainty     TEXT,                       -- feeds back into quiz generation
    tomorrow_focus  TEXT,
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

--------------------------------------------------------------------------------
-- EVENTS LOG (append-only, everything that happens)
--------------------------------------------------------------------------------

-- Generic event log for anything not covered by specific tables.
-- Also used for cron triggers, system events, manual notes.
CREATE TABLE IF NOT EXISTS events (
    id          INTEGER PRIMARY KEY,
    event_type  TEXT NOT NULL,
    -- Specific event types:
    --   quiz_scheduled, quiz_started, quiz_completed, quiz_skipped
    --   pog_assigned, pog_submitted, pog_graded
    --   reading_assigned, reading_completed
    --   coding_assigned, coding_completed
    --   concept_assigned, concept_completed
    --   artifact_written
    --   cron_trigger
    --   milestone_check
    --   difficulty_adjusted
    --   topic_unlocked
    --   manual_note
    ref_table   TEXT,                          -- which table this event relates to
    ref_id      INTEGER,                       -- row id in that table
    payload     TEXT,                          -- JSON blob for extra data
    created_at  TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

--------------------------------------------------------------------------------
-- ADAPTIVE STATE (materialized, recomputed from events)
--------------------------------------------------------------------------------

-- Rolling 7-day accuracy per topic. Recomputed by the tracker, not manually edited.
CREATE TABLE IF NOT EXISTS topic_accuracy (
    topic_id        INTEGER NOT NULL REFERENCES topics(id),
    question_type   TEXT NOT NULL,
    window_start    TEXT NOT NULL,              -- start of 7-day window
    window_end      TEXT NOT NULL,
    total_questions  INTEGER NOT NULL DEFAULT 0,
    correct_count   INTEGER NOT NULL DEFAULT 0,
    accuracy        REAL,                      -- correct_count / total_questions
    last_updated    TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    PRIMARY KEY (topic_id, question_type)
);

--------------------------------------------------------------------------------
-- SCHEDULE (what's coming up)
--------------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS schedule (
    id              INTEGER PRIMARY KEY,
    event_type      TEXT NOT NULL,             -- quiz_morning, quiz_evening, pog, reading, coding, concept
    scheduled_date  TEXT NOT NULL,             -- YYYY-MM-DD
    scheduled_time  TEXT,                      -- HH:MM (24h)
    payload         TEXT,                      -- JSON: topic_id, difficulty, etc.
    triggered       INTEGER NOT NULL DEFAULT 0,
    triggered_at    TEXT,
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

--------------------------------------------------------------------------------
-- USEFUL VIEWS
--------------------------------------------------------------------------------

-- Today's schedule
CREATE VIEW IF NOT EXISTS v_today AS
SELECT * FROM schedule
WHERE scheduled_date = date('now')
ORDER BY scheduled_time;

-- 7-day topic performance (for adaptive logic)
CREATE VIEW IF NOT EXISTS v_recent_accuracy AS
SELECT
    t.name AS topic,
    t.display,
    qq.question_type,
    COUNT(*) AS total,
    SUM(CASE WHEN qr.correct = 1 THEN 1 ELSE 0 END) AS correct,
    ROUND(100.0 * SUM(CASE WHEN qr.correct = 1 THEN 1 ELSE 0 END) / COUNT(*), 1) AS accuracy_pct
FROM quiz_responses qr
JOIN quiz_questions qq ON qr.question_id = qq.id
JOIN quiz_sessions qs ON qq.session_id = qs.id
JOIN topics t ON qq.topic_id = t.id
WHERE qs.completed_at >= datetime('now', '-7 days')
GROUP BY t.id, qq.question_type;

-- Proof-of-grok history
CREATE VIEW IF NOT EXISTS v_pog_history AS
SELECT
    p.exercise_id,
    t.display AS topic,
    p.grade,
    p.ocr_confidence,
    p.submitted_at,
    p.graded_at
FROM proof_of_grok p
JOIN topics t ON p.topic_id = t.id
WHERE p.status = 'graded'
ORDER BY p.graded_at DESC;

-- Unresolved uncertainties (for feeding back into quizzes)
CREATE VIEW IF NOT EXISTS v_open_uncertainties AS
SELECT
    da.artifact_date,
    da.uncertainty,
    cf.concept,
    cf.uncertainty AS concept_uncertainty
FROM daily_artifacts da
LEFT JOIN conceptual_focus cf ON cf.assigned_date = da.artifact_date
WHERE da.uncertainty IS NOT NULL
  AND da.artifact_date >= date('now', '-14 days')
ORDER BY da.artifact_date DESC;

-- Streak tracker
CREATE VIEW IF NOT EXISTS v_streak AS
SELECT
    COUNT(*) AS consecutive_days
FROM (
    SELECT artifact_date,
           julianday(artifact_date) - ROW_NUMBER() OVER (ORDER BY artifact_date) AS grp
    FROM daily_artifacts
    ORDER BY artifact_date DESC
) sub
WHERE grp = (
    SELECT julianday(artifact_date) - ROW_NUMBER() OVER (ORDER BY artifact_date)
    FROM daily_artifacts
    ORDER BY artifact_date DESC
    LIMIT 1
);
