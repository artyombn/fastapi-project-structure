from pydantic_settings import BaseSettings, SettingsConfigDict
from va_shared.db.url import to_async_dsn, to_sync_dsn


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=True,
    )

    POSTGRES_DSN: str = "postgresql://postgres:postgres@localhost:5432/fastapi_project_structure"
    REDIS_DSN: str = "redis://localhost:6379/0"
    KAFKA_BROKERS: str = ""
    KAFKA_CLIENT_ID: str = "fastapi-project-structure"
    KAFKA_CONSUMER_GROUP_ID: str = "fastapi-project-structure.consumer"
    OUTBOX_BATCH_SIZE: int = 100
    OUTBOX_POLL_INTERVAL_MS: int = 1000
    OUTBOX_MAX_ATTEMPTS: int = 10
    LOG_LEVEL: str = "INFO"
    LOG_SERIALIZE: bool = False
    LOG_TO_FILES: bool = False
    LOG_DIR: str | None = None
    LOG_FILE_BASENAME: str | None = None
    LOG_ROTATION: str = "10 MB"
    LOG_RETENTION: str = "7 days"
    LOG_COMPRESSION: str | None = "zip"

    def get_database_url(self) -> str:
        return to_async_dsn(self.POSTGRES_DSN)

    def get_sync_db_url(self) -> str:
        return to_sync_dsn(self.POSTGRES_DSN)

    def get_redis_url(self) -> str:
        return self.REDIS_DSN


settings = Settings()


def get_settings() -> Settings:
    return settings
