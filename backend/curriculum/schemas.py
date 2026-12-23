from __future__ import annotations

from typing import List, Optional
from pydantic import BaseModel, Field, model_validator


class CourseMeta(BaseModel):
    id: str = Field(..., min_length=1)
    language_code: str = Field(..., min_length=2)
    language_name: str = Field(..., min_length=1)
    native_name: str = Field(..., min_length=1)
    layout_name: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1)
    description: str = Field(..., min_length=1)
    alphabet: str = Field(..., min_length=1)
    alphabet_lesson_limit: Optional[int] = Field(default=None, ge=1)
    fallback_weak_keys: List[str] = Field(default_factory=list)


class StageDef(BaseModel):
    id: str = Field(..., min_length=1)
    order: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1)
    ru_title: str = Field(default="")
    description: str = Field(..., min_length=1)


class ExerciseDef(BaseModel):
    title: str = Field(..., min_length=1)
    text: str = Field(..., min_length=1)


class ExamDef(BaseModel):
    title: str = Field(..., min_length=1)
    text: str = Field(..., min_length=1)
    min_wpm: int = Field(..., ge=5)
    star2_wpm: int = Field(..., ge=5)
    star3_wpm: int = Field(..., ge=5)
    max_errors: int = Field(..., ge=1)

    @model_validator(mode="after")
    def validate_wpm_tiers(self) -> "ExamDef":
        if not (self.min_wpm < self.star2_wpm < self.star3_wpm):
            raise ValueError(
                f"Exam WPM tiers must strictly increase: "
                f"{self.min_wpm} < {self.star2_wpm} < {self.star3_wpm}"
            )
        return self


class LessonDef(BaseModel):
    id: str = Field(..., min_length=1)
    number: int = Field(..., ge=1)
    stage_id: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1)
    ru_title: str = Field(default="")
    new_keys: List[str] = Field(default_factory=list)
    description: str = Field(..., min_length=1)
    tip: str = Field(default="")
    exercises: List[ExerciseDef] = Field(..., min_length=1)
    exam: ExamDef


class CoursePack(BaseModel):
    meta: CourseMeta
    stages: List[StageDef] = Field(..., min_length=1)
    lessons: List[LessonDef] = Field(..., min_length=1)
    word_bank: List[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_cross_references(self) -> "CoursePack":
        stage_ids = {s.id for s in self.stages}
        seen_lesson_ids = set()
        for idx, lesson in enumerate(self.lessons, start=1):
            if lesson.id in seen_lesson_ids:
                raise ValueError(f"Duplicate lesson id '{lesson.id}' in course '{self.meta.id}'")
            seen_lesson_ids.add(lesson.id)
            if lesson.stage_id not in stage_ids:
                raise ValueError(
                    f"Lesson '{lesson.id}' references unknown stage_id '{lesson.stage_id}'"
                )
            if lesson.number != idx:
                raise ValueError(
                    f"Lesson '{lesson.id}' has number {lesson.number}, expected sequential {idx}"
                )
        return self
