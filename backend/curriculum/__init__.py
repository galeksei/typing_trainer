"""Data-driven curriculum package organized by language/layout packs under content/."""

from __future__ import annotations

from typing import Any, Dict, List

from backend.curriculum.drills import generate_weak_keys_drill
from backend.curriculum.loader import (
    CONTENT_ROOT,
    DEFAULT_COURSE_ID,
    get_course,
    get_curriculum,
    get_lesson,
    get_next_lesson_id,
    list_courses,
    load_all_courses,
    load_course_pack,
)

_default_curriculum = get_curriculum(DEFAULT_COURSE_ID)
_default_pack = get_course(DEFAULT_COURSE_ID)
assert _default_pack is not None

STAGES: List[Dict[str, Any]] = _default_curriculum["stages"]
LESSONS: List[Dict[str, Any]] = _default_curriculum["lessons"]
LESSON_BY_ID: Dict[str, Dict[str, Any]] = {lesson["id"]: lesson for lesson in LESSONS}
DRILL_WORDS: List[str] = list(_default_pack.word_bank)

__all__ = [
    "CONTENT_ROOT",
    "DEFAULT_COURSE_ID",
    "STAGES",
    "LESSONS",
    "LESSON_BY_ID",
    "DRILL_WORDS",
    "list_courses",
    "get_course",
    "get_curriculum",
    "get_lesson",
    "get_next_lesson_id",
    "generate_weak_keys_drill",
    "load_all_courses",
    "load_course_pack",
]
