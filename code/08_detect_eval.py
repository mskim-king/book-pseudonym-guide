"""08-2. 식별자 탐지 결과 평가하기 — 간단한 규칙·사전 탐지기의 정밀도·재현율 계산 (가상 데이터, 표준 라이브러리만 사용)"""
import re

# 모두 가상의 문장입니다. GOLD는 사람이 표시한 정답(개인을 알아볼 수 있는 정보)입니다.
DATA = [
    ("김하늘 고객이 마포구 지점에서 42세라고 말했다.", {("이름", "김하늘"), ("지역", "마포구"), ("나이", "42세")}),
    ("정수기 고객 문의가 오늘만 12건이다.", set()),
    ("환자 박서준 님은 수원시에서 왔다.", {("이름", "박서준"), ("지역", "수원시")}),
    ("어제 온 민준이는 해운대구에 산다고 했다.", {("이름", "민준"), ("지역", "해운대구")}),
    ("상담원 이도윤 씨가 37세 남성 고객을 응대했다.", {("이름", "이도윤"), ("나이", "37세")}),
    ("강남구청 앞 매장 매출이 늘었다.", set()),  # 매장 위치는 개인정보가 아님
]

SURNAMES = "김이박최정강조윤장임한오서신권황안송류홍"
NAME = re.compile(rf"[{SURNAMES}][가-힣]{{1,2}}(?=\s?(?:씨|님|고객|환자))")  # 성씨 + 호칭
REGIONS = ["마포구", "수원시", "해운대구", "강남구"]  # 지역 사전
AGE = re.compile(r"\d{1,3}세")

def detect(text):
    found = {("이름", m.group()) for m in NAME.finditer(text)}
    found |= {("지역", r) for r in REGIONS if r in text}
    found |= {("나이", m.group()) for m in AGE.finditer(text)}
    return found

tp = fp = fn = 0
for text, gold in DATA:
    pred = detect(text)
    tp += len(pred & gold)
    for x in sorted(pred - gold):
        fp += 1; print(f"오탐(FP) {x} ← {text}")
    for x in sorted(gold - pred):
        fn += 1; print(f"미탐(FN) {x} ← {text}")

precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)
print(f"\nTP={tp}, FP={fp}, FN={fn}")
print(f"정밀도 = {tp}/({tp}+{fp}) = {precision:.3f}")
print(f"재현율 = {tp}/({tp}+{fn}) = {recall:.3f}")
print(f"F1 = {f1:.3f}")
