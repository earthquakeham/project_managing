---
description: "Python·환경·시각화·보안 기술 표준. 모든 프로젝트에서 일관 적용. 워크플로우 다수가 lazy 참조."
---

# 기술 표준 (R_Technical_Standards)

---
## [Context & Connectivity]
- **Applies to**: Antigravity (도구 무관 기술 표준)
- **Parent Rule**: [governance_principles.md](file:///Users/earthquakeham/coding/docs/antigravity/manual/governance_principles.md)
- **Referenced by Workflow**: `/pjt_start`, `/refactoring`, `/git_commit`, `/git_push`, `/gitignore`
- **Status**: L2 정책 — 핵심 기술 표준 (v4.0 — 100% 재작성, 폐기 자산 분리)
---

본 표준은 도구·언어·환경 측면의 핵심 기준을 정의한다. L1 글로벌 룰에 인라인하지 않고 lazy 참조한다 (원칙 #1).

---

## 1. Python 환경

| 항목 | 표준 | 근거 |
| :--- | :--- | :--- |
| 가상환경 도구 | **`uv`** 단일 사용 | 빠른 설치, lockfile 일관 |
| 가상환경 폴더명 | **`.venv`** 통일 | 도구 무관 표준 |
| 의존성 관리 | **루트 `requirements.txt` 단일 파일** | 하위 individual requirements 금지 |
| 신규 패키지 도입 | `requirements.txt` 갱신 + 사용자 알림 | 가시성 |

→ 기존 환경이 있으면 재사용 (재생성 금지).

## 2. 데이터 시각화

| 항목 | 표준 |
| :--- | :--- |
| Matplotlib 한글 | **`koreanize-matplotlib`** 임포트 필수 |
| Seaborn 전역 스타일 | **`sns.set()` 금지** — 명시적 스타일링 |
| 시각화 출력 | 백그라운드 렌더 시 한글 폰트 검증 |

## 3. 커밋 표준

| 항목 | 표준 |
| :--- | :--- |
| 메시지 형식 | **`YYYY-MM-DD: [tag]: [message]`** |
| 허용 태그 | `feat`, `fix`, `docs`, `refactor`, `chore`, `test`, `perf`, `style` |
| 강제 메커니즘 | `/git_commit` 워크플로우 |

## 4. 보안

| 항목 | 표준 | 강제 |
| :--- | :--- | :--- |
| 시크릿 관리 | API 키·비밀번호·토큰은 **환경변수** | `/gitignore` 워크플로우 + 모델 자제 |
| 신규 패키지 도입 | 공개 후 7일 미경과 패키지 차단 | 모델 자제 |
| `.gitignore` | `.env`, `*.pem`, `*.key` 등 시크릿 패턴 필수 | `/gitignore` 워크플로우 |

## 5. 소통·문서화

| 항목 | 표준 | 위치 |
| :--- | :--- | :--- |
| 답변·계획·주석 | **한국어** | L1 가드레일에 인라인. 본 룰은 위임만 |
| 사전 계획 | `_plan.md` Shadow Plan | L1 도구 운영 섹션 |

---

## 6. 워크플로우 매핑

| 표준 영역 | 강제 워크플로우 |
| :--- | :--- |
| Python·`uv`·`.venv` | `/pjt_start`, `/refactoring` |
| 시각화 (한글·Seaborn) | `/refactoring` |
| 커밋 형식 | `/git_commit`, `/git_push` |
| 시크릿 | `/gitignore` |

→ Antigravity는 hook 미지원으로 모델 자제 + 워크플로우 본문 지시에만 의존.

---

## 7. Anti-pattern

| 패턴 | 문제 |
| :--- | :--- |
| 하위 프로젝트에 개별 `requirements.txt` | 의존성 분기 → 충돌 가능성 |
| `sns.set()` 전역 호출 | 다른 시각화 코드의 스타일 오염 |
| 시크릿을 코드에 평문 | 깃 커밋 시 영구 기록 |
| 매직 넘버 산재 | 변경 시 누락 위험 |

---

*v4.0 — 본문 100% 재작성. 강제 메커니즘 매핑 표 추가. 도구별 적용성 명시.*
