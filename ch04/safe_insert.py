"""무결성 오류를 안전하게 처리한다."""

from sqlalchemy.exc import IntegrityError

from app.database import SessionLocal
from app.models import Watchlist

db = SessionLocal()
try:
    db.add(Watchlist(member_id=99, item_id=1))
    db.commit()
    print("추가 성공")
except IntegrityError as exc:
    db.rollback()
    print("추가 실패: 존재하지 않는 회원입니다")
    print("원인:", type(exc.orig).__name__)
finally:
    db.close()
