from __future__ import annotations

from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.curriculum import (
    DEFAULT_COURSE_ID,
    generate_weak_keys_drill,
    get_curriculum,
    get_lesson,
    list_courses,
)
from backend.database import Database
from backend.models import CheckpointUpdate, ExerciseAttemptIn, ProfileCreate


FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"


def create_app(db_path: Optional[str | Path] = None) -> FastAPI:
    app = FastAPI(title="Клавиатура — Russian Typing Trainer", version="1.0.0")
    db = Database(db_path=db_path)
    app.state.db = db

    @app.get("/api/health")
    def health() -> dict:
        return {"status": "ok"}

    @app.get("/api/courses")
    def courses() -> dict:
        return {"courses": list_courses(), "default_course_id": DEFAULT_COURSE_ID}

    @app.get("/api/curriculum")
    def curriculum(course_id: str = DEFAULT_COURSE_ID) -> dict:
        try:
            return get_curriculum(course_id)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=f"Unknown course_id: {course_id}") from exc

    # --- Profiles ---

    @app.get("/api/profiles")
    def list_profiles() -> dict:
        return {"profiles": db.list_profiles()}

    @app.post("/api/profiles", status_code=status.HTTP_201_CREATED)
    def create_profile(payload: ProfileCreate) -> dict:
        try:
            profile = db.create_profile(payload.name)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return {"profile": profile}

    @app.delete("/api/profiles/{profile_id}")
    def delete_profile(profile_id: int) -> dict:
        deleted = db.delete_profile(profile_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Profile not found.")
        return {"deleted": True, "profile_id": profile_id}

    # --- Progress & Sessions ---

    @app.get("/api/profiles/{profile_id}/dashboard")
    def get_dashboard(profile_id: int) -> dict:
        try:
            db.touch_profile(profile_id)
            return db.get_dashboard(profile_id)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail="Profile not found.") from exc

    @app.put("/api/profiles/{profile_id}/checkpoint")
    def save_checkpoint(profile_id: int, payload: CheckpointUpdate) -> dict:
        try:
            updated = db.save_checkpoint(profile_id, payload.lesson_id, payload.exercise_index)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        if not updated:
            raise HTTPException(status_code=404, detail="Profile not found.")
        return {"profile": updated}

    @app.post("/api/profiles/{profile_id}/attempts")
    def record_attempt(profile_id: int, payload: ExerciseAttemptIn) -> dict:
        lesson = get_lesson(payload.lesson_id) if payload.mode in ("lesson", "exam") else None
        if payload.mode in ("lesson", "exam") and not lesson:
            raise HTTPException(status_code=400, detail=f"Unknown lesson_id: {payload.lesson_id}")
        if payload.lesson_title:
            title = payload.lesson_title
        elif lesson and payload.mode == "exam":
            title = f"{lesson['title']} — Rhythm Exam"
        elif lesson:
            title = lesson["title"]
        else:
            title = "Custom Practice"
        key_stats_dict = {
            ch: {"hits": delta.hits, "misses": delta.misses}
            for ch, delta in payload.key_stats.items()
        }
        try:
            return db.record_attempt(
                profile_id=profile_id,
                lesson_id=payload.lesson_id,
                lesson_title=title,
                mode=payload.mode,
                exercise_index=payload.exercise_index,
                is_lesson_complete=payload.is_lesson_complete,
                wpm=payload.wpm,
                accuracy=payload.accuracy,
                errors=payload.errors,
                total_chars=payload.total_chars,
                duration_sec=payload.duration_sec,
                key_stats=key_stats_dict,
                completed_text=payload.completed_text,
            )
        except KeyError as exc:
            raise HTTPException(status_code=404, detail="Profile not found.") from exc

    @app.get("/api/lessons/{lesson_id}/leaderboard")
    def lesson_leaderboard(lesson_id: str) -> dict:
        lesson = get_lesson(lesson_id)
        if not lesson:
            raise HTTPException(status_code=404, detail=f"Unknown lesson_id: {lesson_id}")
        return {
            "lesson_id": lesson_id,
            "lesson_title": lesson["title"],
            "entries": db.get_lesson_leaderboard(lesson_id),
        }

    @app.get("/api/profiles/{profile_id}/weak-keys-drill")
    def weak_keys_drill(profile_id: int) -> dict:
        profile = db.get_profile(profile_id)
        if not profile:
            raise HTTPException(status_code=404, detail="Profile not found.")
        weak = db.get_weak_keys(profile_id)
        drill = generate_weak_keys_drill(weak)
        drill["personalized"] = len(weak) > 0
        return drill

    # --- Static Frontend ---

    if FRONTEND_DIR.exists():
        app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")

        @app.get("/", include_in_schema=False)
        def serve_index() -> FileResponse:
            return FileResponse(FRONTEND_DIR / "index.html")

    return app


app = create_app()
