"""ORM으로 CRUD를 수행한다."""

from sqlalchemy import select

from app.database import SessionLocal
from app.models import Item, Member

db = SessionLocal()

# Create
new_member = Member(email="lee@example.com", name="이수진")
db.add(new_member)
db.commit()
print("추가된 id:", new_member.id)

# Read - 전체
members = db.scalars(select(Member).order_by(Member.id)).all()
for m in members:
    print(m)

# Read - 조건
cheap = db.scalars(
    select(Item).where(Item.price < 1500).order_by(Item.price)
).all()
print("1500원 미만:", [i.name for i in cheap])

# Read - 한 건
one = db.scalar(select(Member).where(Member.email == "hong@example.com"))
print("찾은 회원:", one)

db.close()
