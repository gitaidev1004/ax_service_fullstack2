# 클래스와 객체


class Member:
    """회원 한 명을 표현하는 클래스."""

    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.is_active = True

    def deactivate(self):
        """회원을 비활성 상태로 바꾼다."""
        self.is_active = False

    def describe(self):
        """회원 정보를 한 줄 문자열로 돌려준다."""
        state = "활성" if self.is_active else "비활성"
        return f"[{self.member_id}] {self.name} <{self.email}> {state}"


if __name__ == "__main__":
    first = Member(1, "홍길동", "hong@example.com")
    second = Member(2, "김영희", "kim@example.com")

    print(first.describe())
    print(second.describe())

    second.deactivate()
    print("탈퇴 처리 후:", second.describe())
