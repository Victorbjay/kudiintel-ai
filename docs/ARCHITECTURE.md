# System Architecture — KudiIntel AgriLead

## High-Level Pipeline

```text
[Public Sources & APIs]          [Private / Local Only]
  • State Ag Registries             • Amo Group Customer CSV
  • Cooperative Lists               • Internal Pricing / Strategy
  • Google Places API                         │
  • robots.txt-compliant web                  ▼
          │                        Local Fuzzy + Embedding Index
          ▼                        (Jaro-Winkler + all-MiniLM-L6-v2)
[Stage 1: Discovery & Ingestion]              │
          │                                   │
          ▼                                   ▼
[Stage 2: Gemini Flash Extraction] ──► [Local Customer Exclusion Gate]
          │                                   │ (Drops existing clients)
          ▼                                   ▼
[Stage 3: Gemini Pro Scoring & Hybrid Ranking]
          │
          ▼
[PostgreSQL + pgvector] ──► [FastAPI] ──► [Next.js Sales Dashboard & CSV Export]
```

---

## Privacy & Security Boundaries

1. **Zero External Exposure of Partner Customer Lists:**
   - Amo Group's existing customer database is ingested **only** into a local/private index.
   - Deduplication runs locally via normalized string similarity (`RapidFuzz` / Jaro-Winkler) and local open-weight embeddings (`all-MiniLM-L6-v2`).
   - Customer names, phone numbers, pricing, and sales records are **never** sent to Gemini or any external LLM API, and **never** committed to Git.
2. **Source-Grounded AI Outputs:**
   - Every extracted attribute (flock/herd size, feed mill capacity, location, contact) and lead score (0–100) must cite its public source URL and include a confidence tier.
3. **Human-in-the-Loop Sales Execution:**
   - No automated cold-emailing or WhatsApp auto-dialing in v1. Regional sales managers review, filter, export, and log outreach outcomes manually.
