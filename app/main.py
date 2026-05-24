from fastapi import FastAPI
from va_shared.log.handlers import register_unhandled_exception_handler
from va_shared.log.middleware import AccessLoggingMiddleware
from va_shared.observability.health import setup_healthz

from app.api.router import router
from app.core.logging import LoggingRuntimeRole, configure_logging

APP_TITLE = "fastapi-project-structure"

configure_logging(
    runtime_role=LoggingRuntimeRole.API,
    intercept_uvicorn=True,
)


def create_app() -> FastAPI:
    application = FastAPI(title=APP_TITLE)
    application.add_middleware(AccessLoggingMiddleware)
    register_unhandled_exception_handler(application)
    setup_healthz(application)
    application.include_router(router)

    @application.get("/", tags=["health"])
    async def read_root() -> dict[str, str]:
        return {"message": "Service is running"}

    @application.get("/health", tags=["health"])
    async def read_health() -> dict[str, str]:
        return {"status": "ok"}

    return application


app = create_app()
