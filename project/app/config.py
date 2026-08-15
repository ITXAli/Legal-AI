from functools import lru_cache
from pydrantic_settings import BaseSetings, SettingsConfigDict

class Settings(BaseSettings):
    api_key: str
    environment: str
    log_level: str

    model_config= SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

@lru_cache()
def get_settings() -> Settings:
    return Settings()
