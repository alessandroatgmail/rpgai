from uuid import UUID, uuid4
from sqlmodel import Field, SQLModel

class PlayerBase(SQLModel):
    """
    Fields shared between the DB table and the API response schema.
    No framework-specific imports here — only pure Python and SQLModel types.
    """
    name: str = Field(min_length=1, max_length=100)
    player_class: str = Field(default="warrior")
    max_hp: int = Field(default=0, ge=0)
    current_hp: int = Field(default=0, ge=0)
    war_skills: int = Field(default=0, ge=20, le=100)
    ballistic_skills: int = Field(default=0, ge=20, le=100)
    strength: int = Field(default=0, ge=20, le=100)
    toughness: int = Field(default=0, ge=20, le=100)
    initiative: int = Field(default=0, ge=20, le=100)
    agility: int = Field(default=0, ge=20, le=100)
    dexterity: int = Field(default=0, ge=20, le=100)
    intelligence: int = Field(default=0, ge=20, le=100)
    willpower: int = Field(default=0, ge=20, le=100)
    Fellowship: int = Field(default=0, ge=20, le=100)
    fate: int = Field(default=0, ge=0, le=10)
    resiliance: int = Field(default=0, ge=0, le=10)
    movement: int = Field(default=4, ge=0, le=10)

class Player(PlayerBase, table=True):
    """
    Database table. The `table=True` flag tells SQLModel to create a
    real SQL table for this model.
    """

    id: UUID = Field(default_factory=uuid4, primary_key=True)


class PlayerCreate(PlayerBase):
    """Payload accepted by POST /players/ — no id yet."""
    pass


class PlayerRead(PlayerBase):
    """Response returned by GET /players/{player_id} — includes id."""
    id: UUID