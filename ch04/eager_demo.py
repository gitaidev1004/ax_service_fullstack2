"""관계를 미리 불러와 질의 수를 줄인다."""

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.database import SessionLocal
from app.models import Member, Watchlist

db = SessionLocal()

stmt = (
    select(Member)
    .options(selectinload(Member.watchlists).selectinload(Watchlist.item))
    .order_by(Member.id)
)
for m in db.scalars(stmt).all():
    names = [w.item.name for w in m.watchlists]
    print(f"{m.name}: {len(names)}건 {names}")

db.close()
