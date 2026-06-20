---
description: "3단계 Implementation(구현) 표준. 코딩 착수 진입게이트(G0)+6개 작업군(G1~G6)+공통 DoD. /pjt_start 3단계가 lazy 참조."
---

# 구현 단계 표준 (R_Implementation_Build)

---
## [Context & Connectivity]
- **Applies to**: Antigravity
- **Parent Rule**: [R_Project_Structure.md](file:///Users/earthquakeham/coding/.agents/governance/R_Project_Structure.md)
- **Referenced by Workflow**: `/pjt_start` (3단계 Implementation)
- **Status**: L2 정책 — SDLC 3단계(구현) 작업 표준 (v1.0)
---

본 표준은 SDLC 3단계 **Implementation(구현)** 에서 "실제 코딩 시작" 시 수행할 일을 진입게이트 + 6개 작업군으로 정의한다. 설계 5종(IA·와이어프레임·ERD·아키텍처·API명세)이 입력이며, "동작하는 초안"이 출력이다.

착수 순서:
```
G0 진입게이트 → G0.5 실행계획 → G0.7 사전 프로비저닝 → G1 기반 → G2 데이터 → G3 백엔드 ⇄ G4 프론트 → G5 특수연동 → G6 통합
```

---

## G0. 진입 게이트 (Pre-coding Gate) — 코딩 착수 전 필수 충족

| 점검 | 충족 기준(DoD) |
| :--- | :--- |
| 설계 산출물 5종 | IA/UserFlow·와이어프레임·ERD·아키텍처·API명세 **존재 + 승인** |
| 기술 스택 | `R_Technical_Standards` 기준 FE/BE/DB 확정 |
| 폴더 스캐폴드 | `pjt_start` 산출물(`frontend/`·`backend/`·`.agents/`) 존재 |
| 디자인 토큰 | (UI) `design-apply`으로 `@theme` 생성 완료 |

→ **하나라도 미충족이면 코딩 금지, Design 단계로 회귀.**

---

## G0.5 실행계획 (Execution Plan) — 코딩 전 단계별 업무·기술노선·완성기준 확정

설계 5종(특히 ④아키텍처·⑤API명세)을 입력으로, 고정 작업군 G1~G6을 **이 프로젝트의 구체 작업으로 인스턴스화**한다. 방향성(1단계 ⑤)이 거친 로드맵이라면, 여기서 **검증 가능한 실행계획**으로 구체화한다.

- **산출물(하이브리드)**:
  - 사람 승인 표면 = 요구사항 엑셀의 **`실행계획` 시트** (단계ID·업무항목·입력산출물·기술노선·완성기준(DoD)·검증방법·검증명령·주요·상태·증빙·요구사항ID).
  - 기계 SSoT = **`docs/execution_plan.yaml`** (구현 중 진척의 단일 출처, hook 입력).
- **소유권(충돌 방지)**: *계획 단계 = 엑셀이 주인*(AI 초안→사람 검토·수정→확정 시 `export`로 yaml 생성). *구현 단계 = yaml이 주인*(status·evidence 갱신은 yaml에서, 엑셀 되반영은 `/plan-sync` 수동 호출 시에만).
- **DoD 규약(가능한 항목만 자동)**: 명령으로 판정 가능한 항목은 `검증방법=auto` + `검증명령`(exit 0=통과)을 채우고, 의미 판정이 필요한 항목은 `manual`로 둔다.
- **추적성**: `요구사항ID`로 1단계 SRS와 연결(`refactoring` 태그 규약과 정합).
- **엔진**: `scripts/exec_plan.py {init|export|sync|check}` (프로젝트에 벤더링).
- ❰게이트 G0.5❱ 사용자가 **`실행계획` 시트를 검토·확정**하고 `export`로 yaml이 생성돼야 다음(G0.7)으로.

---

## G0.7 사전 프로비저닝 (Provisioning) — 외부 서비스·시크릿·권한 위임을 코딩 전 일괄 셋업

실행계획의 `기술노선`에서 필요한 외부 서비스를 도출해, 구현 중 "키 없음·수동 반복"을 제거한다. (예: Supabase 콘솔에 SQL 수동 붙여넣기 → CLI `db push` 위임.)

- **산출물**: `docs/provisioning.md`(권한 위임 매트릭스) + `.env.example`(키 이름만, git 추적) + `.env.local`(실제 값, gitignore).
- **3대 경계(협상 없음)**:
  1. **interactive 로그인은 운영자가 직접** (`supabase/vercel/gh/gcloud ... login`). 이후 비대화형 명령만 위임.
  2. **시크릿은 채팅 금지, 파일에만.** FE 번들에 비밀키(service_role·PG 키 등) 노출 금지.
  3. **파괴적 작업은 위임돼도 매번 확인** (`DROP`·테이블 삭제·prod 배포).
- ❰게이트 G0.7❱ 매트릭스 작성 + 위임 기능별 **연결 스모크 전부 통과**해야 G1 진입.

---

## G1. 기반 구축 (Foundation)
- **FE**: 프레임워크 부트스트랩 · 라우팅 · `@theme` 토큰 적용 · 공용 컴포넌트 골격 · 상태관리 셋업
- **BE**: 런타임 부트스트랩 · **시크릿 env 분리** · DB 커넥션 · 마이그레이션 도구 · `lib/`·`services/` 계층(SoC)
- **공통**: 린트·포맷·타입체크·git hook · CI 스켈레톤 · 헬스체크 엔드포인트
- **DoD**: 빈 화면 로컬 구동 + BE 헬스체크 200 + CI green.

## G2. 데이터 계층 (Data Layer) ← ERD
- ERD→스키마/마이그레이션 · **멀티테넌시: 테넌트ID 최상단** · 시드 데이터 · PII 분리·보존정책 훅
- **DoD**: 마이그레이션 재현 가능 + 데이터 격리 쿼리 검증.

## G3. 백엔드 로직 (Back End) ← API 명세서
- 명세대로 엔드포인트 구현 · **인증·인가(RBAC)** · 비즈니스 로직은 `services/`에만(H2.1.2) · 외부 API·AI 파이프라인 연동(키는 env) · 실시간(Socket) 필요 시
- **DoD**: 명세 전 엔드포인트 계약 테스트 통과.

## G4. 프론트엔드 (Front End) ← 와이어프레임
- 와이어프레임·스토리보드대로 화면 구현 · **UI↔로직 분리(H2.1.1)** · 데이터 호출은 `lib/`·`services/`에서만 · 상태관리 · 오프라인 캐시·복구
- **DoD**: 주요 User Flow 화면 전환 동작 + `design_check` G9 통과.

## G5. 디바이스·특수 연동 (Device / Special) — 해당 프로젝트만
- 하드웨어 통신(BLE/Web Bluetooth) · 푸시 · 결제(PG) · 키오스크 등 (적용성 hardware·payment·realtime 항목)
- **DoD**: 실기기/샌드박스 1회 성공 시나리오 확인.

## G6. 통합 (Integration)
- FE+BE+(HW) E2E 데이터 흐름 1차 연결 · 환경별 설정(dev/stg/prod) 분리 · 통합 스모크 테스트
- **DoD**: 대표 시나리오 1건이 화면→서버→DB→응답까지 통과.

---

## 전 작업군 공통 운영규칙
1. 작업은 **"매일 끝낼 수 있는 작은 단위"** 로 분할(TaskCreate 추적).
2. 각 산출물에 **표준 규격·필수 포함요소 + DoD 명문화**.
3. 작업 완료 시 `walkthrough.md` 갱신(H2.2.2).
4. 코드에 **요구사항 ID 태그**(refactoring)로 1단계 SRS 추적성 연결.

---

## 종료 기준
- 대표 User Flow 1건이 스모크 테스트를 통과하면 **"동작하는 초안"** 으로 보고 `pjt_start`를 종료, 이후 `pjt_end` 감사로 인계.

---

*v1.0 — SDLC 3단계 신규 표준. pptx 개발프로세스 Implementation 슬라이드 + G0~G6 구체화.*
