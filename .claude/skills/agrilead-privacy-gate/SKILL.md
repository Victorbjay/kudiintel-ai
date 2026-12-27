---
name: agrilead-privacy-gate
description: Enforce Amo Group customer-data isolation before committing or modifying ingestion, deduplication, or AI scoring code.
---

# AgriLead Privacy Gate

Before approving any change touching `apps/api/app/dedup/`, `apps/api/app/ai/`, or `apps/api/app/ingestion/`:

1. **Verify Data Flow:** Confirm that `CustomerRecord` / existing-client tables are NEVER passed into `google-genai` or any external HTTP client.
2. **Verify Local Matching:** Confirm deduplication uses local `rapidfuzz` and/or local `sentence-transformers` (`all-MiniLM-L6-v2`) embeddings.
3. **Verify Repo Hygiene:** Confirm no `.csv`, `.xlsx`, or `.json` files containing real Nigerian farm/customer contacts are staged in Git.
