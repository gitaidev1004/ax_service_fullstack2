"""모든 테스트가 함께 쓰는 준비 코드."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.deps import get_db
from app.main import app

TEST_URL = "postgresql+psycopg2://postgres:mypassword@localhost:5432/marketbrief_test"

engine = create_engine(TEST_URL)
TestSession = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


@pytest.fixture(autouse=True)
def clean_database():
    """각 테스트 전에 표를 비우고 다시 만든다."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


@pytest.fixture
def client():
    """테스트용 세션을 쓰는 클라이언트."""

    def override_get_db():
        db = TestSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
