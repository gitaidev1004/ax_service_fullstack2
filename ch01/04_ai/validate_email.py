# AI가 생성한 코드를 검증하고 보완한 예제

import re

PATTERN = r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$"


def is_valid_email(value: str) -> bool:
    """이메일 형식이면 True, 아니면 False 를 돌려준다."""
    if not value:
        return False
    return re.match(PATTERN, value.strip()) is not None


CASES = [
    ("hong@example.com", True),
    ("kim.y@sub.example.co.kr", True),
    ("  space@example.com  ", True),
    ("", False),
    ("   ", False),
    ("no-at-sign.com", False),
    ("two@@example.com", False),
    ("missing@dot", False),
]

if __name__ == "__main__":
    passed = 0
    for value, expected in CASES:
        actual = is_valid_email(value)
        mark = "O" if actual == expected else "X"
        if actual == expected:
            passed = passed + 1
        print(f"[{mark}] {value!r:<28} 기대 {expected!s:<5} 결과 {actual}")
    print("-" * 56)
    print(f"{passed} / {len(CASES)} 통과")
