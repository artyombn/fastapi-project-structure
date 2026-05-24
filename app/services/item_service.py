from sqlalchemy.ext.asyncio import AsyncSession

from app.models.item import Item
from app.repository.item_repository import ItemRepository


class ItemService:
    @staticmethod
    async def list_items(*, session: AsyncSession) -> list[Item]:
        return await ItemRepository.list_items(session)
