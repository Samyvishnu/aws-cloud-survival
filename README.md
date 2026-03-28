# ☁ AWS Cloud Survival

> Build AWS infrastructure, survive traffic waves, and ace your AWS certification exams — all in your browser.

[![CI](https://github.com/YOUR_USERNAME/aws-cloud-survival/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_USERNAME/aws-cloud-survival/actions)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/flask-3.x-lightgrey.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## What is this?

**AWS Cloud Survival** is a browser-based strategy game where you design and operate AWS architectures under load. Place services, route traffic, survive escalating waves, and answer real exam questions each round.

It covers concepts from three AWS certifications:

| Exam | Code | Focus |
|---|---|---|
| Solutions Architect Associate | SAA-C03 | Core services, HA, scaling, storage |
| Solutions Architect Professional | SAP-C02 | Advanced architecture, cost, migrations |
| Security Specialty | SCS-C02 | IAM, KMS, GuardDuty, CloudTrail, compliance |

---

## Features

- **30 AWS services** — WAF, Shield, Cognito, CloudFront, ALB, NLB, ECS, EKS, Aurora, DynamoDB, Kinesis, SageMaker, OpenSearch, and more
- **16 survival waves** — escalating RPS and traffic type mixes from Cold Start to Perfect Storm
- **48+ exam questions** — drawn randomly each wave, tagged SAA/SAP/SCS with full explanations
- **9 traffic types** — Static, Read, Write, Upload, Search, Stream, DDoS, Auth, ML
- **4 difficulty modes** — Cloud Architect → Solutions Engineer → Site Reliability → Black Friday
- **Sandbox mode** — unlimited budget, adjustable traffic, experiment freely
- **Security scoring** — real-time compliance checks (HIPAA, PCI-DSS, SOC2, CIS)
- **Save/Load** — persist your game to localStorage
- **REST API** — all game data exposed via clean JSON endpoints

---

## Quick Start

### Option 1: Python (recommended for development)

```bash
# Clone
git clone https://github.com/YOUR_USERNAME/aws-cloud-survival.git
cd aws-cloud-survival

# Create virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run
flask run
```

Open http://localhost:5000 in your browser.

### Option 2: Docker

```bash
docker compose up
```

Open http://localhost:8000.

### Option 3: Docker (single command, no compose)

```bash
docker build -t aws-cloud-survival .
docker run -p 8000:8000 aws-cloud-survival
```

---

## Project Structure

```
aws-cloud-survival/
│
├── app.py                      # Flask application & REST API routes
├── requirements.txt            # Production dependencies (Flask, Gunicorn)
├── requirements-dev.txt        # Dev dependencies (pytest, black, ruff)
│
├── game_data/                  # Pure Python game data modules
│   ├── __init__.py
│   ├── categories.py           # 10 AWS service categories
│   ├── services.py             # 30 service defs, traffic types, difficulties, exam data
│   ├── waves.py                # 16 wave configurations
│   ├── achievements.py         # 16 achievement definitions
│   └── quiz_questions.py       # 48 exam questions with answers & explanations
│
├── templates/
│   └── index.html              # Full game (HTML + CSS + Canvas JS engine)
│
├── tests/
│   ├── test_api.py             # Flask test client — API endpoint tests
│   └── test_game_data.py       # Data integrity tests (parametrized per service/wave/question)
│
├── .github/
│   └── workflows/ci.yml        # GitHub Actions: lint → test → Docker build
│
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml              # ruff config
├── pytest.ini
├── LICENSE
├── CONTRIBUTING.md
└── README.md
```

---

## REST API

All game data is available as JSON. Useful for building tools, bots, or alternative frontends.

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serve the game |
| `GET` | `/health` | Health check `{"status": "ok", "version": "2.1"}` |
| `GET` | `/api/game-config` | Full config dump (services, waves, quiz, achievements) |
| `GET` | `/api/services` | All 30 AWS service definitions |
| `GET` | `/api/services/<id>` | Single service (e.g. `/api/services/WAF`) |
| `GET` | `/api/categories` | Service palette categories |
| `GET` | `/api/waves` | All 16 wave definitions |
| `GET` | `/api/waves/<n>` | Single wave by number |
| `GET` | `/api/quiz` | All quiz questions (answers hidden) |
| `GET` | `/api/quiz/wave/<n>` | Questions for a specific wave |
| `GET` | `/api/quiz/check/<idx>/<answer>` | Check an answer, get explanation + reward |
| `GET` | `/api/achievements` | All 16 achievement definitions |

### Example

```bash
# Get all services in the security category
curl http://localhost:5000/api/services | python -m json.tool | grep -A2 '"cat": "security"'

# Check answer 2 for question index 0
curl http://localhost:5000/api/quiz/check/0/2
# → {"correct": false, "correct_answer": 1, "explanation": "...", "reward": 0}
```

---

## Running Tests

```bash
# All tests
pytest tests/ -v

# With coverage report
pytest tests/ -v --cov=. --cov-report=term-missing

# Data integrity only (no server needed)
pytest tests/test_game_data.py -v

# API tests only
pytest tests/test_api.py -v
```

The test suite includes:
- **Schema validation** — every service, wave, and question has required fields
- **Data integrity** — wave RPS ordering, traffic mix totals, answer index ranges
- **Cross-reference checks** — all service categories exist, all handles are valid traffic types
- **API endpoint tests** — status codes, response shapes, answer checking logic

---

## How to Play

### Objective
Keep your cloud infrastructure alive through 16 escalating traffic waves. Reputation hits 0% or budget drops below -$1000 = game over.

### Traffic Types
| Type | Color | Route to |
|---|---|---|
| Static | 🔵 Blue | CloudFront → S3 |
| Read | 🟢 Green | ElastiCache → RDS / DynamoDB |
| Write | 🟡 Yellow | SQS → RDS / DynamoDB |
| Upload | 🟣 Purple | S3 / EFS |
| Search | 🟠 Orange | OpenSearch / RDS |
| Stream | 🔴 Red | Kinesis → Lambda |
| DDoS | ❌ Bright Red | WAF → Shield |
| Auth | 🟠 Orange | Cognito / API Gateway |
| ML | 🔵 Cyan | SageMaker |

### Recommended Starter Architectures
- **SAA Basic:** WAF → API GW → ALB → EC2 → RDS + S3
- **Cached:** CloudFront → WAF → API GW → ALB → EC2 → ElastiCache → RDS
- **High Scale (SAP):** Shield → WAF → Route 53 → CloudFront → API GW → NLB → ECS → Aurora + DynamoDB + OpenSearch
- **Secure (SCS Wave 13+):** GuardDuty + KMS + CloudTrail + Cognito + WAF + Shield

### Keyboard Shortcuts
| Key | Action |
|---|---|
| `S` | Select tool |
| `C` | Connect tool |
| `U` | Unlink tool |
| `D` | Delete tool |
| `Space` | Pause/resume |
| `R` | Reset view |
| `+` / `-` | Zoom in/out |
| `Esc` | Cancel / close modals |

---

## Development

### Adding Exam Questions

Open `game_data/quiz_questions.py` and add a new entry to `QUIZ`:

```python
{
    "wave": 8,
    "reward": 75,
    "exam": "SAP",
    "q": "Your question text?",
    "opts": ["Option A", "Option B (correct)", "Option C", "Option D"],
    "ans": 1,
    "expl": "✅ Why B is correct. Why A/C/D are wrong. SAP-C02: relevant topic.",
},
```

Then run `pytest tests/test_game_data.py -v` to validate your question passes all integrity checks.

### Adding AWS Services

1. Add the service definition to `SDEFS` in `game_data/services.py`
2. Add pricing and exam data to `SEXAM`
3. The service automatically appears in the API — the game reads from `/api/game-config` on load

See [CONTRIBUTING.md](CONTRIBUTING.md) for full guidelines.

---

## Deployment

### Gunicorn (production)

```bash
gunicorn --bind 0.0.0.0:8000 --workers 4 app:app
```

### Environment Variables

| Variable | Default | Description |
|---|---|---|
| `SECRET_KEY` | `dev-secret-...` | Flask session secret — **change in production** |
| `PORT` | `5000` | Port to bind (used by `app.py` direct run) |
| `FLASK_DEBUG` | `false` | Enable debug mode |

---

## License

[MIT](LICENSE) — free to use, modify, and distribute.
