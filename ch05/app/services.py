"""여러 작업을 하나의 트랜잭션으로 묶는 함수."""

from sqlalchemy.orm import Session

from app.models import Member, Watchlist


def signup_with_watchlist(
    db: Session, email: str, name: str, item_ids: list[int]
) -> Member:
    """회원 가입과 초기 관심 목록을 한 번에 처리한다."""
    member = Member(email=email, name=name)
    db.add(member)
    db.flush()          # id를 받되 아직 확정하지 않는다

    for item_id in item_ids:
        db.add(Watchlist(member_id=member.id, item_id=item_id))

    db.commit()         # 여기서 전부 확정된다
    db.refresh(member)
    return member
