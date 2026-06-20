# MCP 도입 정책 (R_MCP_Policy.md)

---
## [Context & Connectivity]
- **Applies to**: Antigravity (MCP는 도구 무관 표준)
- **Parent Rule**: [governance_principles.md](file:///Users/earthquakeham/coding/docs/antigravity/manual/governance_principles.md)
- **Referenced by Workflow**: `/optimize_mcp`
- **Status**: L2 룰 — MCP 서버 도입·운영 기준 (v1.1 — Applies to 추가)
---

본 룰은 MCP(Model Context Protocol) 서버를 **언제 도입하고 언제 도입하지 않을지** 결정하는 기준을 정의한다.

---

## 1. MCP의 적절한 사용처

| 적합 | 이유 |
| :--- | :--- |
| **외부 서비스 통합** (GitHub, Linear, Notion 등) | API 추상화 + 인증 관리 |
| **반복되는 외부 데이터 조회** (DB, 파일 시스템 큰 트리) | 매 호출 효율 |
| **상태 있는 외부 도구** (지속 세션·캐시) | 무상태 도구로는 어려움 |
| **외부 시스템 권한 분리** | 시크릿·토큰 격리 |

## 2. MCP가 부적절한 경우

| 부적합 | 대신 |
| :--- | :--- |
| 일회성 파일 조작 | Bash 도구 직접 사용 |
| 단순 텍스트 변환 | 스킬 또는 워크플로우 |
| 한 번 쓰는 외부 API | WebFetch·curl로 충분 |
| 디버깅·테스트 임시 | MCP 만들지 말고 즉석 처리 |

→ MCP는 **상시 통합 + 빈도 높음** 조건 모두 충족 시에만.

## 3. MCP 도입 결정 플로우

```
이 외부 서비스를 자주 쓰는가?
  ├─ No  → MCP 만들지 말 것
  └─ Yes → 공식 MCP 서버가 있는가?
       ├─ Yes → 공식 사용 (마켓플레이스 통해)
       └─ No  → 자작 MCP 빌드 vs API 직접 호출 비교
            └─ 자작 가치 충분 시 mcp-builder 스킬로 작성
```

## 4. 본 머신 현재 MCP 일람

| 서버 | 출처 | 용도 | 활성 |
| :--- | :--- | :--- | :---: |
| `notebooks` | Google Antigravity datacloud 확장 번들 | Jupyter notebook 통합 | ✅ Antigravity |
| `visualization` | Google Antigravity datacloud 확장 번들 | 시각화 통합 | ✅ Antigravity |
| (자작 MCP) | — | 없음 | — |

→ **외부 제공 2개만**. 자작 MCP 없음.

## 5. 자작 MCP 후보 (선택)

| 후보 | 도입 가치 |
| :--- | :---: |
| `governance-mcp` (자산 정합성 자동 점검) | ⚠ 워크플로우로도 충분 |
| `local-files-mcp` | ⚠ Bash·Read로 충분 |
| `git-history-mcp` | ⚠ git CLI로 충분 |

→ 현재 자작 MCP가 시급한 것 없음. **무리하게 만들지 않음.**

## 6. MCP 보안 표준

| 항목 | 표준 |
| :--- | :--- |
| 시크릿 위치 | 환경변수 또는 OS keychain. `mcp_config.json`에 평문 금지 |
| 권한 최소화 | MCP가 접근하는 외부 권한은 필요 최소 |
| 정기 점검 | `/optimize_mcp` 워크플로우로 분기별 점검 |
| 미사용 MCP | 즉시 제거 (토큰·메모리 누수 방지) |

## 7. Anti-pattern

| 패턴 | 문제 |
| :--- | :--- |
| 안 쓰는 MCP 등록 유지 | 시스템 프롬프트에 도구 노출 → 토큰 누수 |
| 시크릿을 `mcp_config.json`에 평문 | 깃 커밋 시 유출 위험 |
| MCP가 다른 MCP를 호출 | 디버깅 어려움 |
| "있으면 좋아 보이는" 자작 MCP | 사용 빈도 미달 시 그냥 부담 |

---

*Last Updated: 2026-05-22 (v1.0 — 신규)*
