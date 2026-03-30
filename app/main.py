from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize application resources before the app starts serving."""

    await init_db()
    yield


app = FastAPI(title="GymTrackr API", version="0.1.0", lifespan=lifespan)


@app.get("/health", response_model=dict[str, str])
async def health_check() -> dict[str, str]:
    """Simple health-check endpoint."""

    return {"status": "ok"}
