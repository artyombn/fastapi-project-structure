from __future__ import annotations

import inspect
from collections.abc import AsyncIterable, Mapping

from app.core.logging import logger


async def run_consumer_loop(
    *,
    envelopes: AsyncIterable[dict],
    handlers: Mapping[str, object],
    session_factory,
    processed_events_dao,
) -> None:
    async for envelope in envelopes:
        event_id = str(envelope.get("event_id") or "")
        event_type = str(envelope.get("event_type") or "")
        handler = handlers.get(event_type)
        if handler is None:
            logger.info("step=skip reason=no_handler event_type={}", event_type)
            continue

        async with session_factory() as session:
            try:
                if event_id and await processed_events_dao.exists(session, event_id):
                    logger.info("step=skip reason=already_processed event_id={}", event_id)
                    continue

                result = handler(envelope, session)
                if inspect.isawaitable(result):
                    result = await result

                if result != "failed" and event_id:
                    await processed_events_dao.mark(
                        session,
                        event_id=event_id,
                        event_type=event_type,
                    )
                await session.commit()
            except Exception:
                await session.rollback()
                raise
