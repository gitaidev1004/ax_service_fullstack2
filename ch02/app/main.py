from fastapi import FastAPI

app = FastAPI(title="마켓브리프 API", version="0.1.0")


@app.get("/")
def read_root():
    """서버가 살아 있는지 확인하는 주소."""
    return {"message": "마켓브리프 API 입니다"}
