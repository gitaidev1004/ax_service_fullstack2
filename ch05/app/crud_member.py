"""회원과 관심 목록 관련 함수."""

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Item, Member, Watchlist


def get_member(db: Session, member_id: int) -> Member | None:
    return db.scalar(select(Member).where(Member.id == member_id))


def get_member_by_email(db: Session, email: str) -> Member | None:
    return db.scalar(select(Member).where(Member.email == email))


def list_members_with_watchlists(db: Session) -> list[Member]:
    """관심 목록까지 한 번에 불러온다."""
    stmt = (
        select(Member)
        .options(selectinload(Member.watchlists).selectinload(Watchlist.item))
        .where(Member.is_active.is_(True))
        .order_by(Member.id)
    )
    return list(db.scalars(stmt))
