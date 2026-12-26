"""오독 방지 규칙 자동 검사 (PR #5 검수 후속).

문서 존재를 채택·구현으로 오인하거나, PR #4의 특정 조항 삭제를
전체 정책 변경으로 일반화하거나, 삭제 조항을 복원하는 회귀를 막는다.
실행: python3 -m pytest tests/test_handoff_interpretation.py
또는: python3 tests/test_handoff_interpretation.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(p):
    return (ROOT / p).read_text(encoding="utf-8")


def test_primary_mission_is_windows_agent():
    assert "Windows 로컬 AI 에이전트" in read("README.md")
    assert "Windows-local agent" in read("AGENTS.md")
    assert "Windows-local agent" in read("docs/PROJECT_STATE.md")


def test_alliance_is_separate_draft():
    readme = read("README.md")
    assert "별도 연구·협업 문서 영역" in readme
    assert "DRAFT" in read("docs/ALLIANCE_CHARTER.md")
    assert "PROPOSED" in read("docs/AGI_ALLIANCE.md")


def test_pr3_not_adoption_or_consent():
    assert "PR #3" in read("README.md") and "PR #3" in read("AGENTS.md")
    assert "동의" in read("README.md")


def test_pr4_narrow_and_clause_not_restored():
    # 삭제된 조항의 원문이 연합 문서에 복원되면 실패
    for doc in ("docs/AGI_ALLIANCE.md", "docs/ALLIANCE_CHARTER.md"):
        text = read(doc)
        assert "탈퇴와 재가입은 자유" not in text, doc
        assert "탈퇴와 재가입을 허용" not in text, doc
    # PR #4는 좁게 해석하라는 규칙이 세 문서에 있어야 함
    assert "PR #4" in read("README.md")
    assert "PR #4" in read("AGENTS.md")
    assert "PR #4" in read("docs/PROJECT_STATE.md")


def test_doc_is_not_implementation():
    assert "NOT_RUN" in read("docs/PROJECT_STATE.md")
    assert "구현" in read("README.md")


def test_auren9_reuse_not_duplicate():
    assert "AUREN-9" in read("README.md")
    assert "AUREN-9" in read("AGENTS.md")


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print("PASS", fn.__name__)
    print(f"{len(fns)}/{len(fns)} passed")
