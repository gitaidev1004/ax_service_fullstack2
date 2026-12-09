# 조건문과 반복문

scores = [95, 82, 71, 64, 100]


def to_grade(score):
    """점수를 등급 문자로 바꾼다."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "D"


total = 0
for score in scores:
    grade = to_grade(score)
    total = total + score
    print(f"{score:>3}점 -> {grade}등급")

print("-" * 20)
print("합계:", total)
print("평균:", total / len(scores))

passed = [s for s in scores if s >= 80]
print("80점 이상:", passed)
