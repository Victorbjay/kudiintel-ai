# Git Workflow

- **`main`**: Demo / release branch. Updated only via PR from `dev`.
- **`dev`**: Integration branch. All feature branches target `dev`.

## Branch Naming

Format: `<type>/<short-kebab-description>`
Allowed prefixes: `feature/`, `fix/`, `refactor/`, `chore/`, `docs/`, `test/`, `hotfix/` (from `main`).

## Commit Format

`<type>: <imperative summary <= 50 chars, no period>`

Types: `feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `perf`, `ci`.

## Before Opening a PR

1. `git fetch origin && git rebase origin/dev` (never `git merge dev`).
2. Run backend (`ruff check .`, `pytest`) and/or frontend (`pnpm lint`, `pnpm test`, `pnpm build`) checks.
3. Run `/data-exposure-check` and `/pre-pr`.
