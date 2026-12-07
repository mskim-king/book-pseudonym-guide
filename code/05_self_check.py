"""03-3. 가명처리 후 자체 검수 — 혼자인 사람과 튀는 값 찾기 (가상 데이터, 표준 라이브러리만 사용)"""
from collections import Counter
from sample_people import PEOPLE


def process(p):
    """1차 가명처리: 이름·휴대폰 삭제, 생년월일→연령대, 우편번호 앞 3자리"""
    age = 2026 - int(p["생년월일"][:4])
    return {"연령대": f"{age // 10 * 10}대", "성별": p["성별"], "지역": p["우편번호"][:3] + "**",
            "직업": p["직업"], "진단": p["진단"]}


def check(rows, quasi, title):
    """준식별자 조합별 인원을 세어 최소 그룹 크기(k)와 혼자인 조합을 보여 준다"""
    groups = Counter(tuple(r[q] for q in quasi) for r in rows)
    alone = [k for k, n in groups.items() if n == 1]
    print(f"[{title}] 준식별자 {quasi} → 최소 그룹 크기 k={min(groups.values())}, 혼자인 조합 {len(alone)}개")
    for k in alone:
        print("   혼자:", dict(zip(quasi, k)))
    return alone


rows = [process(p) for p in PEOPLE]
check(rows, ["연령대", "성별", "지역", "직업"], "1차 처리")
print("   한 명뿐인 진단:", [d for d, n in Counter(r["진단"] for r in rows).items() if n == 1])

# 검수 반영 ①: 목적(연령대·지역별 구매 통계)에 필요 없는 직업·진단·성별을 뺀다
quasi = ["연령대", "지역"]
alone = check(rows, quasi, "2차 처리")

# 검수 반영 ②: 그래도 혼자인 행은 삭제하고, 삭제 사실을 처리 내역에 기록한다
kept = [r for r in rows if tuple(r[q] for q in quasi) not in alone]
print(f"   행 삭제 {len(rows) - len(kept)}건 (처리 내역에 기록)")
check(kept, quasi, "3차 처리")
