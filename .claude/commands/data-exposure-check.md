# Data Exposure Check

Inspect `git diff origin/dev...HEAD` for:

- **CRITICAL:** Hardcoded API keys, JWT secrets, database passwords, or real Amo Group customer lists.
- **HIGH:** Any code path that sends internal customer records to Gemini or an external API.
- **MEDIUM:** Missing Pydantic validation, unauthenticated admin endpoints, or raw SQL string interpolation.

Block the PR if any CRITICAL or HIGH finding is present.
