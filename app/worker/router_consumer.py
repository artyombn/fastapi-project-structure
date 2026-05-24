from __future__ import annotations

import asyncio
import signal

from app.core.config import settings
from app.core.logging import LoggingRuntimeRole, configure_logging, logger
from app.db.database import async_session_maker
from app.events.topics import INBOUND_TOPICS
from app.repository.processed_event_repository import ProcessedEventRepository
from app.services.router_service import HANDLERS
from app.worker.kafka import consume_envelopes
from app.worker.runtime import run_consumer_loop

_shutdown = asyncio.Event()

configure_logging(runtime_role=LoggingRuntimeRole.WORKER)


def _install_signal_handlers(loop: asyncio.AbstractEventLoop) -> None:
    for sig in (signal.SIGTERM, signal.SIGINT):
        try:
            loop.add_signal_handler(sig, _shutdown.set)
        except NotImplementedError:
            pass


async def main() -> None:
    if not settings.KAFKA_BROKERS:
        logger.error("operation=router_consumer status=fail reason=missing_kafka_brokers")
        return

    loop = asyncio.get_running_loop()
    _install_signal_handlers(loop)

    envelopes = consume_envelopes(
        bootstrap_servers=settings.KAFKA_BROKERS,
        group_id=settings.KAFKA_CONSUMER_GROUP_ID,
        topics=list(INBOUND_TOPICS),
        client_id=f"{settings.KAFKA_CLIENT_ID}-consumer",
        shutdown_event=_shutdown,
    )
    await run_consumer_loop(
        envelopes=envelopes,
        handlers=HANDLERS,
        session_factory=async_session_maker,
        processed_events_dao=ProcessedEventRepository,
    )


if __name__ == "__main__":
    asyncio.run(main())
