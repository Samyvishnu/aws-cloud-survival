# Changelog

All notable changes to **AWS Cloud Survival** are documented here.

This project follows [Semantic Versioning](https://semver.org/) and the format
is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [Unreleased]

### Planned
- Leaderboard / high-score persistence via a lightweight backend store
- Mobile-friendly touch controls
- Dark / light theme toggle
- Additional AWS services: Transit Gateway, App Mesh, Step Functions, Bedrock
- Exam mode: quiz-only drill without the survival game
- Export architecture diagram as PNG

---

## [2.1.0] — 2025-03-01

### Added
- **Security Specialty (SCS-C02)** exam track — 16 new questions covering IAM, KMS,
  GuardDuty, CloudTrail, Security Hub, and compliance frameworks (HIPAA, PCI-DSS, SOC2)
- **Security scoring panel** — real-time compliance checks for HIPAA, PCI-DSS, SOC2,
  and CIS benchmarks; score displayed in the right panel
- **4 new AWS services**: AWS Global Accelerator, Amazon DocumentDB, VPC NAT Gateway,
  DynamoDB DAX
- **Sandbox mode** — unlimited budget, adjustable RPS slider, traffic-mix presets
  (Normal / DDoS Heavy / Read Heavy / Upload Heavy / Streaming), upkeep toggle
- **Save / Load** — game state persisted to `localStorage` with full restore including
  node positions, tier levels, links, and score
- **Region badge strip** — decorative multi-region selector in the left panel
- Wave 13–16: Zero Trust, Compliance Audit, Data Breach Alert, Perfect Storm
- 19 additional quiz questions (waves 9–16), bringing the total to 48
- `GET /api/game-config` endpoint — single-call full config dump for the frontend
- `GET /api/quiz/check/<idx>/<answer>` endpoint — server-side answer verification
  with explanation and reward
- GitHub Actions CI workflow: lint (ruff) → format check (black) → pytest → Docker build
- Docker support: `Dockerfile` + `docker-compose.yml`
- `pyproject.toml` with ruff + black configuration
- `CONTRIBUTING.md` guide

### Changed
- Canvas engine rewritten to support **node tiers** (Tier 1 / 2 / 3) with upgrade UI
- Traffic packets now animated with per-type colours and flow-pulse on connection edges
- Right panel redesigned: tabbed Inspector / Exam / Achievements / Security views
- Wave announcer modal replaces inline banner
- Quiz modal now shows exam badge (SAA / SAP / SCS) and reward value
- All game data extracted into `game_data/` Python modules (single source of truth
  shared by Flask API and frontend via `/api/game-config`)

### Fixed
- Wave traffic-mix percentages now always sum to 100 (enforced by test suite)
- Node health drain was not being reset on wave transition
- DDoS packets could occasionally bypass WAF when no connection existed

---

## [2.0.0] — 2024-11-15

### Added
- **SAP-C02** (Solutions Architect Professional) exam track
- 6 advanced waves: Global Scale, Apocalypse (waves 11–12)
- 9 traffic types: Static, Read, Write, Upload, Search, Stream, DDoS, Auth, ML Infer
- EKS, ECS/Fargate, Aurora, OpenSearch, SageMaker, Kinesis services
- Difficulty modes: Cloud Architect / Solutions Engineer / Site Reliability / Black Friday
- Achievement system (16 achievements)
- Zoom + pan canvas controls (`+` / `-` / `R` to reset)
- Keyboard shortcuts (S / C / U / D / Space / Esc)
- Architecture tips rotation in left panel
- REST API (`/api/services`, `/api/waves`, `/api/quiz`, `/api/achievements`,
  `/api/categories`)
- Full pytest test suite with schema + data integrity + API endpoint tests

### Changed
- Project restructured from single HTML file to Flask application with
  `game_data/` module package
- Service palette now grouped into 10 categories with tab navigation
- Left panel redesigned with traffic flow breakdown, finance tracker, wave progress,
  and achievement list

### Removed
- Deprecated `game.js` standalone script (replaced by inline Canvas engine)

---

## [1.0.0] — 2024-07-04

### Added
- Initial release: browser-based AWS architecture survival game
- 20 AWS services covering SAA-C03 core topics
- 10 waves of escalating traffic (Cold Start → Black Friday)
- 5 traffic types: Static, Read, Write, Upload, DDoS
- 24 SAA-C03 exam questions (3 per wave)
- Node placement, connection drawing, and delete tools
- Budget and reputation management
- Single-file HTML + Canvas game engine

---

[Unreleased]: https://github.com/YOUR_USERNAME/aws-cloud-survival/compare/v2.1.0...HEAD
[2.1.0]: https://github.com/YOUR_USERNAME/aws-cloud-survival/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/YOUR_USERNAME/aws-cloud-survival/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/YOUR_USERNAME/aws-cloud-survival/releases/tag/v1.0.0
