"""crud 함수를 직접 실행해 본다."""

from app import crud
from app.database import SessionLocal

db = SessionLocal()

created = crud.create_item(db, name="두부 300g", price=1800)
print("등록:", created.id, created.name, created.price)

found = crud.get_item(db, created.id)
print("조회:", found)

crud.update_item(db, found, price=1900)
print("수정 후 가격:", found.price)

print("전체 건수:", crud.count_items(db))
print("검색 결과:", [i.name for i in crud.list_items(db, keyword="두부")])

crud.delete_item(db, found)
print("삭제 후 건수:", crud.count_items(db))
print("비활성 포함 조회:", crud.get_item(db, created.id).is_active)

db.close()
