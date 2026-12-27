# Contributing to KudiIntel AgriLead

Work goes on a feature branch from `dev`, through a pull request into `dev`. Nobody commits to `dev` or `main` directly. Full git rules are in [`.claude/rules/common/git-workflow.md`](.claude/rules/common/git-workflow.md).

---

## Branches

- **`main`** — Demo / release branch. Always deployable. Updated only via PR from `dev`.
- **`dev`** — Integration branch. Every feature branch targets `dev`.

Branch names use a full-word type prefix:

| Prefix | Use for | Commit type |
| --- | --- | --- |
| `feature/` | New features | `feat` |
| `fix/` | Bug fixes | `fix` |
| `refactor/` | Restructuring with no behavior change | `refactor` |
| `chore/` | Dependencies, config, tooling | `chore` |
| `docs/` | Documentation, research, pilot reports | `docs` |
| `test/` | Test-only changes & evaluation benchmarks | `test` |
| `hotfix/` | Urgent release fixes (branch from `main`) | `fix` |

Use `feature/`, not `feat/`.

---

## Step-by-Step Workflow

1. **Branch from the latest `dev`**

   ```bash
   git fetch origin
   git checkout -b feature/my-change origin/dev
   ```

2. **Commit with a clear, imperative message**

   ```bash
   git commit -m "feat: add pgvector prospect table"
   ```

   - Subject in imperative mood, 50 characters or fewer, no trailing period.
   - Body (if needed) explains **why**, not just what.

3. **Rebase on `dev` before opening a PR**

   ```bash
   git fetch origin
   git rebase origin/dev
   ```

   Never `git merge dev` into your feature branch.

4. **Run local checks before pushing**

   - **Backend (`apps/api`):**
     ```bash
     ruff check .
     pytest
     ```
   - **Frontend (`apps/web`):**
     ```bash
     pnpm lint
     pnpm test
     pnpm build
     ```

5. **Run the security & privacy gate**

   Verify that **no secrets, API keys, or proprietary customer lists** are staged or referenced in code. See [`.claude/rules/common/security.md`](.claude/rules/common/security.md).

   Enable the pre-commit check once per clone. CI runs the same script:

   ```bash
   git config core.hooksPath .githooks
   ```

   It catches risky file types, known key formats, and Nigerian or Kenyan phone numbers. It cannot recognise a customer by name, so still review any data you add.

6. **Push and open a PR into `dev`**

   ```bash
   git push -u origin feature/my-change
   ```

   - Fill out the PR template completely.
   - Link the GitHub issue (`Closes #NNN` or `Relates to #NNN`).
   - Request at least one reviewer (`@Victorbjay`, `@marube2005`, `@jezreal-dev`, or `@MGUmar`).

7. **Merge after approval**, then delete the branch locally and on GitHub.

---

## Non-Code Contributions (Research, User Testing, Business)

You do not need to write application code to contribute via GitHub:

- **Issues:** Log agribusiness registry sources, buyer qualification criteria, or pilot user feedback using our Issue Templates.
- **Docs PRs:** Add research notes, evaluation rubrics, or pilot summaries under `docs/` on a `docs/<topic>` branch (or share them in team review for a builder to commit).

---

## Keeping Branches Healthy

- Keep branches small and focused (one feature or doc update per branch).
- Keep branches under 1 week old; rebase on `dev` every 2–3 days.
- Never commit `.env` files, real partner customer CSVs, or API keys. Use synthetic fixtures in `apps/api/tests/fixtures/`.
