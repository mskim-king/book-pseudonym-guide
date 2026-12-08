"""08-1. LLM에 넣기 전 프롬프트 점검 — 규칙(정규식)으로 눈에 띄는 식별자를 찾아 가리기 (가상 데이터, 표준 라이브러리만 사용)"""
import re

# 모두 가상의 값입니다. 실제 사람·번호가 아닙니다.
PROMPT = (
    "다음 상담 기록을 3줄로 요약해 줘.\n"
    "고객 김하늘(900101-2345678)은 010-1234-5678로 전화해 "
    "카드 대금 연체를 문의했다. 회신은 sky.kim@example.com 으로 요청. "
    "고객번호 C-20931, 서울 마포구 거주, 42세."
)

RULES = [  # (이름, 패턴, 바꿀 표시)
    ("주민등록번호 형식", r"\d{6}-[1-4]\d{6}", "[주민번호]"),
    ("휴대전화 번호", r"01[016789]-\d{3,4}-\d{4}", "[전화]"),
    ("이메일", r"[\w.+-]+@[\w-]+\.[\w.]+", "[이메일]"),
    ("고객번호", r"C-\d{5}", "[고객번호]"),
]

masked = PROMPT
for name, pattern, label in RULES:
    found = re.findall(pattern, masked)
    if found:
        print(f"- {name}: {len(found)}건 발견 → {label}")
    masked = re.sub(pattern, label, masked)

print("\n[가린 뒤 프롬프트]")
print(masked)
print("\n규칙으로 못 찾은 것: 이름(김하늘), 지역(마포구)+나이(42세) 조합 → 사람이 다시 확인")
