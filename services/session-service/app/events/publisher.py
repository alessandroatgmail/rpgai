from app.domain.models import GameSession
from shared.events.session_events import GameSessionEnded, GameSessionStarted
from app.dependencies import get_broker


async def publish_session_started(session: GameSession, correlation_id: str) -> None:
    event = GameSessionStarted(
        correlation_id=correlation_id,
        session_id=session.session_id,
        player_id=session.player_id,
        starting_room_id=session.current_room_id,
    )
    async with get_broker() as broker:
        await broker.publish(event, queue="session.started")


async def publish_session_ended(session: GameSession, correlation_id: str) -> None:
    event = GameSessionEnded(
        correlation_id=correlation_id,
        session_id=session.session_id,
        player_id=session.player_id,
    )
    async with get_broker() as broker:
        await broker.publish(event, queue="session.ended")