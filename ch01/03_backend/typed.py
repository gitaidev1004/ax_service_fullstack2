# 타입 힌트

from typing import Optional


def make_label(name: str, count: int) -> str:
    """회원 이름과 건수를 라벨로 만든다."""
    return f"{name} ({count}건)"


def find_email(members: list[dict], member_id: int) -> Optional[str]:
    """회원 번호로 이메일을 찾는다. 없으면 None 을 돌려준다."""
    for one in members:
        if one["id"] == member_id:
            return one["email"]
    return None


if __name__ == "__main__":
    print(make_label("홍길동", 3))

    members = [
        {"id": 1, "email": "hong@example.com"},
        {"id": 2, "email": "kim@example.com"},
    ]
    print("1번 회원:", find_email(members, 1))
    print("9번 회원:", find_email(members, 9))
