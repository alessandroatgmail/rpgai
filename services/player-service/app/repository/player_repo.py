from uuid import UUID

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.domain.models import Player, PlayerCreate


class PlayerRepository:
    """
    All database access for the player domain lives here.
    Route handlers and event subscribers never import SQLModel directly —
    they call this repository instead.
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, data: PlayerCreate) -> Player:
        player = Player.model_validate(data)
        self._session.add(player)
        await self._session.commit()
        await self._session.refresh(player)
        return player

    async def get_by_id(self, player_id: UUID) -> Player | None:
        result = await self._session.exec(
            select(Player).where(Player.id == player_id)
        )
        return result.first()

    async def update(self, player: Player) -> Player:
        self._session.add(player)
        await self._session.commit()
        await self._session.refresh(player)
        return player