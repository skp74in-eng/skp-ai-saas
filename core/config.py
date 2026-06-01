from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import List, Union
import os


# =====================================================
# SETTINGS CLASS (PRODUCTION READY)
# =====================================================

class Settings(BaseSettings):

    # =========================
    # APP CORE
    # =========================
    APP_NAME: str = "SKP AI SaaS"
    APP_VERSION: str = "1.0.0"

    APP_ENV: str = os.getenv("APP_ENV", "development")
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"

    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", 8000))


    # =========================
    # SECURITY (JWT)
    # =========================
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me")
    JWT_SECRET_KEY: str = os.getenv("JWT_SECRET_KEY", "change-me")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")

    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60)
    )


    # =========================
    # DATABASE
    # =========================
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./skp_ai.db"
    )


    # =========================
    # REDIS (CACHE / QUEUE)
    # =========================
    REDIS_HOST: str = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT: int = int(os.getenv("REDIS_PORT", 6379))


    # =========================
    # AI PROVIDERS (GROQ FIRST)
    # =========================
    GROQ_API_KEY_1: str = os.getenv("GROQ_API_KEY_1", "")
    GROQ_API_KEY_2: str = os.getenv("GROQ_API_KEY_2", "")
    GROQ_API_KEY_3: str = os.getenv("GROQ_API_KEY_3", "")
    GROQ_API_KEY_4: str = os.getenv("GROQ_API_KEY_4", "")
    GROQ_API_KEY_5: str = os.getenv("GROQ_API_KEY_5", "")

    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    OLLAMA_URL: str = os.getenv("OLLAMA_URL", "http://localhost:11434")


    # =========================
    # FRONTEND CONFIG
    # =========================
    FRONTEND_URL: str = os.getenv(
        "FRONTEND_URL",
        "http://localhost:5173"
    )


    # =========================
    # WEBSOCKET
    # =========================
    WEBSOCKET_URL: str = os.getenv(
        "WEBSOCKET_URL",
        "ws://localhost:8000/ws"
    )


    # =========================
    # FILE STORAGE PATHS
    # =========================
    UPLOAD_DIR: str = os.getenv(
        "UPLOAD_DIR",
        "backend/storage/uploads"
    )

    EXPORT_DIR: str = os.getenv(
        "EXPORT_DIR",
        "backend/storage/exports"
    )

    TEMP_DIR: str = os.getenv(
        "TEMP_DIR",
        "backend/storage/temp"
    )


    # =========================
    # VOICE AI SETTINGS
    # =========================
    VOICE_ENABLED: bool = os.getenv("VOICE_ENABLED", "true").lower() == "true"
    WAKEWORD_ENABLED: bool = os.getenv("WAKEWORD_ENABLED", "true").lower() == "true"


    # =========================
    # EMAIL CONFIG (SMTP)
    # =========================
    SMTP_HOST: str = os.getenv("SMTP_HOST", "smtp.gmail.com")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", 587))
    SMTP_USER: str = os.getenv("SMTP_USER", "")
    SMTP_PASSWORD: str = os.getenv("SMTP_PASSWORD", "")


    # =========================
    # CORS SETTINGS
    # =========================
    CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ]


    # =========================
    # INTERNAL SETTINGS (AUTO)
    # =========================
    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"   # ✅ IMPORTANT FIX (STOPS YOUR ERROR)


# =====================================================
# CACHE SETTINGS INSTANCE
# =====================================================

@lru_cache()
def get_settings():
    return Settings()


settings = get_settings()