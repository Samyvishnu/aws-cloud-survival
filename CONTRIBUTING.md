# Contributing to AWS Cloud Survival

Thanks for your interest in contributing! Whether you're fixing a bug, adding exam questions, or improving gameplay, this guide will get you set up quickly.

---

## Getting Started

### 1. Fork & clone

```bash
git clone https://github.com/YOUR_USERNAME/aws-cloud-survival.git
cd aws-cloud-survival
```

### 2. Set up the dev environment

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
```

### 3. Run the game locally

```bash
flask run --debug
# → http://localhost:5000
```

### 4. Run the test suite before any changes

```bash
pytest tests/ -v
```

All tests should pass on a clean checkout. If they don't, open an issue.

---

## What to Contribute

### 🎓 Exam Questions
The most impactful contribution. Add new SAA-C03, SAP-C02, or SCS-C02 questions to `game_data/quiz_questions.py`.

Each question follows this schema:

```python
{
    "wave": 5,           # which wave triggers this (1–16)
    "reward": 70,        # budget reward for correct answer ($50–$100)
    "exam": "SAP",       # "SAA", "SAP", or "SCS"
    "q": "Question text here?",
    "opts": [
        "Option A",
        "Option B",      # ← correct answer (ans=1, 0-indexed)
        "Option C",
        "Option D",
    ],
    "ans": 1,            # 0-indexed index of the correct option
    "expl": "✅ Explanation of why B is correct and why the others are wrong. Include the exam code: SAP-C02: ...",
},
```

**Guidelines for questions:**
- Each option must be a real AWS service or concept (no trick "obviously wrong" answers)
- Explanation must say WHY the correct answer is right AND why each distractor is wrong
- Tag the explanation with the relevant exam and topic (e.g., `SAP-C02: Transit Gateway vs VPC Peering`)
- Prefer questions that test distinctions actually seen on exams (service limits, pricing tier differences, layered security, etc.)

### ☁️ New AWS Services
Add a new service to `game_data/services.py` in `SDEFS`, add its pricing/exam data to `SEXAM`, then update `templates/index.html` to include it in the game.

### 🎮 Gameplay & Bug Fixes
The game engine lives entirely inside `<script>` tags in `templates/index.html`. Look for `// ─── SECTION NAME ───` comments to navigate the code.

### 🏗 Architecture
- `app.py` — Flask routes (thin, delegates to `game_data`)
- `game_data/` — pure Python data modules (no Flask imports)
- `tests/` — pytest tests; `test_api.py` uses the Flask test client, `test_game_data.py` imports modules directly

---

## Code Style

- **Python**: formatted with `black`, linted with `ruff`
- **JavaScript** (in `index.html`): follow the existing style — semicolons, `const`/`let`, arrow functions
- Run `black . && ruff check .` before committing

---

## Pull Request Process

1. Create a feature branch: `git checkout -b feat/your-feature`
2. Write tests for any new API routes or data
3. Ensure `pytest tests/ -v` passes with no failures
4. Ensure `black --check .` and `ruff check .` pass
5. Open a PR with a clear description of what changed and why

---

## Reporting Issues

Open a GitHub Issue with:
- What you expected to happen
- What actually happened  
- Steps to reproduce
- Browser/OS if it's a visual or game-engine bug
