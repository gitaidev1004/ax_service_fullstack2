# Iterator 와 Generator


def read_lines(lines):
    """목록을 하나씩 꺼내 주는 제너레이터."""
    for line in lines:
        yield line.strip()


def numbers_under(limit):
    """0부터 limit 전까지의 짝수를 하나씩 만들어 낸다."""
    value = 0
    while value < limit:
        if value % 2 == 0:
            yield value
        value = value + 1


if __name__ == "__main__":
    rows = ["  생수 2L  ", "컵라면", "  즉석밥"]
    for text in read_lines(rows):
        print(f"[{text}]")

    print("10 미만 짝수:", list(numbers_under(10)))

    gen = numbers_under(6)
    print("하나씩 꺼내기:", next(gen), next(gen), next(gen))
