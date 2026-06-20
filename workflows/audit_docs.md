---
description: "문서·거버넌스 통합 정합성 감사 — 매뉴얼(docs/antigravity)·거버넌스 자산의 깨진 링크·상호참조 drift·헤더·분량·SSoT 중복·정량 인용 위생 + 커맨드↔워크플로 사본 동기화 + L1 쌍둥이(CLAUDE↔GEMINI) 정합성 검출 후 승인 교정 (구 /update_manual + /update_governance 통합)"
---

# Audit Docs Workflow (`/audit_docs`)

---
## [Context & Connectivity]
- **Applies to**: Antigravity (메타·문서 유지보수)
- **Parent Rule**: [R_Workflow_Header.md](file:///Users/earthquakeham/coding/.agents/governance/R_Workflow_Header.md), [R_Token_Budget.md](file:///Users/earthquakeham/coding/.agents/governance/R_Token_Budget.md), [R_Citation_Hygiene.md](file:///Users/earthquakeham/coding/.agents/governance/R_Citation_Hygiene.md)
- **Workflow**: `/audit_docs`
- **Status**: 통합 정합성 감사 메타 워크플로우 (v1.1 — `/update_manual`+`/update_governance` 통합, 사본 동기화 + L1 쌍둥이 정합성 점검 신설)
---

---
## 0. 작업 시작 전 (MUST DO)
1. **FIRST READ**: 위 `Parent Rule` file:// 링크를 Read 도구로 로드한다.
2. **CONFIRM**: 적용 표준·대상을 사용자에게 한 줄로 확인한다.
3. **THEN START**: 본 워크플로우의 1단계로 진입한다.
---

이 워크플로우는 문서 자산 전체의 정합성을 한 번에 감사합니다 — ① 매뉴얼(`docs/antigravity`) ② 거버넌스(L1/L2/L4) ③ **커맨드↔워크플로 사본 동기화**(신설).

## 1. 인벤토리 (1차 자료 측정)
- 매뉴얼: `~/coding/docs/antigravity/**/*.md` 목록·라인 수.
- 거버넌스: `~/coding/.agents/governance/*.md` · 워크플로: `~/coding/.agents/workflows/*.md` · 커맨드: `~/.claude/commands/*.md`.

## 2. 정합성 점검 (7종)
1. **링크/경로 무결성**: `file://`·상대링크 실재 확인.
2. **상호참조 drift**: 인용된 워크플로/정책 이름이 현재 자산과 일치(개명·통합 잔재 — 예: 구 `/update_manual`→`/audit_docs`).
3. **헤더/메타**: `[Context & Connectivity]`·description 보유.
4. **분량(R_Token_Budget)**: 계층별 상한 대조.
5. **SSoT 중복**: 표준 인라인 복제 검출(참조 원칙 위반).
6. **정량 인용 위생**: 정량 주장 인근 측정일·명령 병기, 30일 초과 stale 경고.
7. **파일명↔내용 정합**: 제목↔파일명 일치, 번호 prefix 연속성.

## 3. 사본 동기화 점검 (신설 — 본 워크플로 고유)
1. **쌍 매핑**: `~/.claude/commands/<name>.md` ↔ `~/coding/.agents/workflows/<name>.md`. 명명 스타일(kebab/snake) 혼용을 허용 — `-`·`_`를 모두 `-`로 치환한 **정규화 키**로 매칭한다(단방향 `-→_` 변환은 양쪽 동일 스타일·한쪽만 snake인 쌍을 오탐).
2. **고아 검출**: 한쪽에만 존재하는 사본·레거시 유령(개명 전 구본 잔존). 단 `design_report.md`처럼 다른 커맨드가 관리하는 **통합 산출물**은 짝 없는 게 정상 → 고아 아님.
3. **내용 동기 검증**: 쌍별 핵심 불변량(단계 구조·핵심 기준 수치·description 의미) 대조 — 표현 차이는 허용, **규칙 차이는 drift로 보고**.

## 4. L1 쌍둥이 정합성 점검 (신설 — CLAUDE.md ↔ GEMINI.md)
두 글로벌 룰의 **공통 규칙** drift만 검출한다. 아래 구분표로 공통만 대조하고 환경 전용·표현 차이는 비교 제외(오탐 방지). 편집 시점 훅(`audit_docs_detector`) 알림을 보완하는 전수 스캔.

| 버킷 | 항목 | 처리 |
| :--- | :--- | :--- |
| 공통(내용 일치) | 가드레일 전체 · 작업원칙 공통(시니어·Yes/No·이해확인·모호질문·한번에하나·패키지·근본원인·빌드테스트·실패보고·문제설명·복잡절차·임시파일정리) · 메모리 | 어긋남/누락 시 drift 보고 |
| 공통 개념·표현차 허용 | 답변형식(Claude 3줄 ↔ Gemini 1줄) · `_plan.md` 위상(Claude 금지 ↔ Antigravity Shadow Plan) · 글로벌파일 경로 | 존재만 확인 |
| 환경 전용(비교 제외) | Claude: 명령실행(Bash)·도구운영(Plan Mode·Task·_plan금지·worktree) / Antigravity: Parent Rule 강제Read·Shadow Plan·정량인용 작업원칙줄 | 비교 안 함 |

- 측정: `diff <(grep '^- ' ~/.claude/CLAUDE.md) <(grep '^- ' ~/.gemini/GEMINI.md)` (참고용 raw diff — 구분표로 필터해 판정).
- drift는 정본 방향을 사용자에게 확인 후 동기화(자동 복사 금지).

## 5. 보고
- 위반별 심각도(차단/긴급/보통/낮음)·자동 수정 가능 여부를 표로 보고하고 `audit_docs_report.md`에 **최신을 맨 위로 추가**.
- **누적 정책(B — 최근 3회만 유지)**: 추가 후 보고가 3회 초과 시 가장 오래된 것부터 잘라낸다(전체 이력은 git 보존). 보고 1회 = `# /audit-docs 실행 보고 — <날짜>` 헤더~다음 헤더 직전.

## 6. 수정 (승인 후)
- 채택 항목만 교정 → 재검증. 사본 drift는 **정본 방향을 사용자에게 확인 후** 동기화.
- 파일 삭제·이동 전 사용자 동의. 같은 작업 2회 연속 실패 시 멈추고 보고.
