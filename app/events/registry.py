from typing import Type

from pydantic import BaseModel

INBOUND_PAYLOAD_BY_EVENT_TYPE: dict[str, Type[BaseModel]] = {}
