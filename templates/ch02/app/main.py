from fastapi import FastAPI

from app.routers import items

app = FastAPI(title="마켓브리프 API", version="0.1.0")

app.include_router(items.router)


@app.get("/", summary="서버 상태 확인", tags=["기본"])
def read_root():
    """서버가 정상 동작하는지 확인한다."""
    return {"message": "마켓브리프 API 입니다"}
