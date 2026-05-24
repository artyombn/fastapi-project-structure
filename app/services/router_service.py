from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Awaitable, Callable, Literal

from sqlalchemy.ext.asyncio import AsyncSession

HandlerResult = Literal["processed", "skipped", "failed"]
EventHandler = Callable[[dict[str, Any], AsyncSession], HandlerResult | Awaitable[HandlerResult]]

HANDLERS: Mapping[str, EventHandler] = {}
