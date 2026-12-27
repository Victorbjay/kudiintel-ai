# Python & FastAPI Standards

- Target Python 3.12+ with full type annotations (`from __future__ import annotations` where helpful).
- Use Pydantic v2 schemas for all API inputs/outputs and structured Gemini JSON outputs.
- Keep route handlers thin; put business logic in `app/services/`, `app/ingestion/`, `app/dedup/`, and `app/ai/`.
- Format and lint with `ruff`; test with `pytest` using synthetic fixtures.
