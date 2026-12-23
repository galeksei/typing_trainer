from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from backend.curriculum.loader import DEFAULT_COURSE_ID, get_course


def generate_weak_keys_drill(
    weak_chars: List[str],
    course_id: str = DEFAULT_COURSE_ID,
    seed: Optional[int] = None,
) -> Dict[str, Any]:
    """Generate a targeted 2-exercise typing drill focused on weak keys for a course pack."""
    pack = get_course(course_id)
    if not pack:
        raise KeyError(f"Unknown course_id: {course_id}")

    rng = random.Random(seed)
    cleaned = [c.lower() for c in weak_chars if c.strip() and len(c) == 1]
    if not cleaned:
        cleaned = list(pack.meta.fallback_weak_keys) or list(pack.meta.alphabet[:6])
    focus = list(dict.fromkeys(cleaned))[:6]

    # Exercise 1: Focused key + pair patterns
    patterns: List[str] = [ch * 3 for ch in focus]
    for _ in range(12):
        a = rng.choice(focus)
        b = rng.choice(focus)
        patterns.append(f"{a}{b}{a}")
    ex1_text = " ".join(patterns[:16])

    # Exercise 2: Real words from the course word bank containing the weak letters
    word_bank = pack.word_bank
    matching_words = [w for w in word_bank if any(ch in w for ch in focus)]
    if len(matching_words) < 10 and word_bank:
        fallback = rng.sample(word_bank, min(14, len(word_bank)))
        matching_words = list(dict.fromkeys(matching_words + fallback))
    rng.shuffle(matching_words)
    selected_words = matching_words[:14]
    ex2_text = " ".join(selected_words) if selected_words else ex1_text

    return {
        "id": "weak-keys-drill",
        "course_id": course_id,
        "title": "Weak Keys Drill",
        "ru_title": "Тренировка сложных клавиш",
        "focus_keys": focus,
        "exercises": [
            {"title": "Targeted Key Patterns", "text": ex1_text},
            {"title": "Words with Your Weak Keys", "text": ex2_text},
        ],
    }
