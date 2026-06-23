from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator

from fastapi import FastAPI

from app.api.routes import router
from app.dependencies import get_redis


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # Verify Redis is reachable at startup
    redis = await get_redis()
    await redis.ping()
    yield
    await redis.aclose()


def create_app() -> FastAPI:
    app = FastAPI(
        title="Session Service",
        description="Manages game session lifecycle — start, pause, end.",
        version="0.1.0",
        lifespan=lifespan,
    )

    app.include_router(router)

    @app.get("/health", tags=["ops"])
    async def health() -> dict[str, str]:
        return {"status": "ok", "service": "session-service"}

    return app


app = create_app()