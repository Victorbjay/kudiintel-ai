---
name: no-ai-slop
description: Keep code, docs, and UI grounded, concise, and free of generic AI filler or unverified claims.
---

# No AI Slop

1. **No fabricated data or metrics:** Never hardcode fake lead counts, fake accuracy percentages, or placeholder "sample" prospects in production code. Use clearly marked test fixtures in `tests/fixtures/`.
2. **No bloated abstractions:** Write small, single-purpose functions. Do not add unused interfaces, speculative factories, or redundant wrapper classes.
3. **Ground every AI output:** Any prospect attribute or score returned by Gemini must carry its `source_url` and `confidence` score.
4. **Direct, clear copy:** UI labels and docs should use plain agricultural B2B sales terms (farms, feed mills, agro-dealers, distributors).
