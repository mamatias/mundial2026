from fastapi import FastAPI

from backend.api import auth, health, predictions
from backend.core.config import settings
from backend.database.session import engine
from backend.database.base import Base

# Ensure models are imported so Alembic can detect them
from backend import models  # noqa: F401

app = FastAPI(title="Mundial 2026 Pronósticos API")

app.include_router(health.router)
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(predictions.router, prefix="/predictions", tags=["predictions"])

@app.on_event("startup")
def startup_event() -> None:
    settings
