# 변수와 자료형 확인하기

service_name = "마켓브리프"
version = 2
price = 9900.0
is_open = True

print("서비스:", service_name)
print("버전:", version)
print("가격:", price)
print("운영 여부:", is_open)

print("-" * 30)
print("service_name 의 자료형:", type(service_name).__name__)
print("version 의 자료형:", type(version).__name__)
print("price 의 자료형:", type(price).__name__)
print("is_open 의 자료형:", type(is_open).__name__)
