---
description: MCP 서버 상태 정밀 진단 및 프로세스 최적화를 통한 시스템 안정성 확보 프로토콜
---
# MCP Optimization Workflow (Intelligent System Health)

---
## [Context & Connectivity]
- **Applies to**: Antigravity 전용
- **Parent Rule**: [R_MCP_Policy.md](file:///Users/earthquakeham/coding/.agents/governance/R_MCP_Policy.md)
- **Workflow**: `/optimize_mcp`
- **Status**: MCP 상태 진단 (v1.0)
---

---
## 0. 작업 시작 전 (MUST DO)
1. **FIRST READ**: 위 `Parent Rule` file:// 링크를 Read 도구로 로드한다.
2. **CONFIRM**: 적용 표준을 사용자에게 한 줄로 확인한다.
3. **THEN START**: 본 워크플로우의 1단계로 진입한다.
---


이 워크플로우는 Antigravity의 핵심 엔진인 MCP(Model Context Protocol) 서버들의 상태를 정밀 진단하고, 중복 프로세스 제거 및 성능 최적화를 통해 시스템 안정성을 확보합니다.

## 1. MCP 상태 정밀 진단 (Diagnosis)

현재 실행 중인 모든 MCP 서버와 관련 프록시 프로세스를 스캔합니다.

// turbo
```bash
echo "--- 실행 중인 MCP 프로세스 목록 ---"
ps aux | grep -E "mcp|stitch" | grep -v grep
echo ""
echo "--- MCP 설정 디렉토리 확인 ---"
ls -R "/Users/earthquakeham/coding/MCP" 2>/dev/null
```

## 2. 문제 분석 및 보고 (Analysis & Report)

에이전트는 위 결과를 바탕으로 다음 항목을 체크하여 사용자에게 보고합니다.

- **중복 실행**: 동일한 서버(예: `stitch-mcp`, `filesystem`)가 2개 이상 떠 있는지 확인
- **좀비 프로세스**: 응답하지 않거나 비정상적으로 자원을 점유하는 프로세스 식별
- **지연 요인**: 네트워크 연결이 필요한 서버(`context7`)나 외부 앱 연동 서버(`freecad`)의 부하 상태

## 3. 사용자 피드백 및 조치 (Feedback & Action)

사용자에게 현재 상태를 요약 보고하고, 정리를 승인받으면 다음 작업을 수행합니다.

1. **프로세스 완전 초기화**:
   // turbo
   ```bash
   pkill -f mcp
   pkill -f stitch
   ```
2. **캐시 및 임시 파일 정리** (필요시):
   // turbo
   ```bash
   rm -rf "/Users/earthquakeham/coding/MCP/Stitch/node_modules/.cache" 2>/dev/null
   ```

## 4. 시스템 복구 및 검증 (Verification)

조치 후 시스템을 정상화하고 성능을 확인합니다.

> **⚠️ 중요: 조치 후 즉시 Antigravity 인터페이스를 새로고침(Refresh) 하십시오.**
> 새로고침을 통해 필요한 서버만 깨끗하게 다시 로드됩니다.

- **검증 명령**:
  // turbo
  ```bash
  echo "--- 조치 후 프로세스 상태 (비어있어야 정상) ---"
  ps aux | grep -E "mcp|stitch" | grep -v grep
  ```

## 5. 최적화 가이드 제공 (Best Practices)

- **주기적 실행**: `/optimize_mcp`를 일주일에 한 번 또는 "MCP Error" 발생 시 실행 권장
- **불필요 서버 비활성화**: 자주 사용하지 않는 서버는 설정을 통해 제거 안내
- **리소스 모니터링**: 특정 서버가 반복적으로 중복 실행되는 경우 원인 분석 보고

---

### **💡 주요 특장점**
- **중복 박멸**: "context canceled" 에러의 근본 원인인 중복 프로세스를 완벽히 제거합니다.
- **클린 스타트**: 새로고침 가이드를 통해 항상 최적의 환경에서 코딩할 수 있도록 돕습니다.
- **투명성**: 모든 진단 과정을 사용자에게 투명하게 공개하고 승인을 받습니다.
