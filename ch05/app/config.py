"""환경 설정을 한곳에서 읽는다."""

import os

from dotenv import load_dotenv

load_dotenv()

APP_NAME: str = os.getenv("APP_NAME", "MarketBrief API")
DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
PAGE_SIZE: int = int(os.getenv("PAGE_SIZE", "20"))
DATABASE_URL: str = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:postgres@localhost:5432/marketbrief",
)
