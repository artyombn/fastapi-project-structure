from va_shared.log.bootstrap import configure_logging as shared_configure_logging
from va_shared.log.bootstrap import logger
from va_shared.log.settings import LoggingRuntimeRole, LoggingSettings

from app.core.config import settings

__all__ = ["LoggingRuntimeRole", "configure_logging", "logger"]


def configure_logging(
    *,
    runtime_role: LoggingRuntimeRole,
    intercept_uvicorn: bool = True,
) -> None:
    shared_configure_logging(
        LoggingSettings(
            LOG_LEVEL=settings.LOG_LEVEL,
            LOG_SERIALIZE=settings.LOG_SERIALIZE,
            LOG_TO_FILES=settings.LOG_TO_FILES,
            LOG_DIR=settings.LOG_DIR,
            LOG_FILE_BASENAME=settings.LOG_FILE_BASENAME,
            LOG_RUNTIME_ROLE=runtime_role,
            LOG_ROTATION=settings.LOG_ROTATION,
            LOG_RETENTION=settings.LOG_RETENTION,
            LOG_COMPRESSION=settings.LOG_COMPRESSION,
        ),
        intercept_uvicorn=intercept_uvicorn,
    )
