"""공통 의존성."""

from collections.abc import Generator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """요청 하나마다 세션을 열고, 끝나면 반드시 닫는다."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 경로 함수에서 짧게 쓰기 위한 별칭
DbSession = Annotated[Session, Depends(get_db)]
