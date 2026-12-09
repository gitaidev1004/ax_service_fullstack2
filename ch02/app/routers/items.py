from fastapi import APIRouter, HTTPException, status

from app import data
from app.schemas import ItemIn, ItemOut

router = APIRouter(prefix="/items", tags=["품목"])


@router.get("", summary="품목 목록 조회")
def read_items(keyword: str = "", limit: int = 10):
    """품목 목록을 돌려준다. keyword 가 있으면 이름으로 거른다."""
    result = data.get_all()
    if keyword:
        result = [one for one in result if keyword in one["name"]]
    return {"count": len(result), "items": result[:limit]}


@router.get("/{item_id}", response_model=ItemOut, summary="품목 상세 조회")
def read_item(item_id: int):
    """번호로 품목 하나를 돌려준다."""
    found = data.get_one(item_id)
    if found is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="품목을 찾을 수 없습니다",
        )
    return found


@router.post(
    "",
    response_model=ItemOut,
    status_code=status.HTTP_201_CREATED,
    summary="품목 등록",
)
def create_item(payload: ItemIn):
    """새 품목을 등록하고 등록된 자료를 돌려준다."""
    return data.add(payload.name, payload.price)


@router.delete(
    "/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="품목 삭제",
)
def delete_item(item_id: int):
    """번호로 품목을 삭제한다."""
    if not data.remove(item_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="품목을 찾을 수 없습니다",
        )
    return None
