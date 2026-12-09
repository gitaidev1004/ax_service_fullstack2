# 함수 정의와 호출


def add(a, b):
    """두 수를 더해 돌려준다."""
    return a + b


def make_label(name, count=0):
    """이름과 건수를 하나의 문구로 만든다."""
    return f"{name} ({count}건)"


def summarize(*numbers):
    """전달된 모든 숫자의 합계와 평균을 돌려준다."""
    if not numbers:
        return 0, 0
    total = sum(numbers)
    return total, total / len(numbers)


if __name__ == "__main__":
    print("add(3, 5) =", add(3, 5))
    print(make_label("생수 2L", 3))
    print(make_label("컵라면"))

    total, average = summarize(10, 20, 30, 40)
    print("합계:", total, "평균:", average)
