"""ORM으로 수정과 삭제를 수행한다."""

from sqlalchemy import func, select

from app.database import SessionLocal
from app.models import Item, Member

db = SessionLocal()

# Update - 객체를 가져와 속성을 바꾼다
item = db.scalar(select(Item).where(Item.name == "컵라면"))
if item:
    item.price = 1050
    db.commit()
    print("수정 후:", item.name, item.price)

# Update - 논리 삭제
member = db.scalar(select(Member).where(Member.name == "이수진"))
if member:
    member.is_active = False
    db.commit()
    print("비활성 처리:", member.name, member.is_active)

# Delete - 실제 삭제
if member:
    db.delete(member)
    db.commit()
    remain = db.scalar(select(func.count()).select_from(Member))
    print("남은 회원 수:", remain)

db.close()
