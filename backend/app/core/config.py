from functools import lru_cache
from decimal import Decimal
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    APP_NAME: str = "Boos Automated Trading Platform"
    APP_ENV: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str = "change-this-to-a-very-long-random-secret-key-at-least-32-chars"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://boos:boos_secret@localhost:5432/boos_db"

    # Business rules (from specification)
    INITIAL_BALANCE: Decimal = Decimal("100")
    COMMISSION_RATE: Decimal = Decimal("0.10")      # 10% of net profit
    SAFETY_MARGIN: Decimal = Decimal("0.03")        # 3%
    PRICE_POLL_INTERVAL: int = 4                    # seconds (3-5 recommended)

    # Admin
    ADMIN_EMAIL: str = "admin@example.com"
    ADMIN_PASSWORD: str = "12345678"

    # Email
    EMAIL_PROVIDER: str = "console"  # console | resend | smtp
    RESEND_API_KEY: str | None = None
    SMTP_HOST: str | None = None
    SMTP_PORT: int = 587
    SMTP_USER: str | None = None
    SMTP_PASSWORD: str | None = None
    EMAIL_FROM: str = "noreply@boos.example.com"

    # Price feeds
    CCXT_EXCHANGE: str = "binance"
    GOLDAPI_KEY: str | None = None
    METALS_API_KEY: str | None = None

    # Password policy
    PASSWORD_LENGTH: int = 8  # exactly 8 numeric digits


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
