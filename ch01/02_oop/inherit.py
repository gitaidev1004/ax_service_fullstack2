# 상속과 다형성

from member import Member


class AdminMember(Member):
    """관리자 권한을 가진 회원."""

    def __init__(self, member_id, name, email, department):
        super().__init__(member_id, name, email)
        self.department = department

    def describe(self):
        """부모의 설명에 소속을 덧붙인다."""
        base = super().describe()
        return f"{base} / 관리자 · {self.department}"


if __name__ == "__main__":
    members = [
        Member(1, "홍길동", "hong@example.com"),
        AdminMember(2, "김영희", "kim@example.com", "운영팀"),
    ]

    for one in members:
        print(one.describe())
