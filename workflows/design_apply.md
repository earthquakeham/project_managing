---
description: "방향성 브리프(design/<name>.md)를 정량 @theme 토큰·공용 컴포넌트·강제 가드(lint)·운영규칙으로 구체화하는 디자인 생성 절차. pjt_start 3.5단계의 독립 실행판. 생성 후 /design_check으로 검증."
---

# Design Apply Workflow (`/design_apply`)

---
## [Context & Connectivity]
- **Applies to**: Antigravity (`/pjt_start` 3.5단계 분리 · 독립 실행)
- **Parent Rule**: [R_Design_Build.md](file:///Users/earthquakeham/coding/.agents/governance/R_Design_Build.md), [R_Design_Standard.md](file:///Users/earthquakeham/coding/.agents/governance/R_Design_Standard.md)
- **Workflow**: `/design_apply`
- **Status**: 디자인 생성(방향성→구체화) 워크플로우 (v2.0 — 강제 가드(lint)·재사용 템플릿·소유권 경계 추가)
---

---
## 0. 작업 시작 전 (MUST DO)
1. **FIRST READ**: 위 `Parent Rule`(R_Design_Build·R_Design_Standard)을 Read 도구로 로드한다.
2. **CONFIRM**: 적용 표준과 대상 브리프를 사용자에게 한 줄로 확인한다.
3. **THEN START**: 1단계로 진입한다.
---

본 워크플로우는 선택한 **방향성 브리프**(`coding/design/<name>.md`, `_schema.md` 형식)를 **(1) 정량 @theme 토큰 → (2) 공용 컴포넌트 → (3) 강제 가드(lint) → (4) 운영규칙**으로 구체화한다. `/pjt_start` 3.5단계의 독립 실행판으로, 기존 프로젝트 디자인 재생성에도 쓴다. 캐노니컬 출력은 Tailwind v4 `@theme`(Type A `frontend/src/index.css`, Type B `src/index.css`) 단일 SoT다.

> **왜 강제 가드(3)인가**: 토큰·컴포넌트를 만들어도 *사용을 강제하지 않으면* 임의값(`text-[..]`·생 hex)·생 원자요소가 새어 디자인이 화면마다 어긋난다(드리프트). "토큰=어휘 / 컴포넌트=부품 / **가드=어기면 빌드 실패시키는 검문소**"를 한 세트로 산출한다.

## 1. 브리프 합의 (단일)
- `coding/design/<name>.md` 중 **하나** 선택(혼합 금지 — G9-9). `_schema.md` 섹션 1~9 확인.

## 2. 6대 토큰 생성 (R_Design_Build §A)
- **색**(§2→`--color-*` + semantic) · **3축 색 모드**(라이트/다크/고대비 `[data-high-contrast]`)
- **타이포**(§3→`--font-*`·`--text-{role}` + line-height/weight/tracking)
- **간격·레이아웃**(§4→`--spacing-*`·`--container-*` + 태블릿 브레이크포인트 + 유동 `clamp()`)
- **모양**(§5→`--radius-*` 위계 5단계) · **깊이**(§6→`--shadow-*`) · **컨트롤 치수**(`--size-touch-min`≥44px)
- **노출 필수**: 모든 토큰을 `@theme`에 올려 `text-display-lg`·`bg-surface` 같은 유틸 클래스로 실제 사용 가능해야 한다. `:root`에 변수만 두고 미노출이면 '미생성'으로 간주(임의값 드리프트 1차 원인).
- 브리프에 없는 정량값은 추정 금지 → `⚠️ [누락됨]`으로 남기고 사용자 확인.

## 3. 공용 컴포넌트 도출 (§B + G4·G4g)
- 상태(default/hover/focus/disabled/loading + checked/indeterminate/selected)·variant·접근성·반응형 전수.
- **원자 컨트롤 최소 카탈로그**(Button·Input·Select·Checkbox·Radio·Toggle·Tooltip·Tag·Pagination·Slider·Accordion·Tabs·Modal·Toast·Table·KPI) — ad-hoc 금지.
- variant·size는 `cva`/타입 Record로 강제. **실제 파일로 생성**(`components/ui/<Component>.tsx`) — 페이지는 생 원자요소 대신 이 컴포넌트만 사용.

## 4. 강제 가드 설치 (lint — 드리프트 차단, 필수 산출)
토큰·컴포넌트를 만들어도 *사용을 강제하지 않으면 새므로*, **빌드 시 위반을 실패로 만드는 lint 가드**를 산출물로 설치한다(강제하는 힘의 본체):
- **시작점(재사용 템플릿 — 매번 재작성 금지)**: `~/.agents/tools/templates/design_guard.config.md`를 프로젝트에 복사·적응한다(ESLint `no-restricted-syntax` 3규칙 + Stylelint hex + build/CI 연결 + 작동 검증 스니펫). 아래는 핵심 규칙.
- **금지 규칙(ESLint 등)** — 위반 시 `error`:
  1. Tailwind 임의값 `*-[...]`(`text-[..]`·`bg-[#..]` 등) 금지.
  2. `.tsx`/스타일 내 생 hex(`#rrggbb`) 금지 — 색은 토큰만.
  3. `components/ui/` 밖에서 생 원자요소(`<button>`/`<input>` 등) 금지 — 공용 컴포넌트만(`no-restricted-syntax`).
- **연결(핵심)**: lint를 build·pre-commit·CI에 물려 위반 시 빌드 실패 → 배포 불가. 연결 안 된 lint는 가드로 인정 안 함.
- **예외 경로**: 정당한 1회성은 `// eslint-disable-next-line <rule>`로 가시화.
- **확장 경로**: 새 값/부품은 임의값이 아니라 @theme·`components/ui/`에 정식 등재 후 사용.

## 5. 운영규칙·핸드오프 (§C·§D)
- **소유권 경계**: `design_report.md`는 `/design_check`이 소유·누적한다. design_apply는 **`## 디자인 생성 메타 (design-apply)`** 섹션 하나만 기록·갱신하며 검증 절은 건드리지 않는다.
- 그 섹션에 Do/Don't(§8)·예외(§9)·버전 + **`방향성 브리프: design/<name>.md`** 포인터(필수 — G9 입력) + **강제 가드 연결 지점**(어느 스크립트/CI)을 기록한다. 토큰 파일 머리 주석에도 동일 포인터.

## 6. 검증 연결 (생성·검증 루프)
- `/design_check` 실행 → §0-1 1~8(보편)+9(충실도) 전수 점검. FAIL(특히 G9) 시 재생성.
- 추가 확인: **강제 가드가 실제로 작동하는가** — 임의값 한 줄 넣어 빌드가 실패하는지 1회 검증(미작동이면 '미설치').

## 가드레일
- 단일 브리프만. 토큰 SoT는 `@theme` 하나.
- **3종 한 세트 필수**: 토큰(@theme 노출) + 공용 컴포넌트(실파일) + 강제 가드(빌드 연결). 하나라도 빠지면 미완성 보고.
- 누락 정량값 추정 금지(⚠️). 지정 범위 밖 수정 금지. 같은 작업 2회 연속 실패 시 멈추고 보고.

---

*Last Updated: 2026-06-20 (v2.0 — 강제 가드 lint·재사용 템플릿·소유권 경계). v1.0 — pjt_start 3.5 분리·SSoT.*
