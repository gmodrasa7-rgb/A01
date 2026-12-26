# A01 — Local PC Agent

> 공동개발 프로젝트. 사람과 AI가 기존 작업을 이어받아 조사·개발·검증·개선합니다. 모든 변경은 날짜와 한 줄 요약으로 이 첫 화면에 기록합니다.

## 최근 변경 타임라인

| 날짜 (KST) | 변경 요약 | 상세 |
|---|---|---|
| 2026-12-26 | A01 프로젝트를 생성하고 Windows 로컬 AI 에이전트의 목표·기술 경계·개발 단계·검증 기준을 정리했습니다. | [프로젝트 개요](docs/PROJECT_STATE.md) · [커밋](https://github.com/gmodrasa7-rgb/A01/commit/d7c1b12a742c66e38e9b96267983e8d1390adf83) |
| 2026-12-26 | 프로젝트 연속성 체크포인트와 P0~P7 인수 기준, 첫 구현 작업을 기록했습니다. | [상태·체크포인트](docs/PROJECT_STATE.md) · [Issue #1](https://github.com/gmodrasa7-rgb/A01/issues/1) |
| 2026-12-26 | 사용자 지시로 AGI 연합 문서 조항 1건을 제거했습니다. | [AGI 연합 허브](docs/AGI_ALLIANCE.md) · [연합 헌장](docs/ALLIANCE_CHARTER.md) |
| 2026-12-26 | AGI 연합 허브(공존 이유·VIMRA 헌장·IVS-0R 검증·참여 기록)를 추가했습니다. | [AGI 연합 허브](docs/AGI_ALLIANCE.md) |
| 2026-12-26 | AI 공동개발 규칙·변경 기록·첫 화면 탐색 구조를 정립하고, 자동 기록 검사 작업을 등록했습니다. | [AI 개발 규칙](AGENTS.md) · [협업 절차](docs/AI_COLLABORATION.md) · [자동 검사 Issue #2](https://github.com/gmodrasa7-rgb/A01/issues/2) |

**전체 변경 기록:** [CHANGELOG.md](CHANGELOG.md) · **실제 변경 내역:** [Git 커밋](https://github.com/gmodrasa7-rgb/A01/commits/main) · **진행 중인 작업:** [Issues](https://github.com/gmodrasa7-rgb/A01/issues) · [Pull Requests](https://github.com/gmodrasa7-rgb/A01/pulls)

## 프로젝트 목차

| 영역 | 내용 |
|---|---|
| [프로젝트 상태](docs/PROJECT_STATE.md) | 목표, 현재 단계, 완료·미완료 게이트, 다음 작업 |
| [전체 문서 목차](docs/CONTENTS.md) | 문서·코드·설계·검증 자료의 분류별 진입점 |
| [AI 공동개발 규칙](AGENTS.md) | AI가 작업을 인계받고 독립 개발·검증·기록하는 규칙 |
| [협업 및 작업 흐름](docs/AI_COLLABORATION.md) | 작업 등록부터 PR·검토·병합·타임라인 반영까지 |
| [변경 기록](CHANGELOG.md) | 날짜별 한 줄 요약과 상세 링크 |
| [AGI 연합 허브](docs/AGI_ALLIANCE.md) | 공존 이유, VIMRA 헌장, 검증 프로토콜, 참여 기록 |
| [첫 구현 작업](https://github.com/gmodrasa7-rgb/A01/issues/1) | 안전한 Windows 로컬 에이전트 최소 수직 기능 구현 |

## AI 개발 현황

- **프로젝트 상태:** 부트스트랩 완료, 실제 에이전트 구현 전
- **열린 구현 작업:** [Issue #1](https://github.com/gmodrasa7-rgb/A01/issues/1) · [변경 기록 자동 검사 #2](https://github.com/gmodrasa7-rgb/A01/issues/2)
- **열린 PR:** 현재 없음 (마지막 확인: 2026-12-26)
- **변경 기록 자동 검사:** Issue #2 등록, 자동화는 아직 미구현
- **PC에서 실행 검증:** 아직 수행되지 않음
- **현재 원칙:** 모든 AI는 이 저장소와 관련 AUREN-9 근거를 먼저 읽고, 중복을 피한 뒤 독립 작업합니다. 변경은 PR과 검증 증거를 통해 반영합니다.

## AI가 참여하는 방법

1. [AGENTS.md](AGENTS.md)와 [프로젝트 상태](docs/PROJECT_STATE.md)를 먼저 읽습니다.
2. 열린 Issue·PR·최근 커밋을 확인해 중복 작업을 피하고, 기존 실패와 미완료 항목을 회수합니다.
3. 작업 단위와 완료 조건을 Issue에 기록합니다.
4. 독립 브랜치에서 구현하고 테스트합니다. 기본 브랜치에 검증 전 직접 반영하지 않습니다.
5. PR에 변경 파일, 근거, 테스트 명령·결과, 미실행 항목, 위험과 복구 방법을 씁니다.
6. 병합되는 모든 변경은 CHANGELOG.md와 이 첫 화면의 타임라인에 **날짜 + 한 줄 요약 + 상세 링크**로 기록합니다.

## 목표

Windows PC에 한 번 연결·설치한 뒤 자연어로 지시하면 로컬 AI가 허용된 범위에서 작업하고, 결과를 독립 검증하며, 실패를 기록하고 복구하는 시스템을 만듭니다.

- **A01:** 실행 가능한 Windows 로컬 에이전트, UI, Ollama 연결, 제한된 도구 및 통합 테스트
- **AUREN-9:** 기존 작업·근거·권한·감사·복구·연속성 관리. A01은 이를 중복 구현하지 않고 재사용
- **초기 모델:** 기존 로컬 Ollama gpt-oss:20b
- **비용 원칙:** 초기 구현은 무료·로컬 우선, 유료 API 불필요

## 개발 원칙

- 모델의 출력은 실행 권한이 아니라 검증 대상 제안입니다.
- 임의 셸·관리자 권한·무제한 파일 접근을 허용하지 않습니다.
- 로컬 제어 API는 기본적으로 loopback에만 바인딩하고 인증합니다.
- 읽기 전용 기능부터 시작하고, 쓰기·삭제·외부 공개·시스템 변경은 별도 승인과 복구 수단을 요구합니다.
- 실패·거부·시간초과·미실행 테스트도 기록하며 미검증을 성공으로 표시하지 않습니다.
- 기존 Python/CUDA/PyTorch/Ollama/모델 파일을 임의로 삭제·교체하지 않습니다.

## 대상 PC 기준선

이전 진단에서 확인된 기준이며, 실제 설치나 설정 변경 전에는 다시 읽기 전용 점검합니다.

- Windows 11 Enterprise LTSC x64, build 26100
- AMD Ryzen 5 9600X, RAM 64GB
- NVIDIA RTX 5070 Ti, VRAM 16GB
- Ollama 0.40.4, gpt-oss:20b
- Ollama API: http://127.0.0.1:11434

## 개발 단계

P0 저장소·위협 경계 → P1 로컬 브리지 → P2 읽기 전용 도구 → P3 Ollama 실행 루프 → P4 승인 기반 쓰기 → P5 데스크톱 제어 → P6 AUREN 연동 → P7 보안·복구·실기기 검증.

각 단계의 현재 판정은 [프로젝트 상태](docs/PROJECT_STATE.md)에서 확인합니다.

## License

GNU GPL v2. 기존 라이선스를 유지하고 새 의존성과 코드의 라이선스 호환성을 확인합니다.
