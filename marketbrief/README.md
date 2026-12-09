# MarketBrief 백엔드

장바구니 물가를 모아 요약해 주는 서비스의 API 서버입니다.
FastAPI와 PostgreSQL로 만들었습니다.

## 필요한 것

- Python 3.13 이상
- PostgreSQL 16 이상

## 설치

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

.env 파일을 열어 DATABASE_URL의 비밀번호를 본인 것으로 바꾸세요.

## 데이터베이스 준비

```
psql -U postgres -c "CREATE DATABASE marketbrief;"
alembic upgrade head
```

## 실행

```
uvicorn app.main:app --reload
```

브라우저에서 http://127.0.0.1:8000/docs 를 엽니다.

## 테스트

```
psql -U postgres -c "CREATE DATABASE marketbrief_test;"
pytest -v
```

## 폴더 설명

| 폴더 | 내용 |
|------|------|
| app/ | 애플리케이션 코드 |
| app/routers/ | 경로별 라우터 |
| alembic/ | 데이터베이스 변경 기록 |
| tests/ | 자동 테스트 |
