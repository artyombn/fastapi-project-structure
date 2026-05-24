from __future__ import annotations

import json
from datetime import datetime, timezone

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.logging import logger
from app.events.contracts import build_kafka_headers
from app.repository.broker_outbox_event_repository import BrokerOutboxEventRepository
from app.services.protocols import KafkaProducerProtocol


class OutboxPublisherService:
    @classmethod
    async def publish_envelope(
        cls,
        producer: KafkaProducerProtocol,
        *,
        topic: str,
        key: str,
        envelope: dict,
    ) -> None:
        payload_bytes = json.dumps(envelope, default=str).encode("utf-8")
        await producer.send_and_wait(
            topic,
            value=payload_bytes,
            key=key.encode("utf-8"),
            headers=build_kafka_headers(envelope),
        )

    @classmethod
    async def load_pending_batch(cls, session: AsyncSession):
        return await BrokerOutboxEventRepository.get_pending_batch(
            session,
            batch_size=settings.OUTBOX_BATCH_SIZE,
            max_attempts=settings.OUTBOX_MAX_ATTEMPTS,
        )

    @classmethod
    async def process_batch(
        cls,
        producer: KafkaProducerProtocol,
        *,
        session: AsyncSession,
    ) -> int:
        rows = await cls.load_pending_batch(session)
        if not rows:
            return 0

        for row in rows:
            try:
                await cls.publish_envelope(
                    producer,
                    topic=row.topic,
                    key=row.key,
                    envelope=row.envelope,
                )
                BrokerOutboxEventRepository.mark_published(
                    row,
                    published_at=datetime.now(timezone.utc),
                )
            except Exception as exc:
                logger.exception("outbox publish failed for row_id={}", row.id)
                BrokerOutboxEventRepository.mark_failed(row, error=str(exc))
                if row.attempts >= settings.OUTBOX_MAX_ATTEMPTS:
                    BrokerOutboxEventRepository.mark_dead(
                        row,
                        published_at=datetime.now(timezone.utc),
                    )

        await session.commit()
        return len(rows)
