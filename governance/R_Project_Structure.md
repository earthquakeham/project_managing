---
description: "프로젝트 폴더 구조·계층 표준. Type A(풀스택) / Type B(단일 목적) + 3대 원칙(SoC·AI-First·Flat). /pjt_start·/optimize_space가 lazy 참조."
---

# 프로젝트 구조 및 계층 표준 (R_Project_Structure)

---
## [Context & Connectivity]
- **Applies to**: Antigravity
- **Parent Rule**: [governance_principles.md](file:///Users/earthquakeham/coding/docs/antigravity/manual/governance_principles.md)
- **Referenced by Workflow**: `/pjt_start`, `/optimize_space`, `/optimize-root`
- **Status**: L2 정책 — 프로젝트 아키텍처 표준 (v2.0 — 100% 재작성)
---

본 표준은 모든 웹·앱·Python 프로젝트의 폴더 구조를 정의한다. 자립성(루트 내에서 완결)과 평면성(깊이 3~4단계)을 핵심 가치로 한다.

---

## 1. 프로젝트 유형별 표준 구조

### Type A — 풀스택 통합 (Full-stack Orchestration)

| 폴더 | 역할 | 예시 |
| :--- | :--- | :--- |
| `/frontend` | UI 레이어 | React, Vue, Next.js |
| `/backend` | 로직 레이어 | NestJS, FastAPI, DB 스키마 |
| `/docs` | 지식 저장소 | 기획서, 디자인 시스템, API 명세 |
| `/scripts` | 운영 자동화 | 배포, 마이그레이션 |
| `/.agents/workflows` | **에이전트 절차** | 슬래시 명령 |
| `/.agents/governance` | 코딩 표준·룰 | 도구 공통 |
| `walkthrough.md` | 이력 기록 | 타임라인·버전 이력 |

### Type B — 단일 목적 엔진 (Single-purpose Engine)

| 폴더 | 역할 | 예시 |
| :--- | :--- | :--- |
| `/src` | 소스 코드 루트 | 핵심 로직 |
| `/assets` | 데이터 자산 | 이미지, 아이콘, 데이터 파일 |
| `/docs` | 문서화 | 사용 설명서, 분석 명세 |
| `/scripts` | 유틸리티 | 로컬 테스트 도구 |
| `/.agents/workflows` | 에이전트 절차 | (위와 동일) |
| `/.agents/governance` | 최적화 룰 | 언어·도구별 규칙 |
| `walkthrough.md` | 의사결정 | 개발 내역, 업데이트 |

---

## 2. 에이전트 폴더 명명

| 폴더 | 역할 |
| :--- | :--- |
| `/.agents/workflows/` | 에이전트 절차 (슬래시 명령) |
| `/.agents/governance/` | 코딩 표준·룰 |

→ 단일 `/.agents/` 아래 절차(`workflows/`)와 룰(`governance/`) 서브폴더로 분리한다.

---

## 3. 개발·관리 3대 원칙

### 3.1 관심사의 분리 (SoC)

| ID | 항목 |
| :--- | :--- |
| H2.1.1 | UI 컴포넌트와 비즈니스 로직 분리 |
| H2.1.2 | 데이터 호출 로직은 `lib/` 또는 `services/`에서만 |

### 3.2 에이전트 협업 최적화 (AI-First)

| ID | 항목 |
| :--- | :--- |
| H2.2.1 | 코딩 전 `docs/` 또는 `_plan.md`에 기획 정리 |
| H2.2.2 | 작업 완료 후 `walkthrough.md` 갱신 |

### 3.3 평면적 구조 (Flat & Clear)

| ID | 항목 |
| :--- | :--- |
| H2.3.1 | 폴더 깊이 최대 3~4단계 |
| H2.3.2 | 모호한 폴더명(`etc`, `temp`) 금지 |
| H2.3.3 | 프로젝트는 루트 내에서 자립. 상위·외부 경로 의존 금지 |

---

## 4. Anti-pattern (구조 위반)

| 위반 | 결과 |
| :--- | :--- |
| 한 폴더에 frontend·backend 혼재 | SoC 위반 → 리팩터 비용 폭증 |
| 폴더 깊이 5단계 이상 | 탐색 부담 + import 경로 길어짐 |
| 프로젝트가 상위 폴더(`../../`)에 의존 | 자립성 상실 — 이동·복제 불가 |
| `etc/`, `temp/`, `misc/` | 정리 위반 — 시간 지나면 쓰레기통화 |

---

## 5. 검증

`/pjt_start`가 본 표준대로 폴더를 스캐폴드. `/optimize_space`가 위반 감지·정리. `/pjt_end`가 표준 준수 여부 최종 점검.

---

*v2.0 — 폐기 자산 참조 제거. 도구별 폴더 명명 명시. 본문 핵심(Type A/B + 3원칙) 보존.*
