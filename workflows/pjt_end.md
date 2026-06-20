---
description: "프로젝트 완료 및 품질 점검 (기준 문서 기반 최종 감사)"
---

# 🏁 Project End Workflow (`/pjt_end`)

---
## [Context & Connectivity]
- **Applies to**: Antigravity
- **Parent Rule**: [A_Design_Quality.md](file:///Users/earthquakeham/coding/.agents/governance/A_Design_Quality.md)
- **Workflow**: `/pjt_end`
- **Status**: 프로젝트 종료 점검 (v1.0)
---

---
## 0. 작업 시작 전 (MUST DO)
1. **FIRST READ**: 위 `Parent Rule` file:// 링크를 Read 도구로 로드한다.
2. **CONFIRM**: 적용 표준을 사용자에게 한 줄로 확인한다.
3. **THEN START**: 본 워크플로우의 1단계로 진입한다.
---


이 워크플로우는 프로젝트 종료 시점에 설정된 표준과 요구사항이 모두 충족되었는지 최종적으로 점검하고 보고하기 위한 프로세스입니다.

---

## 1. 기준 문서 지정 요청 (Request Reference)

에이전트는 프로젝트 점검의 척도가 될 다음 4가지 기준 문서 또는 해당 문서들이 포함된 폴더 경로를 사용자에게 요청합니다.

1.  **SDLC 1단계 기준 문서**: 초기 기획 및 전략 수립 단계의 요구사항 정의서.
2.  **SDLC 2단계 기준 문서**: 상세 설계 및 기능 정의서.
3.  **Project_Standard_Design**: 디자인 시스템 및 UI/UX 표준 가이드라인.
4.  **Project_Standard_Hierarchy**: 폴더 구조 및 프로젝트 아키텍처 관리 표준.
5.  **네이밍 표준**: 프로젝트 `CLAUDE.md`의 "네이밍 표준" 섹션(`/pjt_start` 2-0 산출물 — 자동 탐색).

**관리 수준 로드 (`docs/rigor.yaml`)**: `/pjt_start`가 확정한 7축 수준을 읽어 **감사 깊이를 결정**한다 — `off`=제외, `light`=④검사만, `standard`/`full`=전수. 파일 없는 구 프로젝트는 "rigor 미수립"으로 보고하고 전 축 standard 간주(감점 아님). **`off`였으나 구현상 중요해진 축**(예: 보안 off인데 인증 코드 존재)은 `⚠️ 수준 과소`로 경고한다.

> [!TIP]
> 개별 파일의 경로를 지정하거나, 위 문서들이 모두 포함된 상위 폴더 경로 하나를 제공할 수 있습니다.

---

## 2. 분야별 정밀 점검 (Project Audit)

지정된 기준 문서가 확보되면, 에이전트는 다음 4가지 분야에 대해 프로젝트 전수 조사를 수행합니다.

### 2.1 기기 및 환경 적합성 (SDLC 1단계 기준)
- 초기 전략에 명시된 하드웨어 환경, 기기 제어 로직, 핵심 서비스 의도가 실제 코드에 구현되었는지 확인합니다.

### 2.2 기능 명세 준수성 (SDLC 2단계 기준)
- 상세 요구사항에 포함된 모든 기능(카탈로그, 오디오 재생, 실시간 주문 등)의 구현 여부와 동작 무결성을 점검합니다.

### 2.3 디자인 표준 일관성 (Design Standard 기준)
- ⑴ **G1~G8 보편 품질**: 토큰 사용 여부, 레이아웃 유동성, 컴포넌트 일관성 등 디자인 규칙 준수 여부를 감사(Audit)합니다.
- ⑵ **G9 방향성 충실도**: `design_report.md`의 `방향성 브리프` 포인터 대비 토큰·컴포넌트 일치 여부(포인터 없으면 "브리프 미수립"으로 보고).
- ⑶ **토큰 강제 가드 생존**: `/design_apply`가 설치한 lint 가드가 build/CI에 물려 작동하는지 임의값 probe로 1회 재현(미작동·연결 해제면 **"종료 불가"** 사유). 위 3종은 `/design_check`로 위임 가능.

### 2.4 구조 및 관리 무결성 (Hierarchy Standard 기준)
- 폴더 계층 구조, 관심사 분리, 파일 모듈화 상태가 아키텍처 표준을 따르고 있는지 확인합니다.

### 2.5 네이밍 일관성 (Naming Standard 기준)
- 전수 검출 5종: ⑴동일 계층 스타일 혼용(폴더·파일) ⑵언어 관례 위반(py `camelCase` 함수·JS `snake_case` 함수 등) ⑶접두 충돌(`A` vs `A3D`) ⑷용어집 위반(동의어 혼용) ⑸자산 패턴 위반.
- 표준 섹션이 없는 구 프로젝트는 "표준 미확정"으로 보고하고 소급 확정을 권고합니다(감점 아님). 결과는 최종 판정에 반영합니다.

### 2.6 실행계획 완수 (`/pjt_start` G0.5/G0.7 산출물)
- `docs/execution_plan.yaml`이 있으면: ⑴전 항목 `status=done` ⑵`method=auto` 항목의 DoD 검증명령 통과(`scripts/exec_plan.py sync`/`check`) ⑶`manual` 항목 판정 근거 ⑷G0.7 프로비저닝(`docs/provisioning.md`) 연결 스모크 충족.
- 미완 단계가 있으면 **"종료 불가"** 사유로 보고. 파일이 없는 구 프로젝트는 "실행계획 미수립"으로 보고(감점 아님).

### 2.7 7축 관리 감사 (rigor 수준별 — `docs/rigor.yaml` 따름)
각 축을 확정 수준만큼 감사한다(`off`=제외, `light`=검사만, `standard`/`full`=전수 + 가드 생존).
- **②디자인** → `/design_check`(2.3) · **⑥보안** → `/security_check`(OWASP/STRIDE/시크릿/가드 생존).
- **③DB** → db_guard 생존 + 무결성(테넌트 격리·백업·PII) · **④아키텍처** → arch_guard 생존(경계·순환) · **⑤API** → api_guard 생존(계약) · **⑦테스트** → test_guard 생존(커버리지).
- **①IA·UX** → 흐름 도달성·미연결 라우트(light). 가드 미작동·`off`였으나 중요해진 축은 `종료 불가`/`⚠️ 수준 과소`로 보고.

---

## 3. 최종 결과 보고 (Final Report)

점검 완료 후, 4개 분야별로 다음 내용을 포함하여 요약 보고합니다.

- **준수 항목**: 기준을 완벽히 충족하는 부분.
- **미흡 항목**: 보완이나 수정이 필요한 부분 및 구체적인 사유.
- **최종 판정**: 프로젝트 종료 가능 여부에 대한 에이전트의 종합 의견.

---

## 🧹 Cleanup
- `rm -f "/Users/earthquakeham/coding/pjt_end_plan.md"`
