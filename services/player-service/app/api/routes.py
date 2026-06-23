from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession

from app.dependencies import get_session
from app.domain.models import PlayerCreate, PlayerRead
from app.repository.player_repo import PlayerRepository

router = APIRouter(prefix="/players", tags=["players"])


@router.post(
    "/",
    response_model=PlayerRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new player character",
)
async def create_player(
    payload: PlayerCreate,
    session: AsyncSession = Depends(get_session),
) -> PlayerRead:
    repo = PlayerRepository(session)
    player = await repo.create(payload)
    return PlayerRead.model_validate(player)


@router.get(
    "/{player_id}",
    response_model=PlayerRead,
    summary="Get player by ID",
)
async def get_player(
    player_id: UUID,
    session: AsyncSession = Depends(get_session),
) -> PlayerRead:
    repo = PlayerRepository(session)
    player = await repo.get_by_id(player_id)
    if player is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Player {player_id} not found",
        )
    return PlayerRead.model_validate(player)