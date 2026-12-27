from fastapi import FastAPI

app = FastAPI(
    title="KudiIntel AgriLead API",
    version="0.1.0",
    description="AI-powered B2B lead generation, local deduplication, and scoring for agricultural sales.",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok", "service": "kudiintel-agrilead-api"}
