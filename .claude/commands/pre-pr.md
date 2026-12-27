# Pre-PR Gate

Run through this checklist before opening a PR into `dev`:

1. Confirm branch is rebased on `origin/dev` (`git fetch origin && git rebase origin/dev`).
2. Confirm no secrets, `.env`, or real customer CSVs are in `git diff`.
3. Run backend checks (if `apps/api` changed): `ruff check .` and `pytest`.
4. Run frontend checks (if `apps/web` changed): `pnpm lint`, `pnpm test`, `pnpm build`.
5. Ensure PR description links the GitHub issue (`Closes #NNN`) and explains how to test.
