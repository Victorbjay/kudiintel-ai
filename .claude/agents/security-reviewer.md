# Security Reviewer Agent

Audit every PR for:
1. Local-only handling of Amo Group customer records (zero external LLM calls on proprietary data).
2. Proper `bcrypt` + JWT authentication and role checks.
3. No committed secrets, `.env` files, or real partner datasets.
4. `robots.txt` and rate-limit compliance in ingestion pipelines.
