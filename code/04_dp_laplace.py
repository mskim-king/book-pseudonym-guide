"""04-8. 차분 프라이버시 맛보기 — 개수(count)에 라플라스 잡음 더하기 (가상 데이터, 표준 라이브러리만)"""
import random
from sample_people import PEOPLE

random.seed(42)
SENSITIVITY = 1   # 한 사람이 빠지거나 더해지면 개수는 최대 1 바뀜


def laplace(b):
    # 라플라스 분포 = 지수분포 두 개의 차이
    return random.expovariate(1 / b) - random.expovariate(1 / b)


true_count = sum(1 for p in PEOPLE if p["진단"] == "고혈압")
print(f"실제 개수(고혈압): {true_count}명")
for eps in (1.0, 0.1):
    b = SENSITIVITY / eps                       # 잡음 크기 b = Δf ÷ ε
    once = true_count + laplace(b)
    errs = [abs(laplace(b)) for _ in range(10000)]
    print(f"ε={eps:<4} → b={b:>4.1f}, 공개값 예 {once:5.1f}명, 평균 오차 약 {sum(errs) / len(errs):.1f}명")
