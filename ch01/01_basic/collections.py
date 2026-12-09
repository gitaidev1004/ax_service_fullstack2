# 리스트와 딕셔너리 다루기

items = ["생수 2L", "컵라면", "즉석밥"]
print("관심 품목:", items)
print("개수:", len(items))
print("첫 번째:", items[0])

items.append("우유")
print("추가 후:", items)

print("-" * 36)

member = {
    "id": 1,
    "name": "홍길동",
    "email": "hong@example.com",
    "is_active": True,
}
print("회원 이름:", member["name"])
print("가입 여부:", member.get("is_active"))
print("없는 항목:", member.get("phone", "미등록"))

print("-" * 36)

for key, value in member.items():
    print(f"{key:<10} {value}")
