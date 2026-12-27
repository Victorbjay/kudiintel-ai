# KudiIntel AgriLead

**AI-Powered B2B Prospecting, Privacy-Preserving Deduplication & Lead Scoring Engine for Agricultural Sales**

Built by **Team KudiIntel AI** for the **ATF AI Challenge** — *Lead Generation & Scoring for Agricultural B2B Sales* (Partner Brief: **Amo Group**).

---

## What It Solves

Agricultural sales teams spend hours manually searching fragmented state registries, cooperative lists, and business directories to find commercial poultry/livestock farms, feed mills, and agro-dealers—often missing high-value accounts or contacting existing clients by mistake.

**KudiIntel AgriLead** automates this workflow in three stages:

1. **Compliant Multi-Source Discovery** — Aggregates public agricultural registries, business directories, and official APIs (e.g., Google Places API) while respecting `robots.txt` and rate limits.
2. **Enrichment & Local Privacy-Preserving Deduplication** — Uses Gemini Flash for structured entity extraction and **local** fuzzy + vector matching (`Jaro-Winkler` + `all-MiniLM-L6-v2`) to exclude Amo Group's existing customers without ever sending proprietary customer records to external APIs.
3. **Scored Weekly Delivery** — Uses Gemini Pro and hybrid ranking to assign a 0–100 purchase-readiness score with source-grounded rationales, delivering 100+ ranked, exportable leads per region every week.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| **Backend API & Pipeline** | Python 3.12, FastAPI, SQLAlchemy, Pydantic, APScheduler/Celery |
| **Database & Vectors** | PostgreSQL 16 + `pgvector` |
| **AI / LLM (Public Data)** | Google Gemini API (Gemini Flash, Gemini Pro, Gemini Embeddings) |
| **Local Deduplication** | `all-MiniLM-L6-v2` + Jaro-Winkler / RapidFuzz (on-prem / local only) |
| **Discovery / Ingestion** | Official APIs (Google Places) + `robots.txt`-compliant Playwright / BeautifulSoup |
| **Frontend Dashboard** | Next.js (TypeScript), React, Tailwind CSS |
| **Infrastructure** | Docker Compose, GitHub Actions, Vercel (FE) |

---

## Team KudiIntel AI

| Member | GitHub | Role & Primary Ownership | Location |
| --- | --- | --- | --- |
| **Victor Okpe** | [@Victorbjay](https://github.com/Victorbjay) | Team Lead, System Architecture, AI & Full-Stack | Nigeria |
| **Elvis Marube** | [@marube2005](https://github.com/marube2005) | Builder — Backend API, FastAPI, PostgreSQL/pgvector, Auth | Kenya |
| **Jezreal Momoh** | [@jezreal-dev](https://github.com/jezreal-dev) | Builder — Data Ingestion, ML/Scoring Pipeline & Benchmarks | Nigeria |
| **Fatima Hussaini** | — | Users, Business & Impact Lead — Pilot Testing, B2B Criteria & Pitch | Nigeria |
| **Umar Muneer** | [@MGUmar](https://github.com/MGUmar) | Sector Specialist & Builder — Agribusiness Registries & Domain QA | Nigeria |

---

## Repository Layout

```text
kudiintel-ai/
├── apps/
│   ├── api/                 # FastAPI backend, ingestion, deduplication & scoring
│   └── web/                 # Next.js sales intelligence dashboard
├── docs/                    # Architecture, onboarding, brief & milestone specs
├── .claude/                 # Team AI coding rules, agents, skills & commands
├── .github/                 # PR/Issue templates, CODEOWNERS & CI workflows
├── CLAUDE.md                # Pointer to .claude/CLAUDE.md
├── AGENTS.md                # Cross-tool agent instructions (Claude, Codex, Antigravity)
├── CONTRIBUTING.md          # Git Flow, branching, commit & PR rules
├── docker-compose.yml       # Local PostgreSQL + pgvector (+ API/Web)
└── LICENSE                  # Apache 2.0
```

---

## Quick Start

### 1. Prerequisites

- **Python 3.12+** (with `uv` or `venv`)
- **Node.js 22+** and **pnpm 9+**
- **Docker** (for PostgreSQL + `pgvector`)

### 2. Clone & Configure Environment

```bash
git clone https://github.com/Victorbjay/kudiintel-ai.git
cd kudiintel-ai
cp .env.example .env
```

### 3. Start Database (`PostgreSQL + pgvector`)

```bash
docker compose up -d db
```

### 4. Run Backend (`apps/api`)

```bash
cd apps/api
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 5. Run Frontend (`apps/web`)

```bash
cd apps/web
pnpm install
pnpm dev
```

---

## Documentation

- [Team Onboarding Guide](docs/TEAM_ONBOARDING.md) — Role-by-role setup for all 5 teammates
- [Contributing Guide](CONTRIBUTING.md) — Branching, commits, PR gates, and non-code contributions
- [System Architecture](docs/ARCHITECTURE.md) — Pipeline stages, privacy boundaries, and data model
- [Brief & Milestones](docs/BRIEF_AND_MILESTONES.md) — Amo Group brief, 4 milestones, and Demo Day scope

---

## License

Licensed under the [Apache License 2.0](LICENSE).
