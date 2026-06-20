# project_managing — AI 기반 프로젝트 관리 거버넌스 시스템

> 새 프로젝트의 **시작(분석·설계·구현 초안)부터 종료(전수 감사)까지**를 두 오케스트레이터(`pjt_start`·`pjt_end`)가 진행하고, 프로젝트를 **7개 관리축**으로 나눠 각 축을 **5단계 절차**로 운영하는 거버넌스 자산 모음입니다.
> *(스냅샷 — 작성자 로컬 환경의 일회성 export. 문서 내 `file:///Users/...` 링크는 작성자 로컬 경로입니다.)*

---

## 1. 전체 프로세스

### SDLC 6단계 (원천 개념 — `개발프로세스.pptx`)
분석(Analysis) → 설계(Design) → 구현(Implementation) → 검증(Testing) → 배포(Deployment) → 유지보수(Maintenance)

### 오케스트레이션
```
/pjt_start  ─ 분석(요구사항정의서·게이트1) → rigor 수준 확정 → 설계(5종) → 구현 초안(G0~G6)
     │
     ▼ (동작하는 1차 MVP)
/pjt_end    ─ 5대 기준 + 7축 전수 감사 → 종료 가능 여부 판정
```

### 7개 관리축 × 5단계 절차
프로젝트를 **7축**(IA·UX / 디자인 / 데이터(DB) / 아키텍처 / API 계약 / 보안 / 테스트)으로 보고,
각 축을 **5단계**로 운영: ① 의도파악 → ② 생성 → ③ 진행중 강제(가드) → ④ 검사 → ⑤ 보완.

- **전용 스킬은 디자인·보안 2축만**(`*_apply`/`*_check` — 5단계 완전체).
- 나머지 5축은 **강제 가드 템플릿 + pjt 흡수**("값 하는 곳에만" 원칙, 3단계).
- 단일 정본: [`governance/R_Management_Axes.md`](governance/R_Management_Axes.md) (7축 크로스워크).

### rigor 수준 (관리 깊이 — 대화로 결정)
`pjt_start` 시작 시 AI가 프로젝트 성격(applicability)으로 축별 수준을 **제안**하고 사용자가 **차별 선택**한다:
| 수준 | 적용 | 의미 |
|---|---|---|
| `off` | 없음 | 해당 없음 |
| `light` | ④검사만 | 끝에 한 번 |
| `standard` | ①②④⑤ | 생성·검사·보완 |
| `full` | +③강제 | 가드를 CI에 물려 위반 자동 차단 |

→ 확정본은 `docs/rigor.yaml`([템플릿](templates/rigor.template.yaml))에 기록, 5단계 적용 깊이를 게이트.

---

## 2. 디렉터리 구조 & 파일 역할

### `workflows/` — 실행 절차(스킬)
| 파일 | 역할 |
|---|---|
| `pjt_start.md` | **오케스트레이터(시작)** — 분석→rigor→설계→구현 초안 |
| `pjt_end.md` | **오케스트레이터(종료)** — 5대 기준 + 7축 감사·종료 판정 |
| `design_apply.md` / `design_check.md` | **디자인 축** — 토큰·컴포넌트·가드 생성 / G1~G9 검증 |
| `security_apply.md` / `security_check.md` | **보안 축** — STRIDE 위협모델·통제 생성 / OWASP·STRIDE 감사 |
| `refactoring.md` | 관측 동작 보존 리팩터링(6원칙·명명된 변환·두 모자) |
| `audit_docs.md` | 문서·거버넌스 정합성 감사 |
| `skill_audit.md` | 스킬·커맨드 자산 점검 |
| `git_commit.md` / `git_push.md` / `gitignore.md` | Git 운영(시맨틱 커밋·버저닝·.gitignore) |
| `optimize_mcp.md` / `optimize_space.md` | MCP 서버·작업공간 정리 |

### `governance/` — 표준(정책, L2 SSoT)
| 파일 | 역할 |
|---|---|
| `R_Management_Axes.md` | **7축×5단계 크로스워크 정본** |
| `R_Implementation_Build.md` | 구현 단계 표준(G0~G6, 진입게이트·프로비저닝) |
| `R_Project_Structure.md` | 폴더·아키텍처 구조 표준(Type A/B) |
| `R_Design_Build.md` / `R_Design_Standard.md` / `A_Design_Quality.md` | 디자인 생성·검증 표준(G1~G9 체크리스트) |
| `R_Security_Standard.md` | 보안 표준(STRIDE·OWASP·통제) |
| `R_Technical_Standards.md` | 기술 표준(Python·환경·시각화·보안) |
| `R_Token_Budget.md` / `R_Workflow_Header.md` / `R_Citation_Hygiene.md` | 자산 분량·헤더·정량 인용 표준 |
| `P_Task_Tracking.md` / `P_Project_Start.md` | 작업 추적·프로젝트 DNA |

### `templates/` — 벤더링 산출물(프로젝트에 복사·적응)
| 파일 | 역할 |
|---|---|
| `rigor.template.yaml` | **7축 관리수준 매트릭스** 스키마 |
| `design_guard.config.md` | 디자인 토큰 강제(ESLint·Stylelint) |
| `security_guard.config.md` | 보안 강제(SCA·시크릿 스캔·SAST) |
| `db_guard.config.md` | DB 강제(마이그레이션·테넌트 격리) |
| `api_guard.config.md` | API 강제(계약 테스트) |
| `test_guard.config.md` | 테스트 강제(커버리지 게이트) |
| `arch_guard.config.md` | 아키텍처 강제(레이어 경계·순환) |
| `settings.local.json.tmpl` 외 | 프로젝트 초기 설정 |

### `tools/` — 엔진(스크립트)
| 파일 | 역할 |
|---|---|
| `gen_analysis_xlsx.py` / `parse_analysis_xlsx.py` | 요구사항정의서(엑셀) 생성·파싱 |
| `exec_plan.py` | 실행계획(yaml↔엑셀) 동기화 |

### `개발프로세스.pptx`
SDLC 정의 + 7축×5단계 관리 체계 + rigor 대화 개념을 정리한 **원천 프레젠테이션**.

---

## 3. 사용 흐름 (요약)
1. `/pjt_start <경로>` → 사전질문 → **rigor 수준 제안·확정** → 요구사항정의서 → 게이트1
2. 설계 5종 + 축별 생성(`design_apply`·`security_apply`)·가드 벤더링 → 게이트2
3. 구현 초안(G0~G6) → 동작하는 1차 MVP
4. `/pjt_end` → 5대 기준 + **7축 감사**(축별 rigor 수준·가드 생존) → 종료 판정

---

*일회성 스냅샷 · 2026-06-20*
