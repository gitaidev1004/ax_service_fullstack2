"""애플리케이션 진입점."""

from fastapi import FastAPI
from sqlalchemy import text

from app.config import APP_NAME, DEBUG
from app.deps import DbSession

app = FastAPI(title=APP_NAME, debug=DEBUG, version="1.0.0")


@app.get("/health")
def health(db: DbSession) -> dict[str, str]:
    """데이터베이스까지 살아 있는지 확인한다."""
    db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}
