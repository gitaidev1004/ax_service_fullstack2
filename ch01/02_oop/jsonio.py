# 파일과 JSON 데이터 처리

import json
import os

DATA_FILE = "members.json"

members = [
    {"id": 1, "name": "홍길동", "email": "hong@example.com"},
    {"id": 2, "name": "김영희", "email": "kim@example.com"},
]


def save(path, data):
    """데이터를 JSON 파일로 저장한다."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"저장 완료: {path} ({os.path.getsize(path)} 바이트)")


def load(path):
    """JSON 파일을 읽어 파이썬 자료로 돌려준다."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    save(DATA_FILE, members)

    loaded = load(DATA_FILE)
    print("읽어 온 건수:", len(loaded))
    for one in loaded:
        print(f"  {one['id']} {one['name']} {one['email']}")
