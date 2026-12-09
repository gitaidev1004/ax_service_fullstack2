from fastapi import HTTPException, Query, status


def pagination(
    page: int = Query(default=1, ge=1, description="페이지 번호"),
    size: int = Query(default=10, ge=1, le=100, description="한 쪽당 개수"),
):
    """목록 조회에서 공통으로 쓰는 쪽 나누기 값."""
    return {"page": page, "size": size, "offset": (page - 1) * size}


def require_admin(x_role: str = ""):
    """관리자 권한이 필요한 주소에서 사용한다."""
    if x_role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="관리자만 사용할 수 있습니다",
        )
    return True
