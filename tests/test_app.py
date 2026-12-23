from __future__ import annotations

from pathlib import Path
import pytest
from pydantic import ValidationError
from fastapi.testclient import TestClient

from backend.curriculum import LESSONS, STAGES, load_course_pack
from backend.main import create_app


def make_client(tmp_path: Path) -> TestClient:
    db_file = tmp_path / "test_trainer.db"
    app = create_app(db_path=db_file)
    return TestClient(app)


def test_curriculum_progression_and_exam_alphabet_coverage():
    assert len(LESSONS) == 15
    stage_ids = {s["id"] for s in STAGES}
    allowed = {" "}

    for idx, lesson in enumerate(LESSONS, start=1):
        assert lesson["number"] == idx
        assert lesson["stage_id"] in stage_ids
        assert len(lesson["exercises"]) >= 3

        exam = lesson["exam"]
        assert exam["text"]
        assert 10 <= exam["min_wpm"] < exam["star2_wpm"] < exam["star3_wpm"]
        assert exam["max_errors"] >= 1

        if idx <= 9:
            allowed.update(lesson["new_keys"])
            for ex in lesson["exercises"]:
                for ch in ex["text"]:
                    assert ch in allowed, (
                        f"Lesson {idx} ({lesson['id']}) exercise '{ex['title']}' "
                        f"uses unintroduced char {ch!r}"
                    )
            for ch in exam["text"]:
                assert ch in allowed, (
                    f"Lesson {idx} ({lesson['id']}) exam uses unintroduced char {ch!r}"
                )

    # All 33 Russian lowercase letters covered by Lesson 9
    expected_alphabet = set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
    assert expected_alphabet.issubset(allowed)


def test_profiles_crud_and_case_insensitive_uniqueness(tmp_path: Path):
    client = make_client(tmp_path)

    r = client.get("/api/profiles")
    assert r.status_code == 200
    assert r.json()["profiles"] == []

    r1 = client.post("/api/profiles", json={"name": "Alexey"})
    assert r1.status_code == 201
    p1 = r1.json()["profile"]
    assert p1["name"] == "Alexey"
    assert p1["current_lesson_id"] == "home-core"
    assert p1["current_exercise_index"] == 0

    dup = client.post("/api/profiles", json={"name": "alexey"})
    assert dup.status_code == 400

    r2 = client.post("/api/profiles", json={"name": "Elena"})
    assert r2.status_code == 201
    p2 = r2.json()["profile"]

    assert len(client.get("/api/profiles").json()["profiles"]) == 2

    del_res = client.delete(f"/api/profiles/{p2['id']}")
    assert del_res.status_code == 200
    assert len(client.get("/api/profiles").json()["profiles"]) == 1


def test_practice_checkpoint_and_graduating_exam_gates(tmp_path: Path):
    db_file = tmp_path / "persist.db"
    client = TestClient(create_app(db_path=db_file))

    pid = client.post("/api/profiles", json={"name": "Ivan"}).json()["profile"]["id"]
    lesson1 = LESSONS[0]
    exam_slot = len(lesson1["exercises"])  # 3

    # Finish last practice exercise -> advances checkpoint to Exam slot, NOT graduated yet
    prac = client.post(
        f"/api/profiles/{pid}/attempts",
        json={
            "lesson_id": "home-core",
            "mode": "lesson",
            "exercise_index": exam_slot - 1,
            "is_lesson_complete": False,
            "wpm": 24.0,
            "accuracy": 96.0,
            "errors": 2,
            "total_chars": 55,
            "duration_sec": 27.0,
            "key_stats": {"а": {"hits": 15, "misses": 0}},
        },
    )
    assert prac.status_code == 200
    dash_p = prac.json()["dashboard"]
    assert dash_p["profile"]["current_lesson_id"] == "home-core"
    assert dash_p["profile"]["current_exercise_index"] == exam_slot
    assert dash_p["progress"]["home-core"]["completed"] is False
    assert dash_p["progress"]["home-core"]["stars"] == 0

    # Fail Exam #1: too many errors (5 > 4 allowed)
    fail_err = client.post(
        f"/api/profiles/{pid}/attempts",
        json={
            "lesson_id": "home-core",
            "mode": "exam",
            "exercise_index": exam_slot,
            "completed_text": False,
            "wpm": 22.0,
            "accuracy": 85.0,
            "errors": 5,
            "total_chars": 40,
            "duration_sec": 21.0,
            "key_stats": {"в": {"hits": 6, "misses": 5}},
        },
    )
    assert fail_err.status_code == 200
    assert fail_err.json()["exam_passed"] is False
    assert fail_err.json()["stars_earned"] == 0
    assert len(fail_err.json()["fail_reasons"]) >= 1
    assert fail_err.json()["dashboard"]["progress"]["home-core"]["completed"] is False
    assert fail_err.json()["dashboard"]["profile"]["current_exercise_index"] == exam_slot

    # Fail Exam #2: completed text, clean errors, but WPM below min_wpm (12 < 15)
    fail_wpm = client.post(
        f"/api/profiles/{pid}/attempts",
        json={
            "lesson_id": "home-core",
            "mode": "exam",
            "exercise_index": exam_slot,
            "completed_text": True,
            "wpm": 12.0,
            "accuracy": 99.0,
            "errors": 1,
            "total_chars": 72,
            "duration_sec": 72.0,
            "key_stats": {"л": {"hits": 14, "misses": 1}},
        },
    )
    assert fail_wpm.status_code == 200
    assert fail_wpm.json()["exam_passed"] is False
    assert any("Pace too slow" in r for r in fail_wpm.json()["fail_reasons"])

    # Pass Exam #3 with 1 star (17 WPM >= 15, 3 errors <= 4)
    pass_1 = client.post(
        f"/api/profiles/{pid}/attempts",
        json={
            "lesson_id": "home-core",
            "mode": "exam",
            "exercise_index": exam_slot,
            "completed_text": True,
            "wpm": 17.5,
            "accuracy": 95.0,
            "errors": 3,
            "total_chars": 72,
            "duration_sec": 49.0,
            "key_stats": {"о": {"hits": 20, "misses": 0}},
        },
    )
    assert pass_1.status_code == 200
    assert pass_1.json()["exam_passed"] is True
    assert pass_1.json()["stars_earned"] == 1
    dash1 = pass_1.json()["dashboard"]
    assert dash1["progress"]["home-core"]["completed"] is True
    assert dash1["progress"]["home-core"]["stars"] == 1
    assert dash1["profile"]["current_lesson_id"] == "home-full"
    assert dash1["profile"]["current_exercise_index"] == 0

    # Replay Exam #4 for 3 stars (31 WPM >= 28, 1 error <= 1, 98.6% >= 97%)
    pass_3 = client.post(
        f"/api/profiles/{pid}/attempts",
        json={
            "lesson_id": "home-core",
            "mode": "exam",
            "exercise_index": exam_slot,
            "completed_text": True,
            "wpm": 31.0,
            "accuracy": 98.6,
            "errors": 1,
            "total_chars": 72,
            "duration_sec": 28.0,
            "key_stats": {"а": {"hits": 20, "misses": 0}},
        },
    )
    assert pass_3.status_code == 200
    assert pass_3.json()["exam_passed"] is True
    assert pass_3.json()["stars_earned"] == 3

    # Verify durable persistence across app restarts
    client2 = TestClient(create_app(db_path=db_file))
    reloaded = client2.get(f"/api/profiles/{pid}/dashboard").json()
    assert reloaded["profile"]["current_lesson_id"] == "home-full"
    assert reloaded["summary"]["completed_lessons"] == 1
    assert reloaded["summary"]["total_stars"] == 3
    assert len(reloaded["sessions"]) == 5


def test_weak_keys_drill_personalization(tmp_path: Path):
    client = make_client(tmp_path)
    pid = client.post("/api/profiles", json={"name": "Olga"}).json()["profile"]["id"]

    d0 = client.get(f"/api/profiles/{pid}/weak-keys-drill").json()
    assert d0["personalized"] is False
    assert len(d0["exercises"]) == 2

    client.post(
        f"/api/profiles/{pid}/attempts",
        json={
            "lesson_id": "home-full",
            "mode": "lesson",
            "exercise_index": 0,
            "is_lesson_complete": False,
            "wpm": 18.0,
            "accuracy": 82.0,
            "errors": 6,
            "total_chars": 40,
            "duration_sec": 25.0,
            "key_stats": {
                "ж": {"hits": 3, "misses": 4},
                "ф": {"hits": 4, "misses": 2},
                "а": {"hits": 15, "misses": 0},
            },
        },
    )

    d1 = client.get(f"/api/profiles/{pid}/weak-keys-drill").json()
    assert d1["personalized"] is True
    assert "ж" in d1["focus_keys"]
    assert "ф" in d1["focus_keys"]
    assert "а" not in d1["focus_keys"]


def test_exam_leaderboard_across_profiles(tmp_path: Path):
    client = make_client(tmp_path)
    p1 = client.post("/api/profiles", json={"name": "Alexey"}).json()["profile"]["id"]
    p2 = client.post("/api/profiles", json={"name": "Masha"}).json()["profile"]["id"]
    p3 = client.post("/api/profiles", json={"name": "Dima"}).json()["profile"]["id"]
    exam_slot = len(LESSONS[0]["exercises"])

    # Empty initially
    lb0 = client.get("/api/lessons/home-core/leaderboard").json()
    assert lb0["entries"] == []

    # Dima fails -> should NOT appear on leaderboard
    fail_res = client.post(
        f"/api/profiles/{p3}/attempts",
        json={
            "lesson_id": "home-core",
            "mode": "exam",
            "exercise_index": exam_slot,
            "completed_text": True,
            "wpm": 11.0,
            "accuracy": 95.0,
            "errors": 1,
            "total_chars": 72,
            "duration_sec": 78.0,
            "key_stats": {},
        },
    ).json()
    assert fail_res["exam_passed"] is False
    assert fail_res["leaderboard"] == []

    # Alexey passes with 1 star (18 WPM, 3 errors)
    client.post(
        f"/api/profiles/{p1}/attempts",
        json={
            "lesson_id": "home-core",
            "mode": "exam",
            "exercise_index": exam_slot,
            "completed_text": True,
            "wpm": 18.0,
            "accuracy": 95.0,
            "errors": 3,
            "total_chars": 72,
            "duration_sec": 48.0,
            "key_stats": {},
        },
    )

    # Masha passes with 3 stars (30 WPM, 0 errors)
    client.post(
        f"/api/profiles/{p2}/attempts",
        json={
            "lesson_id": "home-core",
            "mode": "exam",
            "exercise_index": exam_slot,
            "completed_text": True,
            "wpm": 30.0,
            "accuracy": 100.0,
            "errors": 0,
            "total_chars": 72,
            "duration_sec": 28.8,
            "key_stats": {},
        },
    )

    # Alexey retries and gets 3 stars with faster WPM (34 WPM, 1 error) -> BOTH runs kept in Top 10!
    ret = client.post(
        f"/api/profiles/{p1}/attempts",
        json={
            "lesson_id": "home-core",
            "mode": "exam",
            "exercise_index": exam_slot,
            "completed_text": True,
            "wpm": 34.0,
            "accuracy": 98.6,
            "errors": 1,
            "total_chars": 72,
            "duration_sec": 25.4,
            "key_stats": {},
        },
    ).json()

    lb = ret["leaderboard"]
    assert len(lb) == 3
    assert lb[0]["rank"] == 1
    assert lb[0]["profile_name"] == "Alexey"
    assert lb[0]["stars"] == 3
    assert lb[0]["wpm"] == 34.0
    assert lb[0]["session_id"] == ret["session_id"]
    assert lb[0]["completed_at"]
    assert lb[1]["rank"] == 2
    assert lb[1]["profile_name"] == "Masha"
    assert lb[1]["stars"] == 3
    assert lb[1]["wpm"] == 30.0
    assert lb[2]["rank"] == 3
    assert lb[2]["profile_name"] == "Alexey"
    assert lb[2]["stars"] == 1
    assert lb[2]["wpm"] == 18.0

    # Add 9 more passing runs -> leaderboard caps cleanly at Top 10
    for i in range(9):
        client.post(
            f"/api/profiles/{p2}/attempts",
            json={
                "lesson_id": "home-core",
                "mode": "exam",
                "exercise_index": exam_slot,
                "completed_text": True,
                "wpm": 20.0 + i,
                "accuracy": 96.0,
                "errors": 2,
                "total_chars": 72,
                "duration_sec": 35.0,
                "key_stats": {},
            },
        )

    lb_top10 = client.get("/api/lessons/home-core/leaderboard").json()["entries"]
    assert len(lb_top10) == 10
    assert lb_top10[0]["wpm"] == 34.0
    assert lb_top10[0]["rank"] == 1
    assert lb_top10[9]["rank"] == 10


def test_courses_api_and_multi_language_pack_loader(tmp_path: Path):
    client = make_client(tmp_path)

    res = client.get("/api/courses")
    assert res.status_code == 200
    body = res.json()
    assert body["default_course_id"] == "ru_jcuken"
    assert any(
        c["id"] == "ru_jcuken" and c["stage_count"] == 5 and c["lesson_count"] == 15
        for c in body["courses"]
    )

    curr = client.get("/api/curriculum", params={"course_id": "ru_jcuken"})
    assert curr.status_code == 200
    assert curr.json()["course"]["language_code"] == "ru"
    assert len(curr.json()["lessons"]) == 15

    missing = client.get("/api/curriculum", params={"course_id": "nonexistent"})
    assert missing.status_code == 404

    # Verify a brand-new language pack loads and validates cleanly
    de_dir = tmp_path / "de_qwertz"
    (de_dir / "lessons").mkdir(parents=True)
    (de_dir / "meta.yaml").write_text(
        """
id: de_qwertz
language_code: de
language_name: German
native_name: Deutsch
layout_name: QWERTZ
title: German QWERTZ Touch Typing
description: Starter German typing pack
alphabet: "abcdefghijklmnopqrstuvwxyzäöüß"
fallback_weak_keys: ["ä", "ö", "ü", "ß"]
""",
        encoding="utf-8",
    )
    (de_dir / "stages.yaml").write_text(
        """
stages:
  - id: home
    order: "1"
    title: "Stage 1: Home Row"
    ru_title: "Grundreihe"
    description: "Home row keys"
""",
        encoding="utf-8",
    )
    (de_dir / "lessons" / "01_home.yaml").write_text(
        """
id: de-home
number: 1
stage_id: home
title: Home Row
ru_title: Grundreihe
new_keys: ["a", "s", "d", "f"]
description: "First German lesson"
exercises:
  - title: Drill 1
    text: "asdf fdsa"
exam:
  title: Home Beat Exam
  text: "asdf fdsa asdf"
  min_wpm: 15
  star2_wpm: 22
  star3_wpm: 30
  max_errors: 3
""",
        encoding="utf-8",
    )
    (de_dir / "word_bank.txt").write_text("# comment\nstraße\nüber\n", encoding="utf-8")

    pack = load_course_pack(de_dir)
    assert pack.meta.id == "de_qwertz"
    assert len(pack.lessons) == 1
    assert pack.word_bank == ["straße", "über"]

    # Invalid exam WPM ordering should fail Pydantic validation
    (de_dir / "lessons" / "01_home.yaml").write_text(
        """
id: de-home
number: 1
stage_id: home
title: Home Row
description: "Broken WPM tiers"
exercises:
  - title: Drill 1
    text: "asdf"
exam:
  title: Broken Exam
  text: "asdf"
  min_wpm: 30
  star2_wpm: 20
  star3_wpm: 10
  max_errors: 3
""",
        encoding="utf-8",
    )
    with pytest.raises(ValidationError):
        load_course_pack(de_dir)


def test_frontend_routes_served(tmp_path: Path):
    client = make_client(tmp_path)
    assert client.get("/api/health").json() == {"status": "ok"}
    html = client.get("/")
    assert html.status_code == 200
    assert "Клавиатура" in html.text
    assert "examHud" in html.text
    assert "examLeaderboard" in html.text
    assert client.get("/static/styles.css").status_code == 200
    assert client.get("/static/app.js").status_code == 200
