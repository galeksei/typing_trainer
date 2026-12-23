from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from backend.curriculum import LESSONS, get_lesson, get_next_lesson_id


DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "typing_trainer.db"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def evaluate_exam(
    lesson: Dict[str, Any],
    wpm: float,
    accuracy: float,
    errors: int,
    completed_text: bool = True,
) -> tuple[bool, int, List[str]]:
    """Evaluate a graduating Rhythm Exam against the lesson's WPM and error gates."""
    exam = lesson["exam"]
    min_wpm = float(exam["min_wpm"])
    star2_wpm = float(exam["star2_wpm"])
    star3_wpm = float(exam["star3_wpm"])
    max_errors = int(exam["max_errors"])

    fail_reasons: List[str] = []
    if not completed_text:
        fail_reasons.append("Did not finish before the beat crossed the finish line")
    if errors > max_errors:
        fail_reasons.append(f"Too many errors ({errors} mistakes, max {max_errors} allowed)")
    if completed_text and wpm < min_wpm:
        fail_reasons.append(f"Pace too slow ({wpm:.1f} WPM, need at least {min_wpm:.0f} WPM)")

    if fail_reasons:
        return False, 0, fail_reasons

    if wpm >= star3_wpm and errors <= 1 and accuracy >= 97.0:
        return True, 3, []
    if wpm >= star2_wpm and errors <= max(1, max_errors - 1) and accuracy >= 93.0:
        return True, 2, []
    return True, 1, []


class Database:
    def __init__(self, db_path: Optional[str | Path] = None) -> None:
        env_path = os.environ.get("TYPING_TRAINER_DB")
        self.db_path = Path(db_path or env_path or DEFAULT_DB_PATH)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS profiles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    created_at TEXT NOT NULL,
                    last_active_at TEXT NOT NULL,
                    current_lesson_id TEXT,
                    current_exercise_index INTEGER NOT NULL DEFAULT 0
                );

                CREATE TABLE IF NOT EXISTS lesson_progress (
                    profile_id INTEGER NOT NULL,
                    lesson_id TEXT NOT NULL,
                    completed INTEGER NOT NULL DEFAULT 0,
                    best_wpm REAL NOT NULL DEFAULT 0,
                    best_accuracy REAL NOT NULL DEFAULT 0,
                    stars INTEGER NOT NULL DEFAULT 0,
                    attempts INTEGER NOT NULL DEFAULT 0,
                    exercise_index INTEGER NOT NULL DEFAULT 0,
                    updated_at TEXT NOT NULL,
                    PRIMARY KEY (profile_id, lesson_id),
                    FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS session_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    profile_id INTEGER NOT NULL,
                    lesson_id TEXT NOT NULL,
                    lesson_title TEXT NOT NULL,
                    mode TEXT NOT NULL DEFAULT 'lesson',
                    wpm REAL NOT NULL,
                    accuracy REAL NOT NULL,
                    errors INTEGER NOT NULL,
                    total_chars INTEGER NOT NULL,
                    duration_sec REAL NOT NULL,
                    passed INTEGER NOT NULL DEFAULT 0,
                    stars INTEGER NOT NULL DEFAULT 0,
                    completed_at TEXT NOT NULL,
                    FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS key_stats (
                    profile_id INTEGER NOT NULL,
                    char TEXT NOT NULL,
                    hits INTEGER NOT NULL DEFAULT 0,
                    misses INTEGER NOT NULL DEFAULT 0,
                    PRIMARY KEY (profile_id, char),
                    FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE
                );
                """
            )
            # Safe schema upgrade for existing databases created before exam leaderboard columns
            cols = {
                row["name"]
                for row in conn.execute("PRAGMA table_info(session_history)").fetchall()
            }
            if "passed" not in cols:
                conn.execute(
                    "ALTER TABLE session_history ADD COLUMN passed INTEGER NOT NULL DEFAULT 0"
                )
            if "stars" not in cols:
                conn.execute(
                    "ALTER TABLE session_history ADD COLUMN stars INTEGER NOT NULL DEFAULT 0"
                )

    # --- Profiles ---

    def list_profiles(self) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT id, name, created_at, last_active_at, current_lesson_id, current_exercise_index
                FROM profiles
                ORDER BY last_active_at DESC, id ASC
                """
            ).fetchall()
            return [dict(r) for r in rows]

    def get_profile(self, profile_id: int) -> Optional[Dict[str, Any]]:
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT id, name, created_at, last_active_at, current_lesson_id, current_exercise_index
                FROM profiles
                WHERE id = ?
                """,
                (profile_id,),
            ).fetchone()
            return dict(row) if row else None

    def create_profile(self, name: str) -> Dict[str, Any]:
        cleaned = name.strip()
        if not cleaned:
            raise ValueError("Profile name cannot be empty.")
        now = _utc_now()
        first_lesson = LESSONS[0]["id"]
        with self._connect() as conn:
            try:
                cur = conn.execute(
                    """
                    INSERT INTO profiles (name, created_at, last_active_at, current_lesson_id, current_exercise_index)
                    VALUES (?, ?, ?, ?, 0)
                    """,
                    (cleaned, now, now, first_lesson),
                )
            except sqlite3.IntegrityError as exc:
                raise ValueError(f"Profile '{cleaned}' already exists.") from exc
            profile_id = cur.lastrowid
        profile = self.get_profile(int(profile_id))
        assert profile is not None
        return profile

    def delete_profile(self, profile_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM profiles WHERE id = ?", (profile_id,))
            return cur.rowcount > 0

    def touch_profile(self, profile_id: int) -> None:
        with self._connect() as conn:
            conn.execute(
                "UPDATE profiles SET last_active_at = ? WHERE id = ?",
                (_utc_now(), profile_id),
            )

    # --- Progress & Checkpoints ---

    def save_checkpoint(self, profile_id: int, lesson_id: str, exercise_index: int) -> Optional[Dict[str, Any]]:
        profile = self.get_profile(profile_id)
        if not profile:
            return None
        lesson = get_lesson(lesson_id)
        if not lesson:
            raise ValueError(f"Unknown lesson_id: {lesson_id}")
        # Index 0..N-1 are practice exercises; index N represents the Graduating Exam
        clamped_idx = max(0, min(exercise_index, len(lesson["exercises"])))
        now = _utc_now()
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE profiles
                SET current_lesson_id = ?, current_exercise_index = ?, last_active_at = ?
                WHERE id = ?
                """,
                (lesson_id, clamped_idx, now, profile_id),
            )
            conn.execute(
                """
                INSERT INTO lesson_progress (
                    profile_id, lesson_id, completed, best_wpm, best_accuracy, stars, attempts, exercise_index, updated_at
                ) VALUES (?, ?, 0, 0, 0, 0, 0, ?, ?)
                ON CONFLICT(profile_id, lesson_id) DO UPDATE SET
                    exercise_index = excluded.exercise_index,
                    updated_at = excluded.updated_at
                """,
                (profile_id, lesson_id, clamped_idx, now),
            )
        return self.get_profile(profile_id)

    def record_attempt(
        self,
        profile_id: int,
        lesson_id: str,
        lesson_title: str,
        mode: str,
        exercise_index: int,
        is_lesson_complete: bool,
        wpm: float,
        accuracy: float,
        errors: int,
        total_chars: int,
        duration_sec: float,
        key_stats: Dict[str, Dict[str, int]],
        completed_text: bool = True,
    ) -> Dict[str, Any]:
        profile = self.get_profile(profile_id)
        if not profile:
            raise KeyError("Profile not found")

        now = _utc_now()
        rounded_wpm = round(wpm, 1)
        rounded_acc = round(accuracy, 1)

        exam_passed: Optional[bool] = None
        fail_reasons: List[str] = []
        stars_earned = 0
        lesson = get_lesson(lesson_id) if mode in ("lesson", "exam") else None

        if lesson and mode == "exam":
            exam_passed, stars_earned, fail_reasons = evaluate_exam(
                lesson=lesson,
                wpm=rounded_wpm,
                accuracy=rounded_acc,
                errors=errors,
                completed_text=completed_text,
            )

        with self._connect() as conn:
            # 1. Record session history
            cur = conn.execute(
                """
                INSERT INTO session_history (
                    profile_id, lesson_id, lesson_title, mode, wpm, accuracy, errors, total_chars, duration_sec, passed, stars, completed_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    profile_id,
                    lesson_id,
                    lesson_title,
                    mode,
                    rounded_wpm,
                    rounded_acc,
                    errors,
                    total_chars,
                    round(duration_sec, 2),
                    1 if exam_passed else 0,
                    stars_earned,
                    now,
                ),
            )
            session_id = int(cur.lastrowid)

            # 2. Update per-key stats
            for ch, delta in key_stats.items():
                if not ch or len(ch) != 1:
                    continue
                norm_ch = ch.lower()
                hits = int(delta.get("hits", 0))
                misses = int(delta.get("misses", 0))
                if hits == 0 and misses == 0:
                    continue
                conn.execute(
                    """
                    INSERT INTO key_stats (profile_id, char, hits, misses)
                    VALUES (?, ?, ?, ?)
                    ON CONFLICT(profile_id, char) DO UPDATE SET
                        hits = key_stats.hits + excluded.hits,
                        misses = key_stats.misses + excluded.misses
                    """,
                    (profile_id, norm_ch, hits, misses),
                )

            # 3. Update lesson progress & resume checkpoint for curriculum lessons / exams
            if lesson:
                total_exercises = len(lesson["exercises"])
                existing = conn.execute(
                    """
                    SELECT completed, best_wpm, best_accuracy, stars, attempts
                    FROM lesson_progress
                    WHERE profile_id = ? AND lesson_id = ?
                    """,
                    (profile_id, lesson_id),
                ).fetchone()

                best_wpm = max(existing["best_wpm"], rounded_wpm) if existing else rounded_wpm
                best_acc = max(existing["best_accuracy"], rounded_acc) if existing else rounded_acc
                attempts = (existing["attempts"] + 1) if existing else 1

                if mode == "exam":
                    completed_flag = 1 if exam_passed else (existing["completed"] if existing else 0)
                    best_stars = max(existing["stars"], stars_earned) if existing else stars_earned
                    if exam_passed:
                        stored_ex_idx = 0
                        next_lesson_id = get_next_lesson_id(lesson_id) or lesson_id
                        next_ex_idx = 0
                    else:
                        # Keep checkpoint pinned right at the Graduating Exam
                        stored_ex_idx = total_exercises
                        next_lesson_id = lesson_id
                        next_ex_idx = total_exercises
                else:
                    # Practice exercise: advance toward the Graduating Exam (index == total_exercises)
                    completed_flag = existing["completed"] if existing else 0
                    best_stars = existing["stars"] if existing else 0
                    stored_ex_idx = min(exercise_index + 1, total_exercises)
                    next_lesson_id = lesson_id
                    next_ex_idx = stored_ex_idx

                conn.execute(
                    """
                    INSERT INTO lesson_progress (
                        profile_id, lesson_id, completed, best_wpm, best_accuracy, stars, attempts, exercise_index, updated_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(profile_id, lesson_id) DO UPDATE SET
                        completed = excluded.completed,
                        best_wpm = excluded.best_wpm,
                        best_accuracy = excluded.best_accuracy,
                        stars = excluded.stars,
                        attempts = excluded.attempts,
                        exercise_index = excluded.exercise_index,
                        updated_at = excluded.updated_at
                    """,
                    (
                        profile_id,
                        lesson_id,
                        completed_flag,
                        best_wpm,
                        best_acc,
                        best_stars,
                        attempts,
                        stored_ex_idx,
                        now,
                    ),
                )

                conn.execute(
                    """
                    UPDATE profiles
                    SET current_lesson_id = ?, current_exercise_index = ?, last_active_at = ?
                    WHERE id = ?
                    """,
                    (next_lesson_id, next_ex_idx, now, profile_id),
                )
            else:
                conn.execute(
                    "UPDATE profiles SET last_active_at = ? WHERE id = ?",
                    (now, profile_id),
                )

        result: Dict[str, Any] = {
            "session_id": session_id,
            "stars_earned": stars_earned,
            "exam_passed": exam_passed,
            "fail_reasons": fail_reasons,
            "dashboard": self.get_dashboard(profile_id),
        }
        if mode == "exam" and lesson:
            result["leaderboard"] = self.get_lesson_leaderboard(lesson_id)
        return result

    def get_lesson_leaderboard(self, lesson_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Return top passing exam runs for a given lesson across all profiles (including repeat runs)."""
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT
                    s.id AS session_id,
                    s.profile_id,
                    p.name AS profile_name,
                    s.wpm,
                    s.accuracy,
                    s.errors,
                    s.stars,
                    s.completed_at
                FROM session_history s
                JOIN profiles p ON p.id = s.profile_id
                WHERE s.lesson_id = ? AND s.mode = 'exam' AND s.passed = 1
                ORDER BY s.stars DESC, s.wpm DESC, s.errors ASC, s.accuracy DESC, s.completed_at ASC
                LIMIT ?
                """,
                (lesson_id, limit),
            ).fetchall()

        ranked: List[Dict[str, Any]] = []
        for idx, row in enumerate(rows, start=1):
            ranked.append(
                {
                    "rank": idx,
                    "session_id": int(row["session_id"]),
                    "profile_id": int(row["profile_id"]),
                    "profile_name": row["profile_name"],
                    "wpm": round(float(row["wpm"]), 1),
                    "accuracy": round(float(row["accuracy"]), 1),
                    "errors": int(row["errors"]),
                    "stars": int(row["stars"]),
                    "completed_at": row["completed_at"],
                }
            )
        return ranked

    def get_dashboard(self, profile_id: int) -> Dict[str, Any]:
        profile = self.get_profile(profile_id)
        if not profile:
            raise KeyError("Profile not found")

        with self._connect() as conn:
            prog_rows = conn.execute(
                """
                SELECT lesson_id, completed, best_wpm, best_accuracy, stars, attempts, exercise_index, updated_at
                FROM lesson_progress
                WHERE profile_id = ?
                """,
                (profile_id,),
            ).fetchall()

            session_rows = conn.execute(
                """
                SELECT id, lesson_id, lesson_title, mode, wpm, accuracy, errors, total_chars, duration_sec, completed_at
                FROM session_history
                WHERE profile_id = ?
                ORDER BY completed_at DESC, id DESC
                LIMIT 30
                """,
                (profile_id,),
            ).fetchall()

            key_rows = conn.execute(
                """
                SELECT char, hits, misses
                FROM key_stats
                WHERE profile_id = ?
                ORDER BY char ASC
                """,
                (profile_id,),
            ).fetchall()

            passed_exam_rows = conn.execute(
                """
                SELECT DISTINCT lesson_id
                FROM session_history
                WHERE profile_id = ? AND mode = 'exam' AND passed = 1
                """,
                (profile_id,),
            ).fetchall()
            passed_exam_ids = {r["lesson_id"] for r in passed_exam_rows}

            agg = conn.execute(
                """
                SELECT
                    COUNT(*) AS total_sessions,
                    COALESCE(AVG(wpm), 0) AS avg_wpm,
                    COALESCE(MAX(wpm), 0) AS best_wpm,
                    COALESCE(AVG(accuracy), 0) AS avg_accuracy,
                    COALESCE(SUM(total_chars), 0) AS total_chars
                FROM session_history
                WHERE profile_id = ?
                """,
                (profile_id,),
            ).fetchone()

        progress: Dict[str, Dict[str, Any]] = {}
        completed_lessons = 0
        total_stars = 0
        for row in prog_rows:
            is_comp = bool(row["completed"])
            if is_comp:
                completed_lessons += 1
            total_stars += int(row["stars"])
            progress[row["lesson_id"]] = {
                "lesson_id": row["lesson_id"],
                "completed": is_comp,
                "exam_passed": row["lesson_id"] in passed_exam_ids,
                "best_wpm": round(float(row["best_wpm"]), 1),
                "best_accuracy": round(float(row["best_accuracy"]), 1),
                "stars": int(row["stars"]),
                "attempts": int(row["attempts"]),
                "exercise_index": int(row["exercise_index"]),
                "updated_at": row["updated_at"],
            }

        key_stats: List[Dict[str, Any]] = []
        for row in key_rows:
            hits = int(row["hits"])
            misses = int(row["misses"])
            total = hits + misses
            acc = round((hits / total) * 100, 1) if total > 0 else 100.0
            key_stats.append(
                {
                    "char": row["char"],
                    "hits": hits,
                    "misses": misses,
                    "accuracy": acc,
                }
            )

        return {
            "profile": profile,
            "progress": progress,
            "sessions": [dict(r) for r in session_rows],
            "key_stats": key_stats,
            "summary": {
                "completed_lessons": completed_lessons,
                "total_lessons": len(LESSONS),
                "total_stars": total_stars,
                "max_stars": len(LESSONS) * 3,
                "total_sessions": int(agg["total_sessions"]),
                "avg_wpm": round(float(agg["avg_wpm"]), 1),
                "best_wpm": round(float(agg["best_wpm"]), 1),
                "avg_accuracy": round(float(agg["avg_accuracy"]), 1),
                "total_chars": int(agg["total_chars"]),
            },
        }

    def get_weak_keys(self, profile_id: int, limit: int = 6) -> List[str]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT char, hits, misses
                FROM key_stats
                WHERE profile_id = ? AND misses > 0
                """,
                (profile_id,),
            ).fetchall()

        scored = []
        for r in rows:
            ch = r["char"]
            if not ("а" <= ch <= "я" or ch == "ё"):
                continue
            hits = int(r["hits"])
            misses = int(r["misses"])
            total = hits + misses
            miss_rate = misses / max(total, 1)
            # Prioritize high miss rate and significant miss count
            score = miss_rate * 0.7 + min(misses / 20.0, 1.0) * 0.3
            scored.append((score, ch))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [ch for _, ch in scored[:limit]]
