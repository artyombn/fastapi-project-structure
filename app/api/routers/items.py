from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import get_db_session
from app.schemas.item import ItemRead
from app.services.item_service import ItemService

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=list[ItemRead])
async def read_items(db: AsyncSession = Depends(get_db_session)) -> list[ItemRead]:
    return await ItemService.list_items(session=db)
