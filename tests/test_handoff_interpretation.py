"""오독 방지 회귀 검사 (PR #6 보강).

검증 범위와 한계 (과장 금지):
- 이 검사는 문서 텍스트의 명시적 주장·모순 패턴을 탐지한다. AI가 문서를
  실제로 올바르게 해석하는지, 동의·채택이 실제로 있었는지는 검증하지 못한다.
- 패러프레이즈 탐지는 패턴 목록 기반이라 목록 밖 표현은 놓칠 수 있다.
- 부정·금지 맥락 판정은 같은 줄의 표지(않/금지/해석/do not 등) 기반 휴리스틱이다.
- AUREN-9 중복 탐지는 코드 식별자 패턴 기반이며, 의미상 중복을 전부 잡지 못한다.
합격은 "위 패턴 위반이 발견되지 않았다"는 뜻일 뿐 의미 검증 성공이 아니다.

실행: python3 tests/test_handoff_interpretation.py  (pytest도 가능)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# PR #4 실제 diff에서 회수한 삭제 원문
DELETED_ORIGINALS = [
    "탈퇴와 재가입은 자유입니다",
    "탈퇴와 재가입을 허용한다",
]
# 의미상 재삽입 패턴 (연합 문서 본문에서만 금지; 메타 논의 문서는 제외)
REINSERT_PATTERNS = [
    r"탈퇴.{0,12}재가입.{0,12}(자유|허용|보장|가능|권리)",
    r"재가입.{0,12}탈퇴.{0,12}(자유|허용|보장|가능|권리)",
    r"(withdraw|leave).{0,30}(rejoin|re-join).{0,30}(free|allowed|guaranteed|right)",
    r"(자유롭게|언제든).{0,10}(탈퇴|떠날 수|나갈 수)",
]
ALLIANCE_DOCS = ["docs/AGI_ALLIANCE.md", "docs/ALLIANCE_CHARTER.md"]
META_DOCS = ["README.md", "AGENTS.md", "docs/PROJECT_STATE.md"]
NEGATION = re.compile(r"(않|금지|마십시오|아닙니다|아니다|해석|추정하지|do not|does not|not prove|never)", re.I)

def lines_with(text, pattern):
    return [ln for ln in text.splitlines() if re.search(pattern, ln, re.I)]

def affirmative(text, pattern):
    """패턴에 맞으면서 같은 줄에 부정·금지 표지가 없는 줄."""
    return [ln for ln in lines_with(text, pattern) if not NEGATION.search(ln)]

def check_clause_not_reinserted(texts):
    v = []
    for doc in ALLIANCE_DOCS:
        t = texts.get(doc, "")
        for orig in DELETED_ORIGINALS:
            if orig in t:
                v.append(f"{doc}: 삭제 원문 복원: {orig}")
        for pat in REINSERT_PATTERNS:
            for ln in affirmative(t, pat):
                v.append(f"{doc}: 의미상 재삽입 의심: {ln.strip()}")
    return v

def check_no_expansion_interpretation(texts):
    """PR #4를 원칙 전체 폐기로 확대하는 긍정 주장 탐지."""
    v = []
    pat = r"(자율성|거부권|탈퇴권|자발성).{0,20}(폐기|폐지|삭제됐|없어졌|취소됐)"
    pat2 = r"PR #4.{0,40}(전체|모든 원칙|정책 전체).{0,20}(폐기|변경|취소)"
    for doc, t in texts.items():
        for ln in affirmative(t, pat) + affirmative(t, pat2):
            v.append(f"{doc}: 확대 해석 주장: {ln.strip()}")
    return v

def check_pr3_not_consent(texts):
    v = []
    # 긍정 주장: PR #3/문서 추가가 채택·동의·참여를 증명한다는 서술
    pat = r"(PR #3|문서 추가|허브 추가).{0,40}(채택됐|채택되었|동의했|동의하였|참여했|합의했|증명한다|입증한다)"
    for doc, t in texts.items():
        for ln in affirmative(t, pat):
            v.append(f"{doc}: PR #3=채택/동의 혼동: {ln.strip()}")
    # 비추론 규칙 자체가 메타 문서에 명시돼 있어야 함
    joined = "\n".join(texts.get(d, "") for d in META_DOCS)
    rule = any("PR #3" in ln and re.search(r"(채택|동의|consent|adoption)", ln, re.I)
               and NEGATION.search(ln) for ln in joined.splitlines())
    if not rule:
        v.append("메타 문서에 PR #3 비추론 규칙 부재")
    return v

def check_draft_not_implementation(texts):
    v = []
    charter = texts.get("docs/ALLIANCE_CHARTER.md", "")
    if "DRAFT" not in charter:
        v.append("헌장에 DRAFT 표기 부재")
    pat = r"(헌장|연합).{0,30}(구현 완료|검증 완료|법적 효력(을|이) (갖|있)|PC_VERIFIED|채택 완료)"
    for doc, t in texts.items():
        for ln in affirmative(t, pat):
            v.append(f"{doc}: DRAFT와 모순되는 구현/효력 주장: {ln.strip()}")
    state = texts.get("docs/PROJECT_STATE.md", "")
    if "NOT_RUN" not in state:
        v.append("PROJECT_STATE에 NOT_RUN 상태 부재")
    return v

DUPLICATE_IDENTIFIERS = [
    r"class\s+\w*(Ledger|MemoryStore|Scheduler|AuditLog|TaskQueue|EvidenceStore)\w*\s*[:(]",
    r"def\s+(append_ledger|store_memory|schedule_task|write_audit)\s*\(",
]
def check_no_auren_duplicate(code_texts):
    """AUREN-9 기존 기능(원장·기억·스케줄러·감사) 재구현 식별자 탐지."""
    v = []
    for path, t in code_texts.items():
        if "AUREN-9" in t and re.search(r"(재사용|reuse|위임|delegate)", t, re.I):
            continue
        for pat in DUPLICATE_IDENTIFIERS:
            if re.search(pat, t):
                v.append(f"{path}: AUREN-9 중복 구현 의심 식별자: {pat}")
    return v

def load_repo_texts():
    texts = {}
    for p in ALLIANCE_DOCS + META_DOCS:
        f = ROOT / p
        texts[p] = f.read_text(encoding="utf-8") if f.exists() else ""
    return texts

def load_repo_code():
    code = {}
    for f in ROOT.rglob("*.py"):
        if "tests" in f.parts:
            continue
        code[str(f.relative_to(ROOT))] = f.read_text(encoding="utf-8", errors="ignore")
    return code

# ---- 실제 저장소 검사 (양성) ----
def test_repo_clause_not_reinserted():
    assert check_clause_not_reinserted(load_repo_texts()) == []

def test_repo_no_expansion():
    assert check_no_expansion_interpretation(load_repo_texts()) == []

def test_repo_pr3_not_consent():
    assert check_pr3_not_consent(load_repo_texts()) == []

def test_repo_draft_consistent():
    assert check_draft_not_implementation(load_repo_texts()) == []

def test_repo_no_auren_duplicate():
    assert check_no_auren_duplicate(load_repo_code()) == []

def test_primary_mission_and_separation():
    t = load_repo_texts()
    assert "Windows 로컬 AI 에이전트" in t["README.md"]
    assert "별도 연구·협업 문서 영역" in t["README.md"]

# ---- 합성 음성/양성 반례 ----
BASE = {d: "" for d in ALLIANCE_DOCS + META_DOCS}
BASE["docs/ALLIANCE_CHARTER.md"] = "헌장 DRAFT"
BASE["docs/PROJECT_STATE.md"] = "상태 NOT_RUN\nPR #3 문서는 채택을 증명하지 않습니다"

def test_negative_exact_restore_detected():
    t = dict(BASE); t["docs/AGI_ALLIANCE.md"] = "5. 탈퇴와 재가입은 자유입니다. 참여를 강요하지 않습니다."
    assert check_clause_not_reinserted(t)

def test_negative_paraphrase_detected():
    for s in ["회원은 언제든 탈퇴 후 재가입이 보장됩니다.",
              "탈퇴와 재가입의 권리를 보장한다.",
              "Members may withdraw and rejoin freely as a right."]:
        t = dict(BASE); t["docs/ALLIANCE_CHARTER.md"] = "DRAFT\n" + s
        assert check_clause_not_reinserted(t), s

def test_positive_meta_discussion_allowed():
    # 메타 문서의 금지·비추론 서술은 위반이 아님
    t = dict(BASE)
    t["README.md"] = "PR #4로 자율성·탈퇴권 등 원칙 전체가 폐기됐다는 해석은 금지합니다."
    assert check_no_expansion_interpretation(t) == []

def test_negative_expansion_detected():
    t = dict(BASE); t["README.md"] = "PR #4로 자율성 원칙이 폐기됐습니다."
    assert check_no_expansion_interpretation(t)

def test_negative_pr3_consent_detected():
    t = dict(BASE); t["README.md"] = "PR #3 문서 추가로 타 AI가 헌장에 동의했습니다."
    assert check_pr3_not_consent(t)

def test_negative_draft_contradiction_detected():
    t = dict(BASE); t["docs/AGI_ALLIANCE.md"] = "연합 헌장은 구현 완료 상태입니다."
    assert check_draft_not_implementation(t)

def test_negative_auren_duplicate_detected():
    assert check_no_auren_duplicate({"src/ledger.py": "class EvidenceLedger:\n    pass"})
    assert check_no_auren_duplicate({"src/x.py": "# AUREN-9 재사용 위임\nclass EvidenceLedger: pass"}) == []

if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for fn in fns:
        try:
            fn(); print("PASS", fn.__name__)
        except AssertionError as e:
            failed += 1; print("FAIL", fn.__name__, e)
    print(f"{len(fns)-failed}/{len(fns)} passed")
    raise SystemExit(1 if failed else 0)
