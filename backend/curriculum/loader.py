from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml

from backend.curriculum.schemas import CourseMeta, CoursePack, LessonDef, StageDef


CONTENT_ROOT = Path(__file__).resolve().parent.parent.parent / "content"
DEFAULT_COURSE_ID = "ru_jcuken"


def _load_yaml(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def _load_word_bank(path: Path) -> List[str]:
    if not path.exists():
        return []
    words: List[str] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        words.append(line)
    return words


def load_course_pack(course_dir: Path) -> CoursePack:
    meta_raw = _load_yaml(course_dir / "meta.yaml")
    meta = CourseMeta.model_validate(meta_raw)

    stages_raw = _load_yaml(course_dir / "stages.yaml")
    stages_list = stages_raw["stages"] if isinstance(stages_raw, dict) else stages_raw
    stages = [StageDef.model_validate(item) for item in stages_list]

    lessons_dir = course_dir / "lessons"
    lesson_files = sorted(lessons_dir.glob("*.yaml"))
    if not lesson_files:
        raise ValueError(f"No lesson YAML files found in {lessons_dir}")

    lessons = [LessonDef.model_validate(_load_yaml(f)) for f in lesson_files]
    lessons.sort(key=lambda item: item.number)

    word_bank = _load_word_bank(course_dir / "word_bank.txt")
    return CoursePack(meta=meta, stages=stages, lessons=lessons, word_bank=word_bank)


@lru_cache(maxsize=1)
def load_all_courses(content_root: Path = CONTENT_ROOT) -> Dict[str, CoursePack]:
    courses: Dict[str, CoursePack] = {}
    if not content_root.exists():
        raise FileNotFoundError(f"Content directory not found: {content_root}")

    for meta_file in sorted(content_root.glob("*/meta.yaml")):
        pack = load_course_pack(meta_file.parent)
        courses[pack.meta.id] = pack

    if not courses:
        raise ValueError(f"No language/course packs found in {content_root}")
    return courses


def list_courses() -> List[Dict[str, Any]]:
    courses = load_all_courses()
    return [
        {
            **pack.meta.model_dump(),
            "stage_count": len(pack.stages),
            "lesson_count": len(pack.lessons),
        }
        for pack in courses.values()
    ]


def get_course(course_id: str = DEFAULT_COURSE_ID) -> Optional[CoursePack]:
    return load_all_courses().get(course_id)


def get_curriculum(course_id: str = DEFAULT_COURSE_ID) -> Dict[str, Any]:
    pack = get_course(course_id)
    if not pack:
        raise KeyError(f"Unknown course_id: {course_id}")
    return {
        "course": pack.meta.model_dump(),
        "stages": [s.model_dump() for s in pack.stages],
        "lessons": [l.model_dump() for l in pack.lessons],
    }


def get_lesson(lesson_id: str, course_id: str = DEFAULT_COURSE_ID) -> Optional[Dict[str, Any]]:
    pack = get_course(course_id)
    if not pack:
        return None
    for lesson in pack.lessons:
        if lesson.id == lesson_id:
            return lesson.model_dump()
    return None


def get_next_lesson_id(lesson_id: str, course_id: str = DEFAULT_COURSE_ID) -> Optional[str]:
    pack = get_course(course_id)
    if not pack:
        return None
    for idx, lesson in enumerate(pack.lessons):
        if lesson.id == lesson_id and idx + 1 < len(pack.lessons):
            return pack.lessons[idx + 1].id
    return None
