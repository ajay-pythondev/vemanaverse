from pydantic import AnyHttpUrl, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
  model_config = SettingsConfigDict(env_file=".env", env_ignore_empty=True)

  app_name: str = "VemanaVerse API"
  api_v1_prefix: str = "/api/v1"
  database_url: str = Field(default="sqlite+aiosqlite:///./vemanaverse.db")
  openai_api_key: str | None = None
  ollama_base_url: AnyHttpUrl | None = None
  dalle_api_key: str | None = None
  s3_bucket: str | None = None
  s3_region: str | None = None
  s3_endpoint_url: AnyHttpUrl | None = None
  cors_origins: list[str] = ["*"]
  scheduler_timezone: str = "Asia/Kolkata"


settings = Settings()

