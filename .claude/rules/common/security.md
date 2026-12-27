# Security & Privacy Rules

1. **Partner Data Isolation:**
   - Amo Group customer records must never be sent to external LLM APIs (`google-genai`, OpenAI, etc.).
   - Customer exclusion must use local fuzzy matching + local embeddings (`all-MiniLM-L6-v2`) or salted hashes.
2. **Secrets Management:**
   - Never hardcode API keys (`GEMINI_API_KEY`, `GOOGLE_PLACES_API_KEY`, `JWT_SECRET`, `DATABASE_URL`).
   - `.env` is gitignored; only `.env.example` with placeholder values may be committed.
3. **Ethical Scraping:**
   - Respect `robots.txt`, platform Terms of Service, and polite rate limits. Cache incremental crawls.
4. **Auth & API:**
   - Hash passwords with `bcrypt`, sign JWTs with strong secrets, validate all request/response payloads with Pydantic.
