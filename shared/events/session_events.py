from uuid import UUID, uuid4
from pydantic import BaseModel, Field
from datetime import datetime, UTC


class GameSessionStarted(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid4()))
    correlation_id: str
    occurred_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    session_id: UUID
    player_id: UUID
    starting_room_id: str


class GameSessionEnded(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid4()))
    correlation_id: str
    occurred_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    session_id: UUID
    player_id: UUID


class GameSessionPaused(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid4()))
    correlation_id: str
    occurred_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    session_id: UUID
    player_id: UUID