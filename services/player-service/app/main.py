from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator

from fastapi import FastAPI
from sqlmodel import SQLModel

from app.api.routes import router
from app.config import settings
from app.dependencies import _engine


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    Runs once at startup (before yield) and once at shutdown (after yield).
    - Startup: create DB tables if they don't exist yet.
    - Shutdown: dispose the connection pool cleanly.
    """
    # Create all SQLModel tables. In production you would use Alembic migrations
    # instead, but for development this is enough to get started.
    async with _engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    yield  # service runs here

    await _engine.dispose()


def create_app() -> FastAPI:
    app = FastAPI(
        title="Player Service",
        description="Owns player identity, stats, level and gold.",
        version="0.1.0",
        lifespan=lifespan,
    )

    app.include_router(router)

    @app.get("/health", tags=["ops"])
    async def health() -> dict[str, str]:
        """Used by Docker healthcheck and load balancers."""
        return {"status": "ok", "service": "player-service"}

    return app


# The app instance is what uvicorn imports: `uvicorn app.main:app`
app = create_app()