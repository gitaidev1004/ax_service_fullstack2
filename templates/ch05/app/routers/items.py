"""품목 관련 경로."""

from fastapi import APIRouter, HTTPException, Query, status

from app import crud
from app.config import PAGE_SIZE
from app.deps import DbSession
from app.schemas import ItemCreate, ItemOut, ItemPage, ItemUpdate

router = APIRouter(prefix="/items", tags=["items"])


@router.get("", response_model=ItemPage, summary="품목 목록")
def read_items(
    db: DbSession,
    skip: int = Query(default=0, ge=0, description="건너뛸 개수"),
    limit: int = Query(default=PAGE_SIZE, ge=1, le=100),
    keyword: str | None = Query(default=None, max_length=50),
) -> ItemPage:
    items = crud.list_items(db, skip=skip, limit=limit, keyword=keyword)
    total = crud.count_items(db, keyword=keyword)
    return ItemPage(total=total, skip=skip, limit=limit, items=items)


@router.get("/{item_id}", response_model=ItemOut, summary="품목 한 건")
def read_item(item_id: int, db: DbSession) -> ItemOut:
    item = crud.get_item(db, item_id)
    if item is None or not item.is_active:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="품목을 찾을 수 없습니다",
        )
    return item
