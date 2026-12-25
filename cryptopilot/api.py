from contextlib import asynccontextmanager
from fastapi import FastAPI, Query
from cryptopilot.config import settings
from cryptopilot.services import get_status, get_events, startup

@asynccontextmanager
async def lifespan(app: FastAPI):
    startup()
    yield

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Milestone 1 status API. Paper-only; no order execution endpoints.",
    lifespan=lifespan,
)

@app.get("/")
def root() -> dict:
    return {"message": "CryptoPilot AI is running", "docs": "/docs"}

@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "cryptopilot-api"}

@app.get("/api/v1/status")
def status() -> dict:
    return get_status()

@app.get("/api/v1/events")
def events(limit: int = Query(default=20, ge=1, le=100)) -> dict:
    return {"items": get_events(limit)}
