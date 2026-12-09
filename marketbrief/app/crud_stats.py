"""통계 조회 함수."""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Item, Member, Watchlist


def get_summary(db: Session) -> dict[str, float]:
    """한 번의 조회로 여러 통계를 얻는다."""
    member_count = db.scalar(
        select(func.count())
        .select_from(Member)
        .where(Member.is_active.is_(True))
    ) or 0

    row = db.execute(
        select(
            func.count(Item.id),
            func.coalesce(func.avg(Item.price), 0),
            func.coalesce(func.max(Item.price), 0),
            func.coalesce(func.min(Item.price), 0),
        ).where(Item.is_active.is_(True))
    ).one()

    watchlist_count = db.scalar(select(func.count()).select_from(Watchlist)) or 0

    return {
        "member_count": member_count,
        "item_count": row[0],
        "watchlist_count": watchlist_count,
        "avg_price": round(float(row[1]), 1),
        "max_price": int(row[2]),
        "min_price": int(row[3]),
    }
