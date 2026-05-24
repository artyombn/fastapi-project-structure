from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.broker_outbox_event import BrokerOutboxEvent


class BrokerOutboxEventRepository:
    @staticmethod
    async def add_event(
        session: AsyncSession,
        *,
        topic: str,
        key: str,
        event_type: str,
        envelope: dict,
    ) -> BrokerOutboxEvent:
        row = BrokerOutboxEvent(
            topic=topic,
            key=key,
            event_type=event_type,
            envelope=envelope,
        )
        session.add(row)
        await session.flush()
        await session.refresh(row)
        return row

    @staticmethod
    async def get_pending_batch(
        session: AsyncSession,
        *,
        batch_size: int,
        max_attempts: int,
    ) -> list[BrokerOutboxEvent]:
        query = (
            select(BrokerOutboxEvent)
            .where(BrokerOutboxEvent.published_at.is_(None))
            .where(BrokerOutboxEvent.dead_at.is_(None))
            .where(BrokerOutboxEvent.attempts < max_attempts)
            .order_by(BrokerOutboxEvent.id)
            .limit(batch_size)
        )
        result = await session.scalars(query)
        return list(result)

    @staticmethod
    async def list_events(session: AsyncSession) -> list[BrokerOutboxEvent]:
        result = await session.scalars(select(BrokerOutboxEvent).order_by(BrokerOutboxEvent.id))
        return list(result)

    @staticmethod
    def mark_published(row: BrokerOutboxEvent, *, published_at: datetime) -> None:
        row.published_at = published_at
        row.last_error = None

    @staticmethod
    def mark_failed(row: BrokerOutboxEvent, *, error: str) -> None:
        row.attempts += 1
        row.last_error = error

    @staticmethod
    def mark_dead(row: BrokerOutboxEvent, *, published_at: datetime) -> None:
        row.dead_at = published_at
        row.published_at = published_at
