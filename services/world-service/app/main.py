from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator
from pathlib import Path

from fastapi import FastAPI
from sqlmodel import SQLModel

from app.api.routes import router
from app.dependencies import _engine, get_session
from shared.content.loader import ContentLoader, ContentNotFoundError
from app.repository.world_repo import WorldRepository


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # ------------------------------------------------------------------
    # 1. Create DB tables
    # ------------------------------------------------------------------
    async with _engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    # ------------------------------------------------------------------
    # 2. Load licensed content from the mounted volume.
    #    Fails fast with a clear error if files are missing — we never
    #    want the service to start silently with an empty world.
    # ------------------------------------------------------------------
    content_dir = Path("/app/content")
    try:
        loader = ContentLoader(content_dir)
        rooms = loader.load_rooms()
    except ContentNotFoundError as exc:
        # Re-raise so uvicorn exits with a non-zero code and Docker
        # marks the container as unhealthy immediately.
        raise RuntimeError(
            f"Cannot start world-service: {exc}\n"
            "Make sure the licensed content volume is mounted at /app/content"
        ) from exc

    # ------------------------------------------------------------------
    # 3. Upsert room definitions into the DB (idempotent)
    # ------------------------------------------------------------------
    async with get_session() as session:
        repo = WorldRepository(session)
        await repo.upsert_room_definitions(rooms)

    yield  # service runs here

    await _engine.dispose()


def create_app() -> FastAPI:
    app = FastAPI(
        title="World Service",
        description="Owns the game map, room definitions, and player/NPC positions.",
        version="0.1.0",
        lifespan=lifespan,
    )

    app.include_router(router)

    @app.get("/health", tags=["ops"])
    async def health() -> dict[str, str]:
        return {"status": "ok", "service": "world-service"}

    return app


app = create_app()