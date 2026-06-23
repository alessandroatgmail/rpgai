from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import get_redis
from app.domain.models import GameSession, SessionRead, SessionStartRequest, SessionStatus
from app.events.publishers import publish_session_ended, publish_session_started
from app.repository.session_repo import SessionRepository

router = APIRouter(prefix="/session", tags=["session"])


@router.post(
    "/start",
    response_model=SessionRead,
    status_code=status.HTTP_201_CREATED,
)
async def start_session(
    payload: SessionStartRequest,
    redis=Depends(get_redis),
) -> SessionRead:
    session = GameSession(
        player_id=payload.player_id,
        current_room_id=payload.starting_room_id,
    )
    repo = SessionRepository(redis)
    await repo.save(session)

    correlation_id = str(uuid4())
    await publish_session_started(session, correlation_id)

    return SessionRead.model_validate(session)


@router.post("/end/{session_id}", status_code=status.HTTP_200_OK)
async def end_session(
    session_id: UUID,
    redis=Depends(get_redis),
) -> dict[str, str]:
    repo = SessionRepository(redis)
    session = await repo.get(session_id)
    if session is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found")

    session.status = SessionStatus.ENDED
    await repo.delete(session_id)

    correlation_id = str(uuid4())
    await publish_session_ended(session, correlation_id)

    return {"status": "ended", "session_id": str(session_id)}


@router.get("/{session_id}", response_model=SessionRead)
async def get_session(
    session_id: UUID,
    redis=Depends(get_redis),
) -> SessionRead:
    repo = SessionRepository(redis)
    session = await repo.get(session_id)
    if session is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found")
    return SessionRead.model_validate(session)