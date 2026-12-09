"""품목 관련 경로."""

from fastapi import APIRouter

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/ping")
def ping() -> dict[str, str]:
    return {"router": "items"}
