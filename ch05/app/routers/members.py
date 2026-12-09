"""회원 관련 경로."""

from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app import crud_member as crud
from app.deps import DbSession
from app.models import Member
from app.schemas import MemberCreate, MemberOut

router = APIRouter(prefix="/members", tags=["members"])


@router.post("", response_model=MemberOut, status_code=201)
def signup(payload: MemberCreate, db: DbSession) -> Member:
    if crud.get_member_by_email(db, payload.email) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="이미 가입된 이메일입니다",
        )
    member = Member(email=payload.email, name=payload.name)
    db.add(member)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="이미 가입된 이메일입니다")
    db.refresh(member)
    return member
