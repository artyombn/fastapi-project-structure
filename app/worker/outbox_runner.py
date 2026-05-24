from __future__ import annotations

import asyncio
import signal

from app.core.config import settings
from app.core.logging import LoggingRuntimeRole, configure_logging, logger
from app.db.database import async_session_maker
from app.services.outbox_publisher import OutboxPublisherService
from app.worker.kafka import build_producer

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
        logger.error("operation=outbox_runner status=fail reason=missing_kafka_brokers")
        return

    loop = asyncio.get_running_loop()
    _install_signal_handlers(loop)

    producer = await build_producer(
        bootstrap_servers=settings.KAFKA_BROKERS,
        client_id=f"{settings.KAFKA_CLIENT_ID}-outbox",
    )
    poll_seconds = max(settings.OUTBOX_POLL_INTERVAL_MS, 100) / 1000
    try:
        while not _shutdown.is_set():
            async with async_session_maker() as session:
                processed = await OutboxPublisherService.process_batch(
                    producer,
                    session=session,
                )
            if processed < settings.OUTBOX_BATCH_SIZE:
                try:
                    await asyncio.wait_for(_shutdown.wait(), timeout=poll_seconds)
                except asyncio.TimeoutError:
                    pass
    finally:
        await producer.stop()


if __name__ == "__main__":
    asyncio.run(main())
