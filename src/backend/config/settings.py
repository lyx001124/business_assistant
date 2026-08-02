from functools import lru_cache
from pathlib import Path
from typing import Annotated

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env", env_file_encoding="utf-8", extra="ignore"
    )

    app_name: str = "Business Assistant"
    app_env: str = "development"
    api_prefix: str = "/api/v1"
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False

    mysql_url: str = "mysql+aiomysql://business_app:business_app@127.0.0.1:3306/business_assistant?charset=utf8mb4"
    mysql_readonly_url: str = "mysql+aiomysql://business_readonly:business_readonly@127.0.0.1:3306/business_assistant?charset=utf8mb4"
    redis_url: str = "redis://127.0.0.1:6379/0"
    chroma_path: Path = PROJECT_ROOT / "data" / "chroma"
    api_docs_path: Path = PROJECT_ROOT / "data" / "api_docs"

    deepseek_api_key: str = ""
    deepseek_base_url: str = "https://api.deepseek.com"
    deepseek_model: str = "deepseek-chat"
    deepseek_temperature: float = 0
    deepseek_timeout_seconds: int = Field(default=20, ge=5, le=120)
    deepseek_max_retries: int = Field(default=1, ge=0, le=5)
    fast_mode: bool = True
    chroma_candidate_limit: int = Field(default=30, ge=5, le=200)
    chroma_retrieval_mode: str = "hybrid"

    tavily_api_key: str = ""
    web_search_enabled: bool = False
    sql_max_rows: int = Field(default=100, ge=1, le=1000)
    sql_timeout_seconds: int = Field(default=15, ge=1, le=60)
    cors_origins: Annotated[list[str], NoDecode] = ["http://localhost:5173"]
    auth_enabled: bool = False
    jwt_secret: str = "change-me-in-production"
    jwt_expire_minutes: int = Field(default=720, ge=5, le=10080)
    demo_user_email: str = "admin@example.com"
    demo_user_password: str = "change-me"
    rate_limit_enabled: bool = True
    rate_limit_per_minute: int = Field(default=60, ge=1, le=10000)
    embedding_provider: str = "hash"
    embedding_model: str = "text-embedding-3-small"
    embedding_api_key: str = ""
    embedding_base_url: str = ""

    @field_validator("debug", mode="before")
    @classmethod
    def parse_debug(cls, value: object) -> object:
        if isinstance(value, str):
            normalized = value.strip().lower()
            if normalized in {"release", "production", "prod", "off"}:
                return False
            if normalized in {"development", "dev", "debug", "on"}:
                return True
        return value

    @field_validator("cors_origins", mode="before")
    @classmethod
    def split_origins(cls, value: object) -> object:
        if isinstance(value, str):
            return [part.strip() for part in value.split(",") if part.strip()]
        return value

    @field_validator("chroma_retrieval_mode")
    @classmethod
    def validate_retrieval_mode(cls, value: str) -> str:
        normalized = value.lower().strip()
        if normalized not in {"baseline", "hybrid"}:
            raise ValueError("CHROMA_RETRIEVAL_MODE 必须为 baseline 或 hybrid")
        return normalized

    @property
    def deepseek_configured(self) -> bool:
        return bool(self.deepseek_api_key.strip())

    @property
    def auth_safe(self) -> bool:
        return not self.auth_enabled or self.jwt_secret != "change-me-in-production"


@lru_cache
def get_settings() -> Settings:
    return Settings()
