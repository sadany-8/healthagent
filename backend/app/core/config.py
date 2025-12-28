from pydantic_settings import BaseSettings
from typing import Optional, List
from functools import lru_cache


class Settings(BaseSettings):
    APP_NAME: str = "AI Health Advisor"
    APP_VERSION: str = "1.0.0"

    DEFAULT_UPLOAD_DIR: str = r"mnt\AI\AiAgent\AIHealthAgent\healthagent\docs\UserFiles"

    # # Security
    # SECRET_KEY: str
    # ALGORITHM: str = "HS256"
    # ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    # REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Chunking File
    CHUNK_SIZE : int = 100

    # Database
    DATABASE_URL: str
    DB_ECHO: bool = False


    # # LLM Configuration
    # OPENAI_API_KEY: Optional[str] = None
    # ANTHROPIC_API_KEY: Optional[str] = None
    # LLM_PROVIDER: str = "openai"
    # LLM_MODEL: str = "gpt-4-turbo-preview"
    # LLM_TEMPERATURE: float = 0.7
    # LLM_MAX_TOKENS: int = 2000


    # # File Upload
    MAX_FILE_SIZE_MB: int = 10
    ALLOWED_FILE_EXTENSIONS: List[str]

    # # Health Data Ranges
    # BLOOD_PRESSURE_SYSTOLIC_MIN: int = 90
    # BLOOD_PRESSURE_SYSTOLIC_MAX: int = 120
    # BLOOD_PRESSURE_DIASTOLIC_MIN: int = 60
    # BLOOD_PRESSURE_DIASTOLIC_MAX: int = 80
    # BLOOD_SUGAR_FASTING_MIN: float = 70.0
    # BLOOD_SUGAR_FASTING_MAX: float = 100.0
    # BLOOD_SUGAR_RANDOM_MIN: float = 70.0
    # BLOOD_SUGAR_RANDOM_MAX: float = 140.0

    # # CORS
    # BACKEND_CORS_ORIGINS: list = ["http://localhost:8501", "http://localhost:3000"]

    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


settings = get_settings()
