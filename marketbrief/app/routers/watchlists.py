"""관심 목록 경로."""

from fastapi import APIRouter, HTTPException, status

from app import crud, crud_member
from app.deps import DbSession
from app.schemas import WatchlistCreate, WatchlistOut

router = APIRouter(prefix="/watchlists", tags=["watchlists"])


@router.post("", response_model=WatchlistOut, status_code=201, summary="관심 등록")
def add_watchlist(payload: WatchlistCreate, db: DbSession) -> WatchlistOut:
    member = crud_member.get_member(db, payload.member_id)
    if member is None:
        raise HTTPException(status_code=404, detail="회원을 찾을 수 없습니다")

    item = crud.get_item(db, payload.item_id)
    if item is None or not item.is_active:
        raise HTTPException(status_code=404, detail="품목을 찾을 수 없습니다")

    created = crud_member.add_watchlist(db, member, item)
    if created is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="이미 등록한 품목입니다",
        )
    return created


@router.delete("/{watchlist_id}", status_code=204, summary="관심 해제")
def remove_watchlist(watchlist_id: int, db: DbSession) -> None:
    w = crud_member.get_watchlist(db, watchlist_id)
    if w is None:
        raise HTTPException(status_code=404, detail="등록 내역을 찾을 수 없습니다")
    crud_member.delete_watchlist(db, w)
