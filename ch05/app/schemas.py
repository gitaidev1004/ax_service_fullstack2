"""요청과 응답의 모양."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ItemCreate(BaseModel):
    """품목 등록 요청."""

    name: str = Field(min_length=1, max_length=100, description="품목 이름")
    price: int = Field(ge=0, le=100_000_000, description="가격(원)")


class ItemUpdate(BaseModel):
    """품목 수정 요청. 보낸 항목만 바뀐다."""

    name: str | None = Field(default=None, min_length=1, max_length=100)
    price: int | None = Field(default=None, ge=0, le=100_000_000)


class ItemOut(BaseModel):
    """품목 응답."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    price: int
    is_active: bool


class ItemPage(BaseModel):
    """쪽 나누기 응답."""

    total: int
    skip: int
    limit: int
    items: list[ItemOut]


class MemberOut(BaseModel):
    """회원 응답. 이메일은 관리자에게만 보여야 하므로 뺀다."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    created_at: datetime
