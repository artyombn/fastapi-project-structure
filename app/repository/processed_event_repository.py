from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.broker_processed_event import BrokerProcessedEvent


class ProcessedEventRepository:
    @staticmethod
    async def exists(session: AsyncSession, event_id: str) -> bool:
        result = await session.execute(
            select(BrokerProcessedEvent.event_id).where(BrokerProcessedEvent.event_id == event_id)
        )
        return result.scalar_one_or_none() is not None

    @staticmethod
    async def mark(session: AsyncSession, *, event_id: str, event_type: str) -> None:
        session.add(BrokerProcessedEvent(event_id=event_id, event_type=event_type))
