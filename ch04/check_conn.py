"""데이터베이스 연결 확인."""

from sqlalchemy import text

from app.database import engine

with engine.connect() as conn:
    version = conn.execute(text("SELECT version()")).scalar()
    print("접속 성공")
    print(version.split(",")[0])
