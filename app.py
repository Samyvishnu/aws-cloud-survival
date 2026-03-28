"""
AWS Cloud Survival - Flask Application
A browser-based AWS architecture game for learning SAA-C03, SAP-C02, and SCS-C02 exam concepts.
"""

from flask import Flask, render_template, jsonify, send_from_directory
from pathlib import Path
import json
import os

from game_data import services, waves, quiz_questions, achievements, categories

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-in-production")


@app.route("/")
def index():
    """Serve the main game page."""
    return render_template("index.html")


# ── API routes ──────────────────────────────────────────────────────────────

@app.route("/api/services")
def get_services():
    """Return all AWS service definitions."""
    return jsonify(services.SDEFS)


@app.route("/api/services/<service_id>")
def get_service(service_id: str):
    """Return a single service definition by ID."""
    svc = next((s for s in services.SDEFS if s["id"] == service_id), None)
    if not svc:
        return jsonify({"error": f"Service '{service_id}' not found"}), 404
    return jsonify(svc)


@app.route("/api/categories")
def get_categories():
    """Return service categories."""
    return jsonify(categories.CATEGORIES)


@app.route("/api/waves")
def get_waves():
    """Return all wave definitions."""
    return jsonify(waves.WAVES)


@app.route("/api/waves/<int:wave_number>")
def get_wave(wave_number: int):
    """Return a specific wave by number."""
    wave = next((w for w in waves.WAVES if w["n"] == wave_number), None)
    if not wave:
        return jsonify({"error": f"Wave {wave_number} not found"}), 404
    return jsonify(wave)


@app.route("/api/quiz")
def get_quiz_questions():
    """Return all quiz questions (without answers exposed)."""
    safe_questions = []
    for q in quiz_questions.QUIZ:
        safe_questions.append({
            "wave": q["wave"],
            "reward": q["reward"],
            "exam": q["exam"],
            "q": q["q"],
            "opts": q["opts"],
            # answer and explanation served separately after attempt
        })
    return jsonify(safe_questions)


@app.route("/api/quiz/wave/<int:wave_number>")
def get_quiz_for_wave(wave_number: int):
    """Return quiz questions for a specific wave (without answers)."""
    questions = [
        {
            "idx": i,
            "wave": q["wave"],
            "reward": q["reward"],
            "exam": q["exam"],
            "q": q["q"],
            "opts": q["opts"],
        }
        for i, q in enumerate(quiz_questions.QUIZ)
        if q["wave"] == wave_number
    ]
    return jsonify(questions)


@app.route("/api/quiz/check/<int:question_idx>/<int:answer>")
def check_answer(question_idx: int, answer: int):
    """Check a quiz answer and return result with explanation."""
    if question_idx < 0 or question_idx >= len(quiz_questions.QUIZ):
        return jsonify({"error": "Question index out of range"}), 404
    q = quiz_questions.QUIZ[question_idx]
    correct = answer == q["ans"]
    return jsonify({
        "correct": correct,
        "correct_answer": q["ans"],
        "explanation": q["expl"],
        "reward": q["reward"] if correct else 0,
    })


@app.route("/api/achievements")
def get_achievements():
    """Return all achievement definitions."""
    return jsonify(achievements.ACHIEVEMENTS)


@app.route("/api/game-config")
def get_game_config():
    """Return combined game configuration for the frontend."""
    return jsonify({
        "services": services.SDEFS,
        "categories": categories.CATEGORIES,
        "waves": waves.WAVES,
        "achievements": achievements.ACHIEVEMENTS,
        "traffic_types": services.TRAFFIC_TYPES,
        "difficulties": services.DIFFICULTIES,
        "exam_data": services.SEXAM,
    })


# ── Static asset helpers ────────────────────────────────────────────────────

@app.route("/static/<path:filename>")
def static_files(filename: str):
    return send_from_directory("static", filename)


# ── Health check ────────────────────────────────────────────────────────────

@app.route("/health")
def health():
    return jsonify({"status": "ok", "version": "2.1"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
