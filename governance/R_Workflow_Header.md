# 워크플로우 헤더 표준 (R_Workflow_Header.md)

---
## [Context & Connectivity]
- **Applies to**: Antigravity (모든 L2·L4 자산)
- **Parent Rule**: [governance_principles.md](file:///Users/earthquakeham/coding/docs/antigravity/manual/governance_principles.md)
- **Referenced by Workflow**: `/audit_docs`, `/skill_audit`
- **Status**: L2 룰 — 일관 헤더 강제 표준 (v1.1 — Applies to 추가)
---

본 룰은 모든 워크플로우·스킬·정책 문서에 **일관된 헤더 템플릿**을 강제한다. P1 결과 — 일부 문서에만 헤더가 있고 다른 문서엔 없는 불일치 발견.

---

## 1. 필수 헤더 템플릿

```markdown
---
description: "<한 줄 요약 + 트리거 조건>"
---

# <제목>

---
## [Context & Connectivity]
- **Parent Rule**: <file:// 링크 또는 "—">
- **Workflow**: `/이름` (해당 시)
- **Status**: <분류, 버전, 마지막 갱신>
---

<본문>
```

## 2. 각 필드 정의

| 필드 | 의미 | 예시 |
| :--- | :--- | :--- |
| `description` | YAML frontmatter — 스킬·워크플로우 디스커버리용 | `"현재 저장소의 변경 사항을 분석하여 시맨틱 커밋 수행"` |
| `Parent Rule` | 상위 정책 file:// 링크 | `[R_Technical_Standards.md](file:///...)` |
| `Workflow` | 이 문서가 묶이는 슬래시 명령 | `/pjt_start`, `/git_commit` |
| `Status` | 분류 + 버전 + 갱신일 | `프로젝트 아키텍처 표준 (v1.1)` |

## 3. 적용 대상

| 자산 종류 | 헤더 강제 | 비고 |
| :--- | :---: | :--- |
| L1 글로벌 룰 | ❌ | 단일 파일이라 헤더 불필요 |
| L2 정책 (Rule/Protocol/Audit) | ✅ | 모든 R_*·P_*·A_* 파일 |
| L4 워크플로우/커맨드 (`~/.claude/commands/*.md`) | ✅ | 모든 슬래시 명령 본문 |
| L3 스킬 (`SKILL.md`) | ⚠ | frontmatter `description` 필수, Context 섹션 선택 |
| L5 훅 스크립트 | ❌ | 코드 파일. 별도 README가 동일 역할 |

## 4. 검증 — 자동 점검 가능 항목

- [ ] frontmatter `description` 존재
- [ ] `## [Context & Connectivity]` 섹션 존재
- [ ] `Parent Rule` 링크가 유효 (깨진 file:// 검출)
- [ ] `Status` 필드 존재

→ `/audit_docs` 워크플로우가 위 4항목을 자동 점검.

## 5. 적용 현황 (실측)

> 헤더 적용 현황은 정적 표로 박제하지 않고 `/audit_docs`가 실측한다 (R_Citation_Hygiene §5 — stale 방지).

| 항목 | 값 |
| :--- | :--- |
| L2 정책 `[Context & Connectivity]` 보유 | 11/11 |
| L4 커맨드 frontmatter `description` 보유 | 13/13 |
| 측정일 | 2026-06-01 (⚙️ 자동) |

측정 명령:
```bash
grep -L "Context & Connectivity" ~/.agents/governance/*.md   # 누락 출력(공란이면 전부 보유)
grep -L "^description:" ~/.claude/commands/*.md
```

---

*Last Updated: 2026-06-01 (v1.2 — §5 stale 갭 표 → 실측 현황 전환, L4 커맨드 표기, /audit_docs 개명 반영)*
