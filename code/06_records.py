"""06-2·06-3. 가명정보 처리 기록 점검 — 빠진 항목과 기록 보관 기한 확인 (가상 데이터, 표준 라이브러리만 사용)"""
from datetime import date

# 시행령 제29조의5 제2항의 기록 항목(처리 기간은 따로 정한 경우에만)
REQUIRED = ["처리목적", "가명처리항목", "이용내역"]

RECORDS = [  # 모두 가상의 기록입니다
    {"ID": "PS-2026-01", "처리목적": "연령대·지역별 구매 통계작성", "가명처리항목": "고객번호, 생년월일, 우편번호",
     "이용내역": "분석팀 3명, 2026-08-01~10-31", "제3자제공": False, "제공받는자": "",
     "처리기간": "2026-11-15", "파기일": date(2026, 11, 20)},
    {"ID": "PS-2026-02", "처리목적": "수요 예측 모델 연구", "가명처리항목": "구매일, 품목, 금액",
     "이용내역": "", "제3자제공": True, "제공받는자": "",
     "처리기간": "", "파기일": None},
]


def add_years(d: date, years: int) -> date:
    try:
        return d.replace(year=d.year + years)
    except ValueError:            # 2월 29일 → 2월 28일
        return d.replace(year=d.year + years, day=28)


for r in RECORDS:
    missing = [k for k in REQUIRED if not r[k]]
    if r["제3자제공"] and not r["제공받는자"]:
        missing.append("제공받는자")
    print(f"[{r['ID']}] 빠진 항목: {missing if missing else '없음'}")
    if r["파기일"]:
        print(f"   파기일 {r['파기일']} → 기록은 최소 {add_years(r['파기일'], 3)}까지 보관 (파기한 날부터 3년 이상)")
    else:
        print(f"   아직 파기 전 · 처리기간: {r['처리기간'] or '따로 정하지 않음'}")
