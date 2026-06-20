---
description: "새 프로젝트 초기화 — SDLC 3단계(분석→설계→구현초안) progressive 파이프라인. 사전질문→조건부 요구사항정의서(엑셀)→게이트→설계→구현 초안."
---

# 새 프로젝트 초기화 워크플로우 (pjt_start v2.0)

---
## [Context & Connectivity]
- **Applies to**: Antigravity
- **Parent Rule**: [R_Project_Structure.md](file:///Users/earthquakeham/coding/.agents/governance/R_Project_Structure.md)
- **Workflow**: `/pjt_start`
- **Status**: SDLC 3단계 파이프라인 (v2.0)
---

## 0. 시작 전 (MUST)
1. [R_Project_Structure.md](file:///Users/earthquakeham/coding/.agents/governance/R_Project_Structure.md)·[R_Implementation_Build.md](file:///Users/earthquakeham/coding/.agents/governance/R_Implementation_Build.md) Read.
2. 절대 경로 확인(기존 폴더면 덮어쓰기 전 확인) → `mkdir -p` → `git -C "<경로>" init` (독립 저장소).

## 전역 도구 (엔진 — 단일 원본)
- 정본: `~/.agents/tools/analysis_items.json` (63항목·적용성 태그)
- 생성기: `~/.agents/tools/gen_analysis_xlsx.py` · 파서: `~/.agents/tools/parse_analysis_xlsx.py`

---

## 1. ❶ ANALYSIS — 요구사항 정의 (게이트1)

### 1-1. 성격 사전질문 (예/아니오 6개 → 모듈 결정, universal 40은 항상 포함)
화면(`ui`) · 기기연동(`hardware`) · 결제(`payment`) · 실시간(`realtime`) · 다국어(`i18n`) · 미디어(`media`).
→ 켜진 모듈 csv. 이 답으로 Type A(사용자대면)/B(순수 엔진)도 결정.

### 1-1.5. 관리 수준(rigor) 제안·확정 — 7축 × 4수준 (비대·과설계 방지)
7개 관리축을 **얼마나 깊이 관리할지 AI가 제안→사용자 확정**한다(35절차 일괄 강제 방지 핵심 게이트).
- **7축**: ①IA·UX ②디자인 ③데이터(DB) ④아키텍처 ⑤API 계약 ⑥보안 ⑦테스트·품질
- **4수준**: `off`(없음) / `light`(④검사만) / `standard`(①②④⑤) / `full`(+③진행중 강제 가드)
- **프리셋**: `prototype`(대부분 off/light) · `mvp`(핵심 standard·위험축 full) · `production`(전부 full) → 매트릭스 자동 채움.
- **스마트 제안(근거 필수)**: 1-1 applicability로 추론 — 예 `결제ON→보안 full`(PCI)·`UI없음→디자인 off`·`프로토타입→DB·테스트 light`·`hardware ON→아키텍처 standard`.
- **절차**: 제안 매트릭스+근거 제시 → 사용자가 축별 조정(가볍게/무겁게 차별) → 확정 → `docs/rigor.yaml`(`~/.agents/tools/templates/rigor.template.yaml` 벤더링)에 기록. 이후 설계·구현은 **각 축의 확정 수준만큼만 수행**, `off`는 건너뜀.
- **재조정 시점(상시 아님)**: 각 게이트 전환 직전 + 트리거(새 요구가 축 위상 변경) 시 1회 재확인 → `rigor.yaml` `changelog` 기록.

### 1-2. 요구사항정의서 생성
```bash
mkdir -p "<경로>/docs"
python3 ~/.agents/tools/gen_analysis_xlsx.py ~/.agents/tools/analysis_items.json \
  "<경로>/docs/1단계_요구사항정의서.xlsx" "<프로젝트명>" "<모듈csv>"
```

### 1-3. 작성 요청 → "작성 완료" 대기.

### 1-4. 제출 파싱·스펙 변환
```bash
python3 ~/.agents/tools/parse_analysis_xlsx.py "<경로>/docs/1단계_요구사항정의서.xlsx"
```
- `needs_status`→검토중 자동 승격 · `missing_required`/`review`→해당 항목만 재질문 · 답변→반영내역(스펙) 작성.

### 1-5. ❰게이트1❱ `gate1_pass==true`(전 필수 확정/2차보류/해당없음)일 때만 다음. 통과 전 설계·코딩 금지.

---

## 2. 폴더 스캐폴드 (확정 Type 기반)
### 2-0. 네이밍 표준 확정 (스캐폴드 전 MUST — 스타일 자유·혼용 금지)
- 기본값(무질문·언어 관례): py 파일·함수 `snake_case`/클래스 `PascalCase` · JS `camelCase` · 웹 자산 `kebab-case` 소문자.
- 1회 결정: ①폴더 스타일(Pascal/snake/kebab 택1·전 폴더 단일, 프로젝트명 접두 제외) ②도메인 계열 접두(`sim_*` 등) ③자산 패턴(`<종류>-<대상>-<상태>.<ext>`).
- 강제 4규칙: 동일계층 동일스타일 · 동일개념 동일단어(용어집) · 접두충돌 금지(`A` vs `A3D`) · 신규는 형제 패턴 준수.
- 기록: 프로젝트 CLAUDE.md "네이밍 표준" 섹션 → 전 세션 자동 준수.

- **Type A**: `frontend/ backend/ docs/ scripts/ .agents/{governance,workflows}/ walkthrough.md`
- **Type B**: `src/ assets/ docs/ scripts/ .agents/{governance,workflows}/ walkthrough.md`
- 로컬 `.agents/governance/`에 표준 복사 · `.gitignore`(4단 우선순위 또는 `/gitignore`).

### 2-1. 실행계획·프로비저닝 도구 벤더링 (자기완결 — 신규 프로젝트에만)
`~/.agents/tools/templates/` → 프로젝트 복사: `exec_plan.py`→`scripts/` · `plan-sync.md`→`.claude/commands/` · `provisioning.md`→`docs/` · `settings.local.json.tmpl`→`.claude/settings.local.json`(SessionStart hook=실행계획 진척·drift 경고형).

## 3. ❷ DESIGN — 설계 5종 (기존 디자인 자원)
확정 SRS → `docs/design/`: ①IA+UserFlow ②와이어프레임 ③ERD ④아키텍처 ⑤API명세.
- **3-0 디자인 브리프 확정 (① 의도파악, UI 필수)**: `/design_apply` **전에** 방향성 브리프 `coding/design/<name>.md`(`_schema` §1~9: 무드·색·타이포)를 1개 확정. 1단계 ⑤최종방향성을 디자인 언어로 구체화한 것이며 design_apply 입력·design_check G9 기준. 브리프 없이 토큰 생성 금지.
- (UI) `/design_apply`→`/design_check`(G1~G9). design_apply는 **3종 한 세트**(토큰·공용 컴포넌트·**강제 가드 lint** — `~/.agents/tools/templates/design_guard.config.md` 벤더링·적응해 build/CI 연결)를 산출.
- ❰게이트2❱ 5종 승인 + design_check 통과 + **강제 가드가 build/CI에 물려 위반 시 실패함 1회 검증**. 통과 전 코딩 금지.
- **3-2 나머지 축 생성·가드 (rigor 수준별, `docs/rigor.yaml`)**: 확정 수준만큼만(`off` 건너뜀).
  - ⑥보안(standard+): `/security_apply`(데이터 분류·STRIDE 위협모델 + full시 `security_guard` SCA·시크릿 스캔).
  - ③DB(full): `db_guard`(마이그레이션·테넌트 격리) · ④아키텍처(full): `arch_guard`(경계·순환) · ⑤API(full): `api_guard`(계약) · ⑦테스트(full): `test_guard`(커버리지).
  - ①IA·UX: 산출만(강제 가드 없음). full 축 가드는 build/CI 연결+작동 1회 검증, 연결 지점을 rigor.yaml에 기록.

## 4. ❸ IMPLEMENTATION — 초안
[R_Implementation_Build.md](file:///Users/earthquakeham/coding/.agents/governance/R_Implementation_Build.md) 게이트:
진입게이트→**G0.5 실행계획→G0.7 프로비저닝**→기반→데이터→백엔드⇄프론트→특수연동→통합. 대표 User Flow 스모크 통과 = 동작 초안.
- ❰G0.5❱ 설계 직후 단계별 업무·기술노선·완성기준(DoD) 확정 → 엑셀 `실행계획` 시트(사람 승인)+`docs/execution_plan.yaml`(기계 SSoT). `scripts/exec_plan.py {init|export|sync|check}`. DoD는 가능한 항목만 auto 검증명령, 나머지 manual. 되반영은 `/plan-sync` 수동.
- ❰G0.7❱ 기술노선의 외부 서비스 사전 셋업 — 권한 위임 매트릭스(`docs/provisioning.md`)+`.env.local`(시크릿 채팅 금지). interactive 로그인은 운영자 직접, 파괴적 작업은 매번 확인. 연결 스모크 통과 시 기반(G1) 진입.

## 5. 최초 커밋(승인 후) + walkthrough 기록 + 보고
독립성·게이트 통과 내역·산출물(요구사항정의서·설계5종·초안)·`pjt_end` 인계.

## 가드레일
게이트 미통과 시 전진 금지 · 폴더생성·커밋은 의도 확인 후 · 같은 작업 2회 실패 시 멈추고 보고.
