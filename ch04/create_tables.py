"""모델에 맞춰 표를 생성한다."""

from app.database import Base, engine
from app.models import Item, Member, Watchlist  # noqa: F401

Base.metadata.create_all(bind=engine)
print("표 생성 완료")
for name in Base.metadata.tables:
    print(" -", name)
