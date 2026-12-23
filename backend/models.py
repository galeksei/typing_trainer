from __future__ import annotations

from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class ProfileCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=40)


class ProfileOut(BaseModel):
    id: int
    name: str
    created_at: str
    last_active_at: str
    current_lesson_id: Optional[str] = None
    current_exercise_index: int = 0


class CheckpointUpdate(BaseModel):
    lesson_id: str
    exercise_index: int = Field(ge=0)


class KeyStatDelta(BaseModel):
    hits: int = Field(default=0, ge=0)
    misses: int = Field(default=0, ge=0)


class ExerciseAttemptIn(BaseModel):
    lesson_id: str
    lesson_title: Optional[str] = None
    mode: str = Field(default="lesson")  # "lesson" | "exam" | "weak-keys" | "custom"
    exercise_index: int = Field(default=0, ge=0)
    is_lesson_complete: bool = False
    completed_text: bool = True
    wpm: float = Field(ge=0)
    accuracy: float = Field(ge=0, le=100)
    errors: int = Field(ge=0)
    total_chars: int = Field(ge=1)
    duration_sec: float = Field(ge=0)
    key_stats: Dict[str, KeyStatDelta] = Field(default_factory=dict)


class LessonProgressOut(BaseModel):
    lesson_id: str
    completed: bool
    best_wpm: float
    best_accuracy: float
    stars: int
    attempts: int
    exercise_index: int
    updated_at: Optional[str] = None


class SessionOut(BaseModel):
    id: int
    lesson_id: str
    lesson_title: str
    mode: str
    wpm: float
    accuracy: float
    errors: int
    total_chars: int
    duration_sec: float
    completed_at: str


class KeyStatOut(BaseModel):
    char: str
    hits: int
    misses: int
    accuracy: float


class ProfileDashboardOut(BaseModel):
    profile: ProfileOut
    progress: Dict[str, LessonProgressOut]
    sessions: List[SessionOut]
    key_stats: List[KeyStatOut]
    summary: Dict[str, float | int | Optional[str]]
