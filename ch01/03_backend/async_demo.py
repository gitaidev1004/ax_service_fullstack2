# 비동기 프로그래밍 기초

import asyncio
import time


async def fetch(name, seconds):
    """외부 요청을 흉내 내는 비동기 함수."""
    print(f"  {name} 요청 시작")
    await asyncio.sleep(seconds)
    print(f"  {name} 응답 도착")
    return f"{name} 결과"


async def main():
    started = time.perf_counter()

    results = await asyncio.gather(
        fetch("가격 API", 1),
        fetch("리뷰 API", 1),
        fetch("재고 API", 1),
    )

    elapsed = time.perf_counter() - started
    print("받은 결과 수:", len(results))
    print(f"걸린 시간: 약 {elapsed:.1f}초")


if __name__ == "__main__":
    asyncio.run(main())
