## Linked Issue

Closes #<!-- issue number --> <!-- or: Relates to # -->

---

## What does this PR do?

<!-- 2-3 sentences explaining what changed and why. -->

## Type of change

- [ ] Feature
- [ ] Bug fix
- [ ] Refactor
- [ ] Chore (deps, config, tooling)
- [ ] Docs / Research / Pilot Testing

## Domain

- [ ] Backend (`apps/api` — FastAPI, ingestion, dedup, scoring)
- [ ] Frontend (`apps/web` — Next.js dashboard)
- [ ] Infra / CI / Docker
- [ ] Docs / Sector Research

---

## Pre-PR Gate

- [ ] Branch created from `dev` and rebased on `origin/dev`
- [ ] Privacy check: Amo Group customer lists are processed **locally only** (never sent to external LLM APIs or committed to Git)
- [ ] Backend checks pass (`ruff check .` and `pytest`) if `apps/api` changed
- [ ] Frontend checks pass (`pnpm lint`, `pnpm test`, `pnpm build`) if `apps/web` changed
- [ ] No secrets or `.env` files included in diff

## How to test

1.
2.
