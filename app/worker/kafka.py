from __future__ import annotations

import asyncio
import json
from collections.abc import AsyncIterator


async def build_producer(*, bootstrap_servers: str, client_id: str):
    try:
        from aiokafka import AIOKafkaProducer
    except ModuleNotFoundError as exc:
        raise RuntimeError("Install aiokafka to run Kafka workers.") from exc

    producer = AIOKafkaProducer(
        bootstrap_servers=bootstrap_servers,
        client_id=client_id,
    )
    await producer.start()
    return producer


async def consume_envelopes(
    *,
    bootstrap_servers: str,
    group_id: str,
    topics: list[str],
    client_id: str,
    shutdown_event: asyncio.Event,
) -> AsyncIterator[dict]:
    try:
        from aiokafka import AIOKafkaConsumer
    except ModuleNotFoundError as exc:
        raise RuntimeError("Install aiokafka to run Kafka workers.") from exc

    consumer = AIOKafkaConsumer(
        *topics,
        bootstrap_servers=bootstrap_servers,
        group_id=group_id,
        client_id=client_id,
        enable_auto_commit=True,
        value_deserializer=lambda value: json.loads(value.decode("utf-8")),
    )
    await consumer.start()
    try:
        while not shutdown_event.is_set():
            records = await consumer.getmany(timeout_ms=1000)
            for batch in records.values():
                for message in batch:
                    yield message.value
    finally:
        await consumer.stop()
