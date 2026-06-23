from uuid import UUID, uuid4
from datetime import datetime
from enum import StrEnum
from pydantic import BaseModel, Field


class SessionStatus(StrEnum):
    ACTIVE = "active"
    PAUSED = "paused"
    ENDED = "ended"


class GameSession(BaseModel):
    """
    Volatile session state stored in Redis.
    Not a SQLModel table — Redis holds this as a JSON string.
    """
    session_id: UUID = Field(default_factory=uuid4)
    player_id: UUID
    current_room_id: str
    game_time_minutes: int = Field(default=0)  # total game minutes elapsed
    status: SessionStatus = Field(default=SessionStatus.ACTIVE)
    started_at: datetime = Field(default_factory=datetime.utcnow)


class SessionStartRequest(BaseModel):
    """Payload for POST /session/start"""
    player_id: UUID
    starting_room_id: str


class SessionRead(GameSession):
    """Response returned by GET /session/{session_id}"""
    pass