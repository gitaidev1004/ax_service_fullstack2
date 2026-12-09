# 예외 처리


def to_int(text):
    """문자열을 정수로 바꾼다. 실패하면 None 을 돌려준다."""
    try:
        value = int(text)
    except ValueError:
        print(f"  숫자로 바꿀 수 없습니다: {text!r}")
        return None
    else:
        print(f"  변환 성공: {value}")
        return value
    finally:
        print("  변환 시도를 마쳤습니다.")


def divide(a, b):
    """나눗셈. 0으로 나누면 안내 문구를 돌려준다."""
    try:
        return a / b
    except ZeroDivisionError:
        return "0으로 나눌 수 없습니다"


if __name__ == "__main__":
    print("to_int('100')")
    to_int("100")

    print("to_int('백')")
    to_int("백")

    print("divide(10, 2) =", divide(10, 2))
    print("divide(10, 0) =", divide(10, 0))
