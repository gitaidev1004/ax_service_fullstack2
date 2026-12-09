from pydantic import BaseModel, Field


class ItemIn(BaseModel):
    """품목 등록 요청의 본문 모양."""

    name: str = Field(min_length=1, max_length=50, description="품목 이름")
    price: int = Field(ge=0, description="가격(원). 0 이상")


class ItemOut(BaseModel):
    """품목 응답의 모양."""

    id: int
    name: str
    price: int
    is_active: bool
