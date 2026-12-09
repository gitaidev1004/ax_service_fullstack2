"""통계 경로."""

from fastapi import APIRouter

from app import crud_stats
from app.deps import DbSession
from app.schemas import StatsSummary, TopItem

router = APIRouter(prefix="/stats", tags=["stats"])


@router.get("/summary", response_model=StatsSummary, summary="전체 요약")
def read_summary(db: DbSession) -> StatsSummary:
    return StatsSummary(**crud_stats.get_summary(db))
