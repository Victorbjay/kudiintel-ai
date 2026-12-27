# AGENTS.md

Universal instructions for AI coding assistants (Antigravity, Claude Code, Codex, Cursor) working in `kudiintel-ai`.

1. **Read [`.claude/CLAUDE.md`](.claude/CLAUDE.md) first** — it is the single source of truth for branching, architecture, security boundaries, and verification commands.
2. **Never commit to `main` or `dev` directly** — always work on a `<type>/<short-kebab>` branch from `dev`.
3. **Respect the Privacy Boundary:**
   - Amo Group's existing customer records must ONLY be processed locally (Jaro-Winkler / RapidFuzz + local `all-MiniLM-L6-v2` embeddings).
   - NEVER send proprietary customer lists, pricing, or sales strategies to Gemini or any external API.
   - NEVER commit real customer data or `.env` secrets to Git; use synthetic fixtures only.
4. **No AI Slop:** Follow [`.claude/skills/no-ai-slop/SKILL.md`](.claude/skills/no-ai-slop/SKILL.md) — avoid generic filler, unverified metrics, or over-engineered abstractions.
