# Team Onboarding Guide — KudiIntel AI

Welcome to **KudiIntel AgriLead**! This guide gets all 5 teammates set up quickly and clearly defines how we collaborate from **Milestone 1** through **Demo Day (2027-03-23)**.

---

## 1. Team Roles & Ownership

| Member | GitHub | Track | Primary Responsibilities |
| --- | --- | --- | --- |
| **Victor Okpe** | `@Victorbjay` | Team Lead / Full-Stack & AI | Architecture, repo governance, Next.js dashboard, Gemini scoring prompts, Demo Day integration |
| **Elvis Marube** | `@marube2005` | Backend & Deduplication | FastAPI core, PostgreSQL + `pgvector` schema, Auth (JWT/bcrypt), local fuzzy + embedding deduplication |
| **Jezreal Momoh** | `@jezreal-dev` | Ingestion & ML Scoring | Public registry/API ingestion pipelines, entity resolution, multi-factor B2B scoring & precision benchmarks |
| **Fatima Hussaini** | *(Collaborator / Docs)* | Users, Business & Impact | Buyer qualification criteria, 12–15 user pilot testing, timed prospecting trials, impact metrics & Demo Day pitch |
| **Umar Muneer** | `@MGUmar` | Sector Specialist & QA | Nigerian agribusiness registry mapping (poultry, feed mills, agro-dealers), data quality audits, domain QA |

---

## 2. First-Time Setup (10 Minutes)

1. **Accept the GitHub Collaborator Invite** for `Victorbjay/kudiintel-ai`.
2. **Clone & Switch to `dev`:**
   ```bash
   git clone https://github.com/Victorbjay/kudiintel-ai.git
   cd kudiintel-ai
   git checkout dev
   git config core.hooksPath .githooks
   ```
3. **Create `.env` from `.env.example`:**
   ```bash
   cp .env.example .env
   ```
   *(Ask Victor for shared dev Gemini API key if needed—never commit `.env`.)*
4. **Start PostgreSQL (`pgvector`):**
   ```bash
   docker compose up -d db
   ```
5. **Install & Run Backend (`apps/api`):**
   ```bash
   cd apps/api
   python -m venv .venv
   # Windows: .venv\Scripts\activate | Mac/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   # Deduplication work also needs: pip install -r requirements-ml.txt
   uvicorn app.main:app --reload --port 8000
   ```
6. **Install & Run Frontend (`apps/web`):**
   ```bash
   cd apps/web
   pnpm install
   pnpm dev
   ```

---

## 3. Daily Collaboration Rules

- **Never push directly to `main` or `dev`.** Always branch from `dev`:
  ```bash
  git fetch origin
  git checkout -b feature/your-task origin/dev
  ```
- **One issue = one branch = one PR.** Link your PR to a GitHub Issue (`Closes #12`).
- **Keep proprietary data out of Git.** Use synthetic datasets in `apps/api/tests/fixtures/`.
- **Weekly Syncs & ATF Journals:** Log weekly progress in ATF Portal Journals and attend mentor calls (first mentor call with **Ahlin Gilles Gbadago** must be booked before **Jan 3, 2027**).
