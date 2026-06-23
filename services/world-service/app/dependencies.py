from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession

from app.config import settings

# Engine and session factory are created once at module load time
# and reused for every request — creating a new engine per request
# would exhaust the connection pool quickly.
_engine = create_async_engine(settings.player_db_url, echo=False)
_session_factory = async_sessionmaker(_engine, expire_on_commit=False)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """
    FastAPI dependency that yields a database session per request.
    The session is automatically closed when the request ends,
    even if an exception is raised.
    """
    async with _session_factory() as session:
        yield session