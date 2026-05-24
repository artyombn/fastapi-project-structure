from va_shared.db.database import Base, create_engine_and_session, create_sync_engine_and_session

from app.core.config import settings


engine, async_session_maker = create_engine_and_session(
    settings.get_database_url(),
    echo=False,
)
engine_sync, sync_session_maker = create_sync_engine_and_session(
    settings.get_sync_db_url(),
    echo=False,
)

__all__ = ["Base", "engine", "async_session_maker", "engine_sync", "sync_session_maker"]
