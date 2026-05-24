from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    @staticmethod
    async def list_users(session: AsyncSession) -> list[User]:
        result = await session.scalars(select(User).order_by(User.id))
        return list(result)
