"""
Data integrity tests — validate game_data modules without running the server.
These catch broken references, typos, and balance issues at import time.
"""

import pytest
from game_data import services, waves, quiz_questions, achievements, categories


# ── Categories ───────────────────────────────────────────────────────────────

def test_categories_not_empty():
    assert len(categories.CATEGORIES) > 0


def test_category_ids_unique():
    ids = [c["id"] for c in categories.CATEGORIES]
    assert len(ids) == len(set(ids))


# ── Services ─────────────────────────────────────────────────────────────────

VALID_CATS = {c["id"] for c in categories.CATEGORIES}
VALID_TRAFFIC = set(services.TRAFFIC_TYPES["types"])


def test_sdefs_not_empty():
    assert len(services.SDEFS) >= 26


def test_service_ids_unique():
    ids = [s["id"] for s in services.SDEFS]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize("svc", services.SDEFS, ids=[s["id"] for s in services.SDEFS])
def test_service_required_fields(svc):
    required = {"id", "cat", "name", "icon", "cost", "upkeep", "color",
                "cap", "proc_ms", "handles", "upgradeable", "desc"}
    missing = required - set(svc.keys())
    assert not missing, f"Service '{svc['id']}' missing fields: {missing}"


@pytest.mark.parametrize("svc", services.SDEFS, ids=[s["id"] for s in services.SDEFS])
def test_service_category_valid(svc):
    assert svc["cat"] in VALID_CATS, \
        f"Service '{svc['id']}' has unknown category '{svc['cat']}'"


@pytest.mark.parametrize("svc", services.SDEFS, ids=[s["id"] for s in services.SDEFS])
def test_service_handles_valid(svc):
    for t in svc["handles"]:
        assert t in VALID_TRAFFIC, \
            f"Service '{svc['id']}' handles unknown traffic type '{t}'"


@pytest.mark.parametrize("svc", services.SDEFS, ids=[s["id"] for s in services.SDEFS])
def test_service_positive_values(svc):
    assert svc["cost"] > 0
    assert svc["upkeep"] >= 0
    assert svc["cap"] > 0
    assert svc["proc_ms"] > 0


def test_sexam_covers_all_services():
    service_ids = {s["id"] for s in services.SDEFS}
    exam_ids = set(services.SEXAM.keys())
    missing = service_ids - exam_ids
    assert not missing, f"Services without exam data: {missing}"


@pytest.mark.parametrize("svc_id,exam", services.SEXAM.items())
def test_sexam_required_fields(svc_id, exam):
    required = {"monthly", "when_to_use", "anti_pattern", "cost_note"}
    missing = required - set(exam.keys())
    assert not missing, f"SEXAM['{svc_id}'] missing fields: {missing}"


def test_tips_not_empty():
    assert len(services.TIPS) > 0
    for tip in services.TIPS:
        assert isinstance(tip, str)
        assert len(tip) > 5


def test_difficulties_defined():
    assert set(services.DIFFICULTIES.keys()) == {"easy", "normal", "hard", "expert"}


@pytest.mark.parametrize("diff_id,diff", services.DIFFICULTIES.items())
def test_difficulty_fields(diff_id, diff):
    required = {"label", "budget", "rep_loss", "income_mult", "wave_dur"}
    missing = required - set(diff.keys())
    assert not missing, f"Difficulty '{diff_id}' missing fields: {missing}"
    assert diff["budget"] > 0
    assert diff["rep_loss"] > 0
    assert diff["income_mult"] > 0
    assert diff["wave_dur"] > 0


# ── Waves ─────────────────────────────────────────────────────────────────────

def test_waves_count():
    assert len(waves.WAVES) == 16


def test_waves_numbered_sequentially():
    for i, wave in enumerate(waves.WAVES):
        assert wave["n"] == i + 1


def test_waves_rps_non_decreasing():
    for i in range(1, len(waves.WAVES)):
        assert waves.WAVES[i]["rps"] >= waves.WAVES[i - 1]["rps"], \
            f"Wave {waves.WAVES[i]['n']} RPS < Wave {waves.WAVES[i-1]['n']} RPS"


@pytest.mark.parametrize("wave", waves.WAVES, ids=[f"wave_{w['n']}" for w in waves.WAVES])
def test_wave_mix_sums_to_100(wave):
    total = sum(wave["mix"].values())
    assert total == 100, f"Wave {wave['n']} mix sums to {total}, not 100"


@pytest.mark.parametrize("wave", waves.WAVES, ids=[f"wave_{w['n']}" for w in waves.WAVES])
def test_wave_mix_traffic_types_valid(wave):
    for t in wave["mix"].keys():
        assert t in VALID_TRAFFIC, \
            f"Wave {wave['n']} uses unknown traffic type '{t}'"


@pytest.mark.parametrize("wave", waves.WAVES, ids=[f"wave_{w['n']}" for w in waves.WAVES])
def test_wave_has_desc(wave):
    assert wave["desc"] and len(wave["desc"]) > 5


# ── Achievements ──────────────────────────────────────────────────────────────

def test_achievements_count():
    assert len(achievements.ACHIEVEMENTS) == 16


def test_achievement_ids_unique():
    ids = [a["id"] for a in achievements.ACHIEVEMENTS]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize("ach", achievements.ACHIEVEMENTS,
                          ids=[a["id"] for a in achievements.ACHIEVEMENTS])
def test_achievement_fields(ach):
    required = {"id", "icon", "name", "desc"}
    missing = required - set(ach.keys())
    assert not missing, f"Achievement '{ach['id']}' missing fields: {missing}"


# ── Quiz Questions ────────────────────────────────────────────────────────────

VALID_EXAMS = {"SAA", "SAP", "SCS"}
WAVE_NUMBERS = {w["n"] for w in waves.WAVES}


def test_quiz_not_empty():
    assert len(quiz_questions.QUIZ) >= 40


@pytest.mark.parametrize("idx,q", enumerate(quiz_questions.QUIZ),
                          ids=[f"q{i}_wave{q['wave']}" for i, q in enumerate(quiz_questions.QUIZ)])
def test_quiz_required_fields(idx, q):
    required = {"wave", "reward", "exam", "q", "opts", "ans", "expl"}
    missing = required - set(q.keys())
    assert not missing, f"Question {idx} missing fields: {missing}"


@pytest.mark.parametrize("idx,q", enumerate(quiz_questions.QUIZ),
                          ids=[f"q{i}_wave{q['wave']}" for i, q in enumerate(quiz_questions.QUIZ)])
def test_quiz_answer_in_range(idx, q):
    assert 0 <= q["ans"] <= 3, \
        f"Question {idx} (wave {q['wave']}) answer index {q['ans']} out of range 0-3"


@pytest.mark.parametrize("idx,q", enumerate(quiz_questions.QUIZ),
                          ids=[f"q{i}_wave{q['wave']}" for i, q in enumerate(quiz_questions.QUIZ)])
def test_quiz_four_options(idx, q):
    assert len(q["opts"]) == 4, \
        f"Question {idx} has {len(q['opts'])} options, expected 4"


@pytest.mark.parametrize("idx,q", enumerate(quiz_questions.QUIZ),
                          ids=[f"q{i}_wave{q['wave']}" for i, q in enumerate(quiz_questions.QUIZ)])
def test_quiz_exam_type_valid(idx, q):
    assert q["exam"] in VALID_EXAMS, \
        f"Question {idx} has unknown exam type '{q['exam']}'"


@pytest.mark.parametrize("idx,q", enumerate(quiz_questions.QUIZ),
                          ids=[f"q{i}_wave{q['wave']}" for i, q in enumerate(quiz_questions.QUIZ)])
def test_quiz_wave_valid(idx, q):
    assert q["wave"] in WAVE_NUMBERS, \
        f"Question {idx} references unknown wave {q['wave']}"


@pytest.mark.parametrize("idx,q", enumerate(quiz_questions.QUIZ),
                          ids=[f"q{i}_wave{q['wave']}" for i, q in enumerate(quiz_questions.QUIZ)])
def test_quiz_reward_positive(idx, q):
    assert q["reward"] > 0, f"Question {idx} has non-positive reward"


@pytest.mark.parametrize("idx,q", enumerate(quiz_questions.QUIZ),
                          ids=[f"q{i}_wave{q['wave']}" for i, q in enumerate(quiz_questions.QUIZ)])
def test_quiz_explanation_not_empty(idx, q):
    assert q["expl"] and len(q["expl"]) > 10, \
        f"Question {idx} has empty explanation"


def test_all_waves_have_quiz_questions():
    """Every wave should have at least one quiz question."""
    wave_nums_with_questions = {q["wave"] for q in quiz_questions.QUIZ}
    for wave in waves.WAVES:
        assert wave["n"] in wave_nums_with_questions, \
            f"Wave {wave['n']} has no quiz questions"


def test_quiz_covers_all_exam_types():
    """The quiz pool should include all three exam types."""
    exams_covered = {q["exam"] for q in quiz_questions.QUIZ}
    assert exams_covered == VALID_EXAMS, \
        f"Missing exam types: {VALID_EXAMS - exams_covered}"


# ── Traffic Types ─────────────────────────────────────────────────────────────

def test_traffic_type_colors_defined():
    types = services.TRAFFIC_TYPES["types"]
    colors = services.TRAFFIC_TYPES["colors"]
    for t in types:
        assert t in colors, f"Traffic type '{t}' has no color"


def test_traffic_type_labels_defined():
    types = services.TRAFFIC_TYPES["types"]
    labels = services.TRAFFIC_TYPES["labels"]
    for t in types:
        assert t in labels, f"Traffic type '{t}' has no label"


def test_traffic_type_income_defined():
    types = services.TRAFFIC_TYPES["types"]
    income = services.TRAFFIC_TYPES["income"]
    for t in types:
        assert t in income, f"Traffic type '{t}' has no income value"
        assert income[t] >= 0, f"Traffic type '{t}' has negative income"


def test_traffic_type_rep_loss_defined():
    types = services.TRAFFIC_TYPES["types"]
    rep_loss = services.TRAFFIC_TYPES["rep_loss"]
    for t in types:
        assert t in rep_loss, f"Traffic type '{t}' has no rep_loss value"
        assert rep_loss[t] > 0, f"Traffic type '{t}' has non-positive rep_loss"
