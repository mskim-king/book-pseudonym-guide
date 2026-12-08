"""08-4. 합성데이터 점검 — 두 가지 생성 방식의 유용성(관계 보존)과 안전성(가장 가까운 원본과의 거리)을 비교 (가상 데이터, 표준 라이브러리만 사용)"""
import random
from collections import Counter
from sample_people import PEOPLE

COLS = ["연령대", "성별", "지역", "직업", "진단"]

def to_row(p):  # 원본을 먼저 가명처리(범주화)한 형태로 바꿉니다
    age = 2026 - int(p["생년월일"][:4])
    return {"연령대": f"{age // 10 * 10}대", "성별": p["성별"], "지역": p["우편번호"][:3],
            "직업": p["직업"], "진단": p["진단"]}

ORIGINAL = [to_row(p) for p in PEOPLE]
random.seed(7)
N = 20

# 방식 A: 항목마다 따로 뽑기 (항목 사이 관계를 버림)
gen_a = [{c: random.choice(ORIGINAL)[c] for c in COLS} for _ in range(N)]

# 방식 B: 원본 행을 복사한 뒤 성별 또는 지역 한 항목만 바꾸기 (직업·진단 관계는 남지만 원본과 너무 가까움)
gen_b = []
for _ in range(N):
    row = dict(random.choice(ORIGINAL))
    c = random.choice(["성별", "지역"])
    row[c] = random.choice(ORIGINAL)[c]
    gen_b.append(row)

def dcr(s):  # 가장 가까운 원본 레코드까지의 거리 = 서로 다른 항목 수의 최솟값
    return min(sum(s[c] != r[c] for c in COLS) for r in ORIGINAL)

def related(rows):  # 유용성 예: '교사'인 행 중 진단이 천식·비염인 비율 (원본에서는 100%)
    t = [r for r in rows if r["직업"] == "교사"]
    return sum(r["진단"] in ("천식", "비염") for r in t) / len(t) if t else 0

rare = {"연령대": "60대", "직업": "의사", "진단": "희귀질환A"}  # 원본에 한 명뿐인 조합
for name, rows in [("A 항목별 독립 추출", gen_a), ("B 원본 행 변형", gen_b)]:
    d = Counter(dcr(s) for s in rows)
    rare_hits = sum(all(s[k] == v for k, v in rare.items()) for s in rows)
    print(f"[{name}]")
    print(f"  거리 분포(DCR): {dict(sorted(d.items()))}  ← 0은 원본과 완전히 같은 레코드")
    print(f"  원본에 한 명뿐인 '60대·의사·희귀질환A' 재현: {rare_hits}건")
    print(f"  교사의 천식·비염 비율: {related(rows):.0%} (원본 100%)")
