from uuid import UUID, uuid4
from sqlmodel import Field, SQLModel


# ---------------------------------------------------------------------------
# Definition tables — populated at startup from content/world/rooms.yaml.
# These are read-only during normal gameplay.
# ---------------------------------------------------------------------------

class RoomDefinition(SQLModel, table=True):
    """
    Static definition of a room loaded from YAML content files.
    Contains only design-time data — no runtime state.
    """

    __tablename__ = "room_definition"

    id: str = Field(primary_key=True)   # e.g. "tavern_main" — from YAML
    name: str
    description: str


class ExitDefinition(SQLModel, table=True):
    """
    Directional connection between two rooms.
    Stored separately to allow querying exits without loading the full room.
    """

    __tablename__ = "exit_definition"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    from_room_id: str = Field(foreign_key="room_definition.id")
    direction: str       # "north", "south", "east", "west", "up", "down"
    to_room_id: str      # destination room id


# ---------------------------------------------------------------------------
# State tables — written by the game at runtime.
# ---------------------------------------------------------------------------

class PlayerPosition(SQLModel, table=True):
    """Tracks which room a player is currently in."""

    __tablename__ = "player_position"

    player_id: UUID = Field(primary_key=True)
    room_id: str = Field(foreign_key="room_definition.id")


class NpcPosition(SQLModel, table=True):
    """Tracks which room an NPC is currently in."""

    __tablename__ = "npc_position"

    npc_id: str = Field(primary_key=True)
    room_id: str = Field(foreign_key="room_definition.id")