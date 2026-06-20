---
description: 실행계획 진척(execution_plan.yaml)을 엑셀 '실행계획' 시트에 되반영하고 DoD를 검증한다. 사용자가 원할 때만 호출하는 수동 동기화.
allowed-tools: Bash, Read
---

# /plan-sync — 실행계획 → 엑셀 되반영 (수동)

## 의도
구현 중 `docs/execution_plan.yaml`(살아있는 SSoT)의 진척(status·evidence)을 **사용자가 원할 때만** 엑셀 `실행계획` 시트에 되반영하고, `done` 항목의 DoD 검증명령을 실행해 결과를 보고한다. (자동 hook은 읽기 전용 경고만 — 엑셀 쓰기는 이 명령에서만 일어난다.)

## 절차
1. 다음을 실행한다:
   ```bash
   python3 scripts/exec_plan.py sync docs/Project_Analysis.xlsx docs/execution_plan.yaml
   ```
2. 출력 해석 후 사용자에게 보고한다:
   - **drift 경고**가 있으면 = 엑셀의 구조필드를 손댔거나 yaml과 어긋난 것. 구조 변경은 G0.5 재승인(시트 수정 → `export`) 대상임을 안내한다.
   - **DoD 검증 경고**(`done인데 검증 실패`)가 있으면 = 완료 표시가 사실과 다름. 해당 단계 status를 `doing`/`blocked`로 되돌릴지 사용자에게 묻는다.
   - 경고가 없으면 진척 요약만 보고한다.
3. **엑셀이 열려 있어 저장 실패**(PermissionError)하면, 엑셀을 닫고 다시 `/plan-sync` 하도록 안내한다. (조용히 넘기지 않는다.)

## 주의
- 이 명령은 **yaml → 엑셀** 단방향 되반영이다. 엑셀에서 진척을 직접 고치지 말 것(되반영 시 덮어쓰임).
- 구조필드(업무항목·기술노선·DoD·검증·요구사항ID) 변경은 이 명령이 아니라 `export`(엑셀=주인) 흐름으로 처리한다.
