import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
env_path = PROJECT_ROOT / ".env"
load_dotenv(dotenv_path=env_path)


class DatabaseConfig:
    ASYNC_DATABASE_URL: str = os.getenv(
        "DATABASE_URL", "postgresql+asyncpg://postgres:password@localhost:5432/demo_db"
    )

    SYNC_DATABASE_URL: str = os.getenv(
        "DATABASE_URL_SYNC", "postgresql://postgres:password@localhost:5432/demo_db"
    )

    # Connection pool settings
    POOL_SIZE: int = int(os.getenv("DB_POOL_SIZE", "5"))
    MAX_OVERFLOW: int = int(os.getenv("DB_MAX_OVERFLOW", "10"))

    # Debug mode - in SQL queries
    ECHO_SQL: bool = os.getenv("DEBUG", "False").lower() == "true"


# Global config instance
db_config = DatabaseConfig()


def get_database_url(async_mode: bool = True) -> str:
    if async_mode:
        return db_config.ASYNC_DATABASE_URL
    return db_config.SYNC_DATABASE_URL
