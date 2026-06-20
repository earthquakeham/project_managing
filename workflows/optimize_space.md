---
description: "폴더별 불필요 파일 정리 및 시스템 무결성(머지 충돌, 가시성) 지능형 검증 워크플로우"
---

# 지능형 시스템 공간 및 무결성 최적화 (optimize_space v3.3)

이 워크플로우는 소음(Noise) 파일을 제거하는 단순 클린업을 넘어, **머지 충돌 탐지, 워크플로우 가시성 검증 및 동기화 서비스 간섭 분석**을 통해 에이전트 시스템이 최상의 상태로 작동하도록 보장하는 지능형 유지보수 도구입니다.

---
## [Context & Connectivity]
- **Applies to**: Antigravity
- **Parent Rule**: [R_Project_Structure.md](file:///Users/earthquakeham/coding/.agents/governance/R_Project_Structure.md), [R_Technical_Standards.md](file:///Users/earthquakeham/coding/.agents/governance/R_Technical_Standards.md)
- **Workflow**: `/optimize_space`
- **Status**: 시스템 환경 최적화 표준 (v3.3)
---

---
## 0. 작업 시작 전 (MUST DO)
1. **FIRST READ**: 위 `Parent Rule` file:// 링크를 Read 도구로 로드한다.
2. **CONFIRM**: 적용 표준을 사용자에게 한 줄로 확인한다.
3. **THEN START**: 본 워크플로우의 1단계로 진입한다.
---

## 1. 대상 폴더 확인 및 계층 보호 (Path & Safety)

1. 사용자에게 최적화할 폴더 경로를 질문합니다.
2. **계층 보호 정책 (Hierarchy Protection)**: 
   - **기본 원칙**: 지정된 폴더와 그 하위의 **모든 폴더 및 파일**을 대상으로 전수 조사를 수행하는 것이 기본입니다.
   - **예외적 제한**: 오직 지정된 폴더가 **워크스페이스 최상위 루트(`/Users/earthquakeham/coding`)**인 경우에만, 하위 프로젝트 폴더(`Projects/`, `Learning/`, `Temporary/` 등) 내부로의 정밀 청소 진입을 제한하고 루트 레벨 및 시스템 설정 파일 위주로 처리합니다.

## 2. 정밀 스캔 및 소음 탐지 (Deep Scan)

지정된 범위 내에서 다음 카테고리를 전수 조사합니다.

1. **자동 생성 소음 (Auto Noise)**:
   - 언어별 캐시(`__pycache__`, `.pytest_cache`), 로그 파일(`*.log`), 시스템 불순물(`.DS_Store`) 등
2. **임시 및 검증용 부산물 (Temp Artifacts)**:
   - 작업 후 남겨진 `test_*.py`, `debug_*.py`, `tmp_*.py`, `*copy.py` 및 각종 `*_plan.md` 파일들
3. **중복 사본 및 시스템 노이즈 (Duplicates & System Noise)**:
   - 구글 드라이브 동기화 사본(`* 2.*`, `* (1).*` 등)
   - **강화**: 루트 레벨의 불필요한 `node_modules` (하위 프로젝트 외부에 존재하는 경우) 및 구버전 시스템 흔적 스캔

## 3. 시스템 무결성 및 동기화 간섭 검증 (Integrity & Sync Check)

프로젝트의 정상 작동과 에이전트의 가시성을 방해하는 치명적인 요소들을 탐지합니다.

1. **머지 충돌 탐지 (Merge Conflict detection)**:
   - 핵심 설정 파일(`.gitignore`, `GEMINI.md`, `.agents/governance/*.md`) 내부에 `<<<<<<<`, `=======`, `>>>>>>>` 마커가 존재하는지 확인합니다.
2. **워크플로우 가시성 검증 (Workflow Visibility Check)**:
   - 글로벌 저장소(`~/.gemini/antigravity/global_workflows/`) 내의 모든 마크다운 파일이 Antigravity 시스템 인식에 필수적인 `description` 프런트매터를 포함하고 있는지 검증합니다.
3. **동기화 서비스 간섭 탐지 (Sync Interference Detection)**:
   - 2단계에서 중복 사본이 발견될 경우, `ps` 명령어를 통해 실행 중인 동기화 프로세스(`bird`, `cloudd`, `Google Drive` 등)를 점검하여 원인을 분석합니다.
4. **계층 구조 무결성 검증 (Package Hierarchy Check)**:
   - 모든 `package.json`의 `workspaces` 설정이 현재 폴더보다 상위(Parent) 또는 외부 경로를 가리키고 있는지 확인하여, 의도치 않은 루트 오염 및 중복 생성을 방지합니다.
5. **루트 상태 변동 보고 (Root Drift Tracking)**:
   - 대상 폴더가 절대 경로 `/Users/earthquakeham/coding`인 경우, 미리 정의된 **'정상 상태 스냅샷'**과 대조합니다. (MCP 등 삭제된 항목의 재생성 여부 감시)

## 4. 스마트 설정 보완 제안 (Smart Suggestion)

1. **.gitignore 최적화**: 기술 스택 분석을 통해 누락된 무시 규칙을 제안합니다.
2. **문제 해결 제안**: 탐지된 머지 충돌이나 계층 구조 위반에 대해 즉각적인 해결 방안을 제시합니다.

## 5. 사용자 승인 기반 실행 (Action)

사용자가 승인한 항목에 대해 다음 작업을 수행합니다.
- 승인된 소음 파일 및 부산물의 **즉각적인 영구 삭제**
- 설정 파일 내 머지 충돌 시각화 및 해결 지원
- `.gitignore` 자동 업데이트

## 6. Antigravity 시스템 최적화 (System Reset)

1. **상태 진단**: `~/.gemini/antigravity/` 내의 대규모 로그 및 세션 데이터를 체크합니다.
2. **시스템 리셋**: 사용자가 승인하면 최신 수리 스크립트를 실행하여 캐시를 초기화하고 성능을 회복합니다.

// turbo
```bash
bash /Users/earthquakeham/coding/Scripts/repair_antigravity.sh
```

## 7. 최종 보고 및 이력 기록 (Finalize)

1. 정리 및 수리된 내역을 요약 보고합니다.
2. `/git_commit` 워크플로우를 호출하여 "cleanup: intelligent system optimization and integrity restoration (v2.4)" 메시지로 기록합니다.

## 8. 워크플로우 관련 임시 파일 정리 (Auto Cleanup)

워크플로우 수행 중 생성된 전용 기획 문서(`optimize_space_plan.md` 등)를 자동 삭제합니다.

// turbo
```bash
rm -f "/Users/earthquakeham/coding/optimize_space_plan.md" "/Users/earthquakeham/coding/optimize_space.md_plan.md"
```

---
*Last Updated: 2026-05-04 (v3.3 - Regularization & Path Sync with .agents)*
