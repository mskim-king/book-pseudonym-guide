"""08-3. 개인정보 항목 온톨로지 — 컬럼을 항목 유형으로 분류하고, 상위 유형의 처리 방법·근거를 물려받기 (가상 데이터, 표준 라이브러리만 사용)"""

# 1) 항목 유형 체계: 유형마다 상위 유형(is-a), 권장 처리(이 책 04장 정리), 근거를 둡니다.
ONTOLOGY = {
    "개인정보":     {"상위": None,       "처리": [],                          "근거": "법 제2조 제1호"},
    "식별자":       {"상위": "개인정보", "처리": ["삭제", "가명키로 대체"],     "근거": ""},
    "고유식별정보": {"상위": "식별자",   "처리": ["암호화 등 안전조치 확인"],   "근거": "법 제24조·시행령 제19조"},
    "준식별자":     {"상위": "개인정보", "처리": ["범주화", "k-익명성 확인"],   "근거": ""},
    "민감정보":     {"상위": "개인정보", "처리": ["목적에 필요한지 확인", "위험도 상향 검토"], "근거": "법 제23조·시행령 제18조"},
    "건강정보":     {"상위": "민감정보", "처리": [],                          "근거": ""},
    "기타 속성":    {"상위": "개인정보", "처리": ["튀는 값 상·하단 코딩"],      "근거": ""},
}

# 2) 컬럼 이름 → 유형 (같은 뜻의 다른 이름도 함께 등록)
SYNONYMS = {
    "고유식별정보": ["rrn", "주민번호", "passport_no"],
    "식별자":       ["cust_name", "성명", "phone", "email"],
    "준식별자":     ["birth_date", "zip", "gender", "job"],
    "건강정보":     ["diag_code", "진단코드"],
    "기타 속성":    ["purchase_amt"],
}
LOOKUP = {name: cls for cls, names in SYNONYMS.items() for name in names}

def path(cls):
    """유형에서 최상위까지 올라가는 경로 (예: 건강정보 → 민감정보 → 개인정보)"""
    out = []
    while cls:
        out.append(cls)
        cls = ONTOLOGY[cls]["상위"]
    return out

# 3) 가상의 고객 테이블 컬럼
TABLE = ["cust_name", "rrn", "birth_date", "zip", "diag_code", "purchase_amt", "memo_text"]

for col in TABLE:
    cls = LOOKUP.get(col)
    if cls is None:
        print(f"{col:13} → 미분류 · 사람이 검토 (자유 기술이면 04-7·08-2)")
        continue
    p = path(cls)
    todo = [t for c in p for t in ONTOLOGY[c]["처리"]]          # 상위 유형의 처리까지 물려받음
    basis = [ONTOLOGY[c]["근거"] for c in p if ONTOLOGY[c]["근거"]]
    print(f"{col:13} → {' → '.join(p)}")
    print(f"{'':13}   처리: {', '.join(todo)} | 근거: {', '.join(basis)}")
