"""
Tests for the AWS Cloud Survival Flask API.
Run with: pytest tests/ -v
"""

import json
import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


# ── Health ──────────────────────────────────────────────────────────────────

def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
    assert "version" in data


# ── Index ───────────────────────────────────────────────────────────────────

def test_index_returns_html(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"AWS Cloud Survival" in resp.data


# ── Services ────────────────────────────────────────────────────────────────

def test_get_services(client):
    resp = client.get("/api/services")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    assert len(data) >= 26


def test_service_schema(client):
    resp = client.get("/api/services")
    services = resp.get_json()
    required_keys = {"id", "cat", "name", "icon", "cost", "upkeep", "color",
                     "cap", "proc_ms", "handles", "upgradeable", "desc"}
    for svc in services:
        for key in required_keys:
            assert key in svc, f"Service '{svc.get('id')}' missing key '{key}'"


def test_get_service_by_id(client):
    resp = client.get("/api/services/WAF")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["id"] == "WAF"
    assert data["cat"] == "security"


def test_get_service_not_found(client):
    resp = client.get("/api/services/INVALID_SERVICE")
    assert resp.status_code == 404


def test_all_service_ids_unique(client):
    resp = client.get("/api/services")
    services = resp.get_json()
    ids = [s["id"] for s in services]
    assert len(ids) == len(set(ids)), "Duplicate service IDs found"


def test_service_handles_are_valid_traffic_types(client):
    valid_types = {"ST", "RD", "WR", "UP", "SR", "STR", "DD", "AUTH", "ML"}
    resp = client.get("/api/services")
    services = resp.get_json()
    for svc in services:
        for t in svc["handles"]:
            assert t in valid_types, f"Service '{svc['id']}' has unknown traffic type '{t}'"


def test_service_costs_positive(client):
    resp = client.get("/api/services")
    services = resp.get_json()
    for svc in services:
        assert svc["cost"] > 0, f"Service '{svc['id']}' has non-positive cost"
        assert svc["upkeep"] >= 0, f"Service '{svc['id']}' has negative upkeep"
        assert svc["cap"] > 0, f"Service '{svc['id']}' has non-positive capacity"


# ── Categories ──────────────────────────────────────────────────────────────

def test_get_categories(client):
    resp = client.get("/api/categories")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    assert len(data) == 10


def test_category_schema(client):
    resp = client.get("/api/categories")
    categories = resp.get_json()
    for cat in categories:
        assert "id" in cat
        assert "label" in cat


def test_all_service_categories_exist(client):
    cat_resp = client.get("/api/categories")
    svc_resp = client.get("/api/services")
    valid_cats = {c["id"] for c in cat_resp.get_json()}
    services = svc_resp.get_json()
    for svc in services:
        assert svc["cat"] in valid_cats, \
            f"Service '{svc['id']}' has unknown category '{svc['cat']}'"


# ── Waves ───────────────────────────────────────────────────────────────────

def test_get_waves(client):
    resp = client.get("/api/waves")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    assert len(data) == 16


def test_wave_schema(client):
    resp = client.get("/api/waves")
    waves = resp.get_json()
    for wave in waves:
        assert "n" in wave
        assert "label" in wave
        assert "rps" in wave
        assert "mix" in wave
        assert "desc" in wave


def test_waves_are_ordered(client):
    resp = client.get("/api/waves")
    waves = resp.get_json()
    for i, wave in enumerate(waves):
        assert wave["n"] == i + 1, f"Wave order mismatch at index {i}"


def test_waves_rps_increases(client):
    resp = client.get("/api/waves")
    waves = resp.get_json()
    for i in range(1, len(waves)):
        assert waves[i]["rps"] >= waves[i - 1]["rps"], \
            f"Wave {waves[i]['n']} RPS should not be less than wave {waves[i-1]['n']}"


def test_wave_mix_sums_to_100(client):
    resp = client.get("/api/waves")
    waves = resp.get_json()
    for wave in waves:
        total = sum(wave["mix"].values())
        assert total == 100, f"Wave {wave['n']} traffic mix sums to {total}, expected 100"


def test_get_wave_by_number(client):
    resp = client.get("/api/waves/5")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["n"] == 5
    assert data["label"] == "DDoS Wave"


def test_get_wave_not_found(client):
    resp = client.get("/api/waves/99")
    assert resp.status_code == 404


# ── Quiz ─────────────────────────────────────────────────────────────────────

def test_get_quiz_questions(client):
    resp = client.get("/api/quiz")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    assert len(data) >= 40


def test_quiz_no_answers_exposed(client):
    resp = client.get("/api/quiz")
    questions = resp.get_json()
    for q in questions:
        assert "ans" not in q, "Answer should not be exposed in /api/quiz"
        assert "expl" not in q, "Explanation should not be exposed in /api/quiz"


def test_quiz_schema(client):
    resp = client.get("/api/quiz")
    questions = resp.get_json()
    for q in questions:
        assert "wave" in q
        assert "reward" in q
        assert "exam" in q
        assert "q" in q
        assert "opts" in q
        assert len(q["opts"]) == 4, "Each question must have exactly 4 options"


def test_quiz_exam_types_valid(client):
    valid_exams = {"SAA", "SAP", "SCS"}
    resp = client.get("/api/quiz")
    questions = resp.get_json()
    for q in questions:
        assert q["exam"] in valid_exams, f"Unknown exam type '{q['exam']}'"


def test_get_quiz_for_wave(client):
    resp = client.get("/api/quiz/wave/5")
    assert resp.status_code == 200
    data = resp.get_json()
    assert all(q["wave"] == 5 for q in data)
    assert len(data) >= 1


def test_check_correct_answer(client):
    # Wave 1, question 0: CloudFront + S3 (ans=1)
    resp = client.get("/api/quiz/check/0/1")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["correct"] is True
    assert data["reward"] > 0
    assert "explanation" in data
    assert "correct_answer" in data


def test_check_wrong_answer(client):
    resp = client.get("/api/quiz/check/0/0")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["correct"] is False
    assert data["reward"] == 0


def test_check_answer_out_of_range(client):
    resp = client.get("/api/quiz/check/9999/0")
    assert resp.status_code == 404


def test_all_answer_indices_valid(client):
    """Answer index must be within opts range (0-3)."""
    from game_data import quiz_questions
    for i, q in enumerate(quiz_questions.QUIZ):
        assert 0 <= q["ans"] <= 3, \
            f"Question {i} (wave {q['wave']}) has invalid answer index {q['ans']}"


# ── Achievements ─────────────────────────────────────────────────────────────

def test_get_achievements(client):
    resp = client.get("/api/achievements")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    assert len(data) == 16


def test_achievement_schema(client):
    resp = client.get("/api/achievements")
    achievements = resp.get_json()
    for ach in achievements:
        assert "id" in ach
        assert "icon" in ach
        assert "name" in ach
        assert "desc" in ach


def test_achievement_ids_unique(client):
    resp = client.get("/api/achievements")
    achievements = resp.get_json()
    ids = [a["id"] for a in achievements]
    assert len(ids) == len(set(ids)), "Duplicate achievement IDs found"


# ── Game Config ───────────────────────────────────────────────────────────────

def test_get_game_config(client):
    resp = client.get("/api/game-config")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "services" in data
    assert "categories" in data
    assert "waves" in data
    assert "achievements" in data
    assert "traffic_types" in data
    assert "difficulties" in data
    assert "exam_data" in data


def test_game_config_difficulties(client):
    resp = client.get("/api/game-config")
    data = resp.get_json()
    difficulties = data["difficulties"]
    assert set(difficulties.keys()) == {"easy", "normal", "hard", "expert"}
    for diff_name, diff in difficulties.items():
        assert "budget" in diff, f"Difficulty '{diff_name}' missing budget"
        assert diff["budget"] > 0


def test_exam_data_covers_all_services(client):
    svc_resp = client.get("/api/services")
    config_resp = client.get("/api/game-config")
    service_ids = {s["id"] for s in svc_resp.get_json()}
    exam_ids = set(config_resp.get_json()["exam_data"].keys())
    missing = service_ids - exam_ids
    assert not missing, f"Services missing exam data: {missing}"
