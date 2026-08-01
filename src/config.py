"""Application configuration settings."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables or defaults."""

    APP_TITLE: str = "Smart Expense Tracker API"
    APP_DESCRIPTION: str = "A REST API to manage personal expenses with category tracking and totals."
    APP_VERSION: str = "1.0.0"
    STORAGE_FILE_PATH: str = "data/expenses.json"
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    model_config = {"env_prefix": "EXPENSE_TRACKER_"}


settings = Settings()
