---
description: "스킬 자산 정합성 점검 — description 품질, 트리거 조건 명확성, 중복, 누락된 SKILL.md 검출"
---

# Skill Audit Workflow (`/skill_audit`)

---
## [Context & Connectivity]
- **Applies to**: Antigravity (메타)
- **Parent Rule**: [R_Workflow_Header.md](file:///Users/earthquakeham/coding/.agents/governance/R_Workflow_Header.md)
- **Workflow**: `/skill_audit`
- **Status**: 스킬 자산 정합성 점검 메타 워크플로우 (v1.0 — 신규)
---

---
## 0. 작업 시작 전 (MUST DO)
1. **FIRST READ**: 위 `Parent Rule` file:// 링크를 Read 도구로 로드한다.
2. **CONFIRM**: 적용 표준을 사용자에게 한 줄로 확인한다.
3. **THEN START**: 본 워크플로우의 1단계로 진입한다.
---

본 워크플로우는 Antigravity의 스킬 자산을 점검한다. description 품질·트리거 조건·중복·누락을 자동 검출.

## 1. 점검 대상

| 위치 | 도구 |
| :--- | :--- |
| `~/.gemini/antigravity/skills/` | Antigravity (사용자 영역) |
| `~/.gemini/config/skills/` | Antigravity (시스템 매니페스트 봉인 — 읽기만) |
| `~/.gemini/config/plugins/*/skills/` | Antigravity (플러그인 번들) |

## 2. 점검 항목

### 2.1 SKILL.md 존재
- [ ] 각 스킬 폴더에 `SKILL.md` 존재
- [ ] frontmatter `name`·`description` 필드 존재

### 2.2 description 품질
- [ ] description이 **언제 트리거되는지** 명확히 명시 (단순 기능 설명만 X)
- [ ] 길이 500자 이하 (너무 길면 트리거 과민)
- [ ] **TRIGGER·SKIP** 조건 명시 (Anthropic 권장 형식)

### 2.3 중복 검출
- [ ] 두 도구에서 동일 이름 스킬이 있고 콘텐츠가 다른 경우 식별
- [ ] 한 도구 안에 거의 같은 description 가진 스킬 식별

### 2.4 트리거 충돌
- [ ] 사용자 입력 한 줄에 여러 스킬이 동시 트리거되는 description 패턴 식별

## 3. 실행 절차

### Step 1: 스킬 인벤토리
```bash
find ~/.gemini -name "SKILL.md" -not -path "*/cache/marketplaces/*"
```

### Step 2: description 추출·비교
각 SKILL.md의 frontmatter에서 `description` 추출 → 정렬·중복 비교.

### Step 3: 매니페스트 검증 (Antigravity 시스템 스킬만)
```bash
cat ~/.gemini/config/skills/.datacloud_skills_manifest
```
→ 매니페스트 등록 vs 실제 폴더 존재 비교.

### Step 4: 보고서 작성
중복 그룹·품질 미달·매니페스트 불일치를 `docs/skill_audit_report.md`에 기록.

## 4. 자동 수정 가능 항목

| 항목 | 자동 가능 여부 |
| :--- | :---: |
| description 형식 표준화 | ⚠ 사용자 승인 |
| 중복 스킬 제거 | ⚠ 어느 사본을 남길지 사용자 결정 |
| frontmatter 보정 | ✅ |

## 5. 본 머신 현재 스킬 일람 (참고)

| 그룹 | 개수 |
| :--- | :--- |
| Antigravity 자작 (한국어) | 2 (antigravity-design-standard, antigravity-python-master) |
| Antigravity Anthropic 미러 | 13 (claude-api, mcp-builder, skill-creator, internal-comms 제거 후) |
| Antigravity 시스템 (GCP 등) | 19 (매니페스트 봉인) |
| Antigravity 플러그인 번들 | ~55 (Firebase, Chrome DevTools, Science 등) |

---

*Last Updated: 2026-05-22 (v1.0 — 신규 메타 워크플로우)*
