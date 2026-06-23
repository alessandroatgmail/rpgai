import json
from uuid import UUID

from redis.asyncio import Redis

from app.domain.models import GameSession
from app.config import settings


class SessionRepository:
    """
    Stores and retrieves game sessions from Redis.
    Each session is a JSON string stored at key "session:{session_id}".
    """

    def __init__(self, redis: Redis) -> None:
        self._redis = redis

    def _key(self, session_id: UUID) -> str:
        return f"session:{session_id}"

    async def save(self, session: GameSession) -> None:
        await self._redis.set(
            self._key(session.session_id),
            session.model_dump_json(),
            ex=settings.session_ttl_seconds,  # resets TTL on every save
        )

    async def get(self, session_id: UUID) -> GameSession | None:
        raw = await self._redis.get(self._key(session_id))
        if raw is None:
            return None
        return GameSession.model_validate_json(raw)

    async def delete(self, session_id: UUID) -> None:
        await self._redis.delete(self._key(session_id))