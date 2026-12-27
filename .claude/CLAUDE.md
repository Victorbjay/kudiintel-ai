# CLAUDE.md — KudiIntel AgriLead

Single source of truth for AI assistants and developers working in `Victorbjay/kudiintel-ai`.

---

## Session Start

1. Check `git branch --show-current`. If on `main` or `dev`, warn immediately and switch to a feature branch from `dev`.
2. Check `docs/BRIEF_AND_MILESTONES.md` for current milestone priorities.

---

## Project Stack

- **Backend (`apps/api`):** Python 3.12, FastAPI, SQLAlchemy, PostgreSQL 16 + `pgvector`, `rapidfuzz`, `sentence-transformers` (`all-MiniLM-L6-v2`), `google-genai`, `pytest`, `ruff`.
- **Frontend (`apps/web`):** Next.js (App Router), TypeScript, React, Tailwind CSS, `pnpm`.
- **License:** Apache 2.0.

---

## Non-Negotiable Rules

1. **Git Flow:** Never commit directly to `main` or `dev`. Branch from `dev` using `feature/`, `fix/`, `refactor/`, `chore/`, `docs/`, `test/`.
2. **Privacy Boundary:** Amo Group's existing customer lists, pricing, and sales strategies are **strictly internal**.
   - Customer deduplication runs **locally** (`rapidfuzz` + local `all-MiniLM-L6-v2` embeddings).
   - Never pass proprietary customer records to Gemini or any external API.
   - Never commit real partner data, `.env` files, or API keys. Use synthetic fixtures in `apps/api/tests/fixtures/`.
3. **Source Grounding:** Every AI-extracted prospect attribute and lead score must reference a public source URL and confidence tier.
4. **No AI Slop:** Keep code minimal, typed, tested, and free of placeholder fluff. See `.claude/skills/no-ai-slop/SKILL.md`.

---

## Verification Commands

```bash
# Backend
cd apps/api && ruff check . && pytest

# Frontend
cd apps/web && pnpm lint && pnpm test && pnpm build
```
