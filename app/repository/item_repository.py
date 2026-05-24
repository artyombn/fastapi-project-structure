from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.item import Item


class ItemRepository:
    @staticmethod
    async def list_items(session: AsyncSession) -> list[Item]:
        result = await session.scalars(select(Item).order_by(Item.id))
        return list(result)
