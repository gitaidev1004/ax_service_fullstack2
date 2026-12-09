"""관계를 이용해 자료를 추가하고 조회한다."""

from sqlalchemy import select

from app.database import SessionLocal
from app.models import Item, Member, Watchlist

db = SessionLocal()

member = db.scalar(select(Member).where(Member.name == "박철수"))
item = db.scalar(select(Item).where(Item.name == "즉석밥"))

# 관계 목록에 추가하면 외래키가 자동으로 채워진다
member.watchlists.append(Watchlist(item=item))
db.commit()

print(f"{member.name}의 관심 품목 수: {len(member.watchlists)}")
for w in member.watchlists:
    print(" -", w.item.name, w.item.price)

db.close()
