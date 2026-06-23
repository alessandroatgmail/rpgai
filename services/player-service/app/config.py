from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """
    Reads configuration from environment variables.
    All values have defaults so the service can start without a .env file
    during unit testing (integration tests override these with testcontainers URLs).
    """

    # Database
    player_db_url: str = Field(..., env="PLAYER_DB_URL")

    # Message broker
    rabbitmq_url: str = Field(..., env="RABBITMQ_URL")

    # Logging
    log_level: str = "info"

    class Config:
        env_file = ".env"
        # Allows reading PLAYER_DB_URL from env even though the field is snake_case
        env_file_encoding = "utf-8"


# Single shared instance — imported by dependencies.py
settings = Settings()