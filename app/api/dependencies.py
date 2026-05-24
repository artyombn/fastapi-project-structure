from va_shared.db.dependencies import get_db_session_factory

from app.db.database import async_session_maker

get_db_session = get_db_session_factory(async_session_maker)
get_db_session.__doc__ = "Return an async SQLAlchemy session for an HTTP handler."
