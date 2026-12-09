# AX 서비스 풀스택 빌더 — VOL.2 소스 코드

교재 "VOL.2 Python 백엔드 개발 & 데이터 아키텍처" 본문에 실린
모든 코드 파일을 교재와 동일한 경로로 담았습니다.

## 실행 환경
- Windows 10 / Windows 11 (64비트)
- Python 3.13.x
- PostgreSQL 16 이상
- Visual Studio Code (Python 확장 설치)

## 장별 준비
각 장 폴더에서 가상 환경을 만들고 패키지를 설치합니다.

```
d:
cd ax_vol2\ch05
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 데이터베이스 준비 (3장 이후)
```
psql -U postgres -c "CREATE DATABASE marketbrief;"
psql -U postgres -d marketbrief -f ch03/sql/schema.sql
```

4장 이후에는 .env 파일을 만들어 접속 주소를 적습니다.
```
DATABASE_URL=postgresql+psycopg2://postgres:비밀번호@localhost:5432/marketbrief
```

## 실행 방법
```
(.venv) D:\ax_vol2\ch01> python 01_basic/variables.py
(.venv) D:\ax_vol2\ch02> uvicorn app.main:app --reload
(.venv) D:\ax_vol2\ch04> python crud_demo.py
(.venv) D:\ax_vol2\ch05> uvicorn app.main:app --reload
(.venv) D:\ax_vol2\ch05> pytest -v
(.venv) D:\marketbrief>     uvicorn app.main:app --reload
```

서버를 실행한 뒤 브라우저에서 http://127.0.0.1:8000/docs 를 엽니다.

## 폴더 구성
| 경로 | 내용 | 교재 위치 |
|------|------|-----------|
| ch01/ | Python 기초·중급 문법 실습 | 1장 |
| ch02/ | FastAPI 입문, Pydantic 스키마 | 2장 |
| ch03/ | 데이터 모델링 SQL과 설계 문서 | 3장 |
| ch04/ | SQLAlchemy 모델, Alembic 마이그레이션 | 4장 |
| ch05/ | 계층 구조, CRUD, 예외 처리, 테스트 | 5장 |
| marketbrief/ | 6장 통합 프로젝트 | 6장 |
| templates/ | 같은 경로로 두 번 이상 등장한 파일의 다른 판본 | 전권 |

## 주의
- 코드는 모두 가상 환경을 활성화한 상태에서 실행하세요.
- .env 파일에는 비밀번호가 들어가므로 저장소에 올리지 마세요.
- 3장 이후의 코드는 PostgreSQL 서버가 켜져 있어야 동작합니다.
- 일부 파일은 교재에서 일부만 보여 준 발췌본입니다. 전체 구조는 본문을 참고하세요.
