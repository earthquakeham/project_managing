---
description: "프로젝트 정의 표준(PDS) — /pjt_start 호출 시 사용자가 답해야 할 8그룹 32항목. 비즈니스·기능·UX·하드웨어·인프라·운영·온보딩·거버넌스 전 영역 커버."
---

# 프로젝트 정의 표준 (P_Project_Start)

---
## [Context & Connectivity]
- **Applies to**: Antigravity (`/pjt_start`)
- **Parent Rule**: [governance_principles.md](file:///Users/earthquakeham/coding/docs/antigravity/manual/governance_principles.md)
- **Referenced by Workflow**: `/pjt_start`
- **Status**: L2 프로토콜 — 프로젝트 정의 표준 PDS (v2.0 — 100% 재작성)
---

본 프로토콜은 `/pjt_start` 워크플로우가 호출 시 lazy 참조하는 정의 매트릭스이다. 프로젝트의 성격·범위를 완벽히 파악하기 위해 8그룹 32항목을 점검한다.

---

## G1. 전략 및 비즈니스 모델

| ID | 항목 |
| :--- | :--- |
| V1 | 핵심 아이덴티티 — 명확한 정의·가치 제안 |
| V2 | 수익 구조·BM — 판매·라이선스·구독 등 |
| V3 | 비용 산정 (TCO) — AI API·인프라 고정·변동비 |
| V4 | 예산·일정 — MVP·정식 오픈 목표일 |
| V5 | 성공 지표 (KPI) — 정량 목표 + 측정 기준 |
| V6 | 소유권·권리 — 코드·도메인·계정 주체 |

## G2. 기능 및 정보 설계

| ID | 항목 |
| :--- | :--- |
| F1 | 핵심 유저 여정 — 페르소나별 User Journey |
| F2 | 콘텐츠·데이터 파이프라인 — 수집·가공(AI)·검수·배포 |
| F3 | 다국어 지원 범위 — L10n 정책 |
| F4 | 특수 기능 정의 — 법규·소셜·다차원 필터 |
| F5 | 도메인 모델·ERD — 엔티티 관계 + PII 분리 |

## G3. UX/UI 및 인터랙션

| ID | 항목 |
| :--- | :--- |
| D1 | 환경 기반 테마 — 다크모드·키오스크 등 |
| D2 | 인터랙션·피드백 — 시각·청각 |
| D3 | 가독성·접근성 — 폰트 표준, 접근성 준수 수준 |
| D4 | 디자인 시스템·라이팅 — 컴포넌트 표준 + UX Writing 톤 |

→ 상세 표준: [R_Design_Standard.md](file:///Users/earthquakeham/coding/.agents/governance/R_Design_Standard.md)

## G4. 하드웨어 및 통신

| ID | 항목 |
| :--- | :--- |
| T1 | 기기 통신·제어 — BLE·Wi-Fi·혼선 방지 |
| T2 | 단말 환경·PWA — OS·브라우저, 웹 앱 최적화 |
| T3 | 실시간 데이터 — 소켓 통신, 동기화·알림 |
| T4 | 오프라인 안정성 — 로컬 캐싱·복구 시나리오 |

## G5. 데이터 및 인프라

| ID | 항목 |
| :--- | :--- |
| I1 | 데이터 격리 — 테넌트별·사용자별 격리 |
| I2 | 데이터 보존·폐기 — Retention·자동 파기 |
| I3 | 레거시 데이터 처리 — 마이그레이션·대량 업로드 |
| I4 | 클라우드 인프라 — 서버 사양·리전·확장성 |
| I5 | API·통신 표준 — REST/GraphQL + Swagger |

## G6. 운영 및 원격 관리

| ID | 항목 |
| :--- | :--- |
| S1 | 사용자 계정 계층 — 관리자·운영자·고객 RBAC |
| S2 | 중앙 관제 — 모니터링·원격 제어 |
| S3 | 유지보수·CS — 업데이트·에러 트래킹·고객 채널 |
| S4 | 결제·정산 정책 — PG·결제·취소·정산 |
| S5 | DevOps·배포 전략 — CI/CD·환경 분리·롤백 |
| S6 | 테스트·품질 게이트 — 계층별 전략·QA Gate |

## G7. 초기 자산 및 현장 측정

| ID | 항목 |
| :--- | :--- |
| A1 | 원천 데이터 — 메뉴·텍스트·이미지 |
| A2 | 미디어 소스·검수 — TTS·영상 품질 기준 |
| A3 | 환경 실측 — 소음·통신 간섭 등 |

## G8. 거버넌스 및 리스크

| ID | 항목 |
| :--- | :--- |
| G1 | 컴플라이언스 — ISMS-P·GDPR 등 |
| G2 | 리스크 매트릭스 — 위험 식별·RACI |

---

## 후속 단계

PDS 정의 완료 후:
- 폴더 구조 구성: [R_Project_Structure.md](file:///Users/earthquakeham/coding/.agents/governance/R_Project_Structure.md)
- 기술 표준 적용: [R_Technical_Standards.md](file:///Users/earthquakeham/coding/.agents/governance/R_Technical_Standards.md)
- 디자인 표준: [R_Design_Standard.md](file:///Users/earthquakeham/coding/.agents/governance/R_Design_Standard.md)

---

*v2.0 — 폐기 자산 참조 제거. Applies to 명시. 8그룹 본문 보존.*
