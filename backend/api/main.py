from fastapi import FastAPI
from backend.api.routes import router as api_router

app = FastAPI(title="Almorooj Dairy API", version="0.1.0")

app.include_router(api_router, prefix="/api")


@app.get("/health", tags=["health"])
def health_check() -> dict:
    """Simple health endpoint."""
    return {"status": "ok"}
