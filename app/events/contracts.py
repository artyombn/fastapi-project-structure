from __future__ import annotations

from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict

HEADER_EVENT_ID = "event-id"
HEADER_EVENT_TYPE = "event-type"
HEADER_EVENT_VERSION = "event-version"
HEADER_PRODUCER = "producer"
HEADER_CORRELATION_ID = "correlation-id"
HEADER_CAUSATION_ID = "causation-id"
HEADER_CONTENT_TYPE = "content-type"
CONTENT_TYPE_JSON = b"application/json"


class EventEnvelope(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_id: str
    event_type: str
    event_version: int = 1
    producer: str
    correlation_id: str | None = None
    causation_id: str | None = None
    payload: dict[str, Any]


def build_event_envelope(
    *,
    event_type: str,
    payload: BaseModel | dict[str, Any],
    producer: str,
    correlation_id: str | None = None,
    causation_id: str | None = None,
) -> dict[str, Any]:
    event_payload = payload.model_dump(mode="json") if isinstance(payload, BaseModel) else payload
    envelope = EventEnvelope(
        event_id=str(uuid4()),
        event_type=event_type,
        producer=producer,
        correlation_id=correlation_id,
        causation_id=causation_id,
        payload=event_payload,
    )
    return envelope.model_dump(mode="json")


def build_kafka_headers(envelope: dict[str, Any]) -> list[tuple[str, bytes]]:
    headers: list[tuple[str, bytes]] = [
        (HEADER_EVENT_ID, str(envelope["event_id"]).encode("utf-8")),
        (HEADER_EVENT_TYPE, str(envelope["event_type"]).encode("utf-8")),
        (HEADER_EVENT_VERSION, str(envelope.get("event_version", 1)).encode("utf-8")),
        (HEADER_PRODUCER, str(envelope.get("producer", "app")).encode("utf-8")),
        (HEADER_CONTENT_TYPE, CONTENT_TYPE_JSON),
    ]
    if envelope.get("correlation_id"):
        headers.append((HEADER_CORRELATION_ID, str(envelope["correlation_id"]).encode("utf-8")))
    if envelope.get("causation_id"):
        headers.append((HEADER_CAUSATION_ID, str(envelope["causation_id"]).encode("utf-8")))
    return headers
