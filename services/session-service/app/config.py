
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    redis_url: str = Field(..., description="Redis connection URL", env="REDIS_URL")
    rabbitmq_url: str = Field(..., description="RabbitMQ AMQP URL", env="RABBITMQ_URL")
    log_level: str = Field("info")

    # Session expires after 24 hours of inactivity
    session_ttl_seconds: int = Field(86400)

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()