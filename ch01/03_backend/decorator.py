# 데코레이터와 컨텍스트 관리자

import time
from contextlib import contextmanager


def log_call(func):
    """함수 호출 전후로 안내 문구를 출력하는 데코레이터."""
    def wrapper(*args, **kwargs):
        print(f"[시작] {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[종료] {func.__name__}")
        return result
    return wrapper


@log_call
def create_member(name):
    """회원을 만든다고 가정한 함수."""
    return {"name": name}


@contextmanager
def step(title):
    """작업 구간의 시작과 끝을 알려 주는 컨텍스트 관리자."""
    print(f"--- {title} 시작 ---")
    try:
        yield
    finally:
        print(f"--- {title} 종료 ---")


if __name__ == "__main__":
    member = create_member("홍길동")
    print("결과:", member)

    with step("데이터 정리"):
        print("정리 작업 수행 중")
