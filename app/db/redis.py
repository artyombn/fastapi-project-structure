from va_shared.db.dependencies import get_redis_async_factory

from app.core.config import settings


get_redis = get_redis_async_factory(redis_dsn=settings.get_redis_url())
