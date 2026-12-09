"""데이터베이스 조회와 변경 함수 모음."""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Item


def get_item(db: Session, item_id: int) -> Item | None:
    """번호로 한 건을 찾는다. 없으면 None."""
    return db.scalar(select(Item).where(Item.id == item_id))


def list_items(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    keyword: str | None = None,
) -> list[Item]:
    """활성 품목 목록을 가져온다."""
    stmt = select(Item).where(Item.is_active.is_(True))
    if keyword:
        stmt = stmt.where(Item.name.ilike(f"%{keyword}%"))
    stmt = stmt.order_by(Item.id).offset(skip).limit(limit)
    return list(db.scalars(stmt))


def count_items(db: Session, keyword: str | None = None) -> int:
    """조건에 맞는 전체 건수를 센다."""
    stmt = select(func.count()).select_from(Item).where(Item.is_active.is_(True))
    if keyword:
        stmt = stmt.where(Item.name.ilike(f"%{keyword}%"))
    return db.scalar(stmt) or 0
