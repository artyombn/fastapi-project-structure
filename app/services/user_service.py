from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.repository.user_repository import UserRepository


class UserService:
    @staticmethod
    async def list_users(*, session: AsyncSession) -> list[User]:
        return await UserRepository.list_users(session)
