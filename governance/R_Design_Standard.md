---
description: "프리미엄 UI/UX 디자인 표준 9그룹(G1~G9). G1~G8 보편 품질 + G9 방향성 충실도. /design_check이 lazy 참조해 검증·강제."
---

# 디자인 시스템 및 UI 표준 (R_Design_Standard)

---
## [Context & Connectivity]
- **Applies to**: Antigravity (`/design_check`)
- **Parent Rule**: [governance_principles.md](file:///Users/earthquakeham/coding/docs/antigravity/manual/governance_principles.md)
- **Referenced by Workflow**: `/design_check`, `/pjt_start`, `/pjt_end`
- **Audit Sheet**: [A_Design_Quality.md](file:///Users/earthquakeham/coding/.agents/governance/A_Design_Quality.md)
- **Status**: L2 정책 — 디자인 표준 (v2.0 — 100% 재작성, 폐기 자산 참조 제거)
---

본 표준은 프로젝트의 시각적 무결성과 프리미엄 사용자 경험을 보장한다. 모든 UI/UX 작업은 본 표준을 lazy 참조한다 — L1 글로벌 룰에 인라인하지 않는다 (원칙 #1, #6).

본 문서는 **설계 가이드(어떻게 만드는가)** 의 정본이다. **실행 체크리스트(무엇을 전수 점검하는가)의 정본은 [A_Design_Quality.md](file:///Users/earthquakeham/coding/.agents/governance/A_Design_Quality.md) §0-1**(`[ID n-m]`)이며, `/design_check` 4단계가 이를 단일 기준으로 적용한다. G↔ID 매핑은 A_Design_Quality 상단을 따른다.

검증 절차: 9그룹(G1~G9)을 순차 점검. **G1~G8 = 보편 품질**, **G9 = 방향성 충실도**(브리프 반영). 각 항목은 **설계 가이드**(어떻게 만드는가) + **감사 포인트**(제대로 됐는가) 쌍으로 구성.

---

## G1. 디자인 원칙 및 토큰

| ID | 설계 가이드 | 감사 포인트 |
| :--- | :--- | :--- |
| G1.1 | 모든 스타일(색상·간격 등)은 **토큰**으로 관리. 하드코딩 배제 | 색상 코드·고정 픽셀이 코드에 직접 노출되지 않는가 |
| G1.2 | 모든 간격·크기는 **4/8pt 그리드** 정렬 | 요소 간격이 4 또는 8 배수인가 |
| G1.3 | Z-index 위계 준수 (Modal > Popover > Header > Content) | 레이어 겹침이 논리적으로 일관된가 |
| G1.4 | Hover·Active·Error 등 상태별 시각 피드백 전역 일관 | 동일 인터랙션의 피드백이 페이지마다 다르지 않은가 |
| G1.5 | 의미 없는 장식 배제 (No Ornaments) | 불필요한 그림자·선·그래픽이 시각 노이즈를 만들지 않는가 |
| G1.6 | 선보다 여백·정렬로 구획 설계 | 정보 그룹화가 답답하지 않게 인지되는가 |

## G2. 레이아웃 및 반응형

| ID | 설계 가이드 | 감사 포인트 |
| :--- | :--- | :--- |
| G2.1 | 모바일 노치·브라우저 주소창 높이 변화 대응 | 콘텐츠가 잘리거나 가려지지 않는가 |
| G2.2 | 가로 오버플로우 엄격 금지. 필요 시 수평 스크롤 명시 | 의도치 않은 가로 스크롤로 레이아웃이 깨지지 않는가 |
| G2.3 | 컨테이너 폭에 `max-width` 지정 (대화면 가독성) | 초광대역 모니터에서 텍스트 줄바꿈이 너무 길어지지 않는가 |
| G2.4 | 태블릿/패드(768~1024) 전용 레이아웃 + 컴포넌트별 열-축소 전환점 명시 | 중간 폭에서 데스크탑 축소판으로 방치되거나 임의 wrap 되지 않는가 |
| G2.5 | 부모 폭 기준 최적화는 컨테이너 쿼리 우선, 유동 치수는 `clamp()` | viewport 단독 의존으로 부분 레이아웃이 어색해지지 않는가 |

## G3. 타이포그래피

| ID | 설계 가이드 | 감사 포인트 |
| :--- | :--- | :--- |
| G3.1 | 시스템 폰트 스택 + 폰트 크기 스케일 엄수 | 폰트 크기가 정의된 규격 내에서만 사용되는가 |
| G3.2 | 줄 높이 1.5~1.7 사이 | 행간이 너무 좁아 읽기 불편하지 않은가 |
| G3.3 | i18n 대응 가변 폭 설계 | 언어 변경 시 텍스트가 버튼 밖으로 튀거나 겹치지 않는가 |

## G4. 컴포넌트 설계 및 일관성

### G4a. KPI 카드 규격
| ID | 설계 가이드 |
| :--- | :--- |
| G4a.1 | `border-radius: 12px` 통일 |
| G4a.2 | `border: 1px solid [Token_Border]` |
| G4a.3 | 상단 강조선 `height: 3px` (포인트 컬러) |

### G4b. 공통 요소 간격
| ID | 설계 가이드 |
| :--- | :--- |
| G4b.1 | 주요 섹션 수직 간격 `24px` |
| G4b.2 | 폼 라벨·입력창 간격 `8px` |

### G4c. 지도 프레임
| ID | 설계 가이드 |
| :--- | :--- |
| G4c.1 | `MapContainer` 공용 프레임 사용 |
| G4c.2 | `min-height: 400px` |

### G4d. 메인 컨테이너
| ID | 설계 가이드 |
| :--- | :--- |
| G4d.1 | 페이지 패딩 상단 `32px` · 좌우 `24px` |
| G4d.2 | 사이드바/GNB ↔ 콘텐츠 간격 계약 준수 |

### G4e. 페이지 헤더
| ID | 설계 가이드 |
| :--- | :--- |
| G4e.1 | `Header → First Block` 수직 간격 공용 규격 |
| G4e.2 | 정렬 축·줄바꿈·반응형 전환 지점 통일 |
| G4e.3 | `PageSectionHeader` 공용 컴포넌트화 |
| G4e.4 | 제목 2줄 분리 방지 (`clamp` 조정), 우측 컨트롤 `nowrap` |

### G4f. 자동 수정 우선순위
| ID | 설계 가이드 |
| :--- | :--- |
| G4f.1 | 우선순위: variant → 공용 템플릿 → 토큰 정렬 |
| G4f.2 | 허용 오차: 간격 ±4px, 폰트 ±1px, radius ±2px |
| G4f.3 | 상태 스타일 편차 1단계 이상 → 실패 |

### G4g. 폼·원자 컨트롤
| ID | 설계 가이드 |
| :--- | :--- |
| G4g.1 | 체크박스/라디오/토글/드롭다운/툴팁/페이지네이션/슬라이더/아코디언/탭을 공용 컴포넌트화 (ad-hoc 금지) |
| G4g.2 | 각 컨트롤 상태(default/hover/focus/disabled/loading + checked/indeterminate/selected) 전수 |
| G4g.3 | 히트영역 ≥44px · 키보드 조작 · aria 상태 보장 |
| G4g.4 | variant·size는 cva/타입으로 강제 → 탭·모달·페이지 무관 동일 |

## G5. 디바이스 대응

| ID | 설계 가이드 |
| :--- | :--- |
| G5.1 | 터치 타겟 최소 44×44px |
| G5.2 | 마우스·터치·키보드 상호작용 일치 |
| G5.3 | 가로/세로 전환 시 정보·CTA 손실 없음 |
| G5.4 | 고DPI(레티나) 환경에서 시각 품질 유지 |
| G5.5 | 부모 폭에 맞춰 자동 재배치 |

## G6. 미디어·성능

| ID | 설계 가이드 |
| :--- | :--- |
| G6.1 | 이미지 최적화 (srcset, WebP/AVIF) |
| G6.2 | 히어로 제외 이미지에 `loading="lazy"` |
| G6.3 | 아이콘 stroke·스타일 레벨 전역 통일 |
| G6.4 | 성능 예산 (LCP/FCP/CLS) 기준 충족, 목록 가상화 |

## G7. 접근성

| ID | 설계 가이드 |
| :--- | :--- |
| G7.1 | WCAG AA 대비 + 키보드 포커스 가시성 |
| G7.2 | `prefers-reduced-motion` 대응 |
| G7.3 | 상태 전달 시 색상 외 텍스트·아이콘 병행 |
| G7.4 | 시각적 중심(Optical Center) 정렬 |
| G7.5 | 라이트/다크/고대비 3축 색 토큰 패리티 + 폰트 스케일 대응 |

## G8. 최종 검증

| ID | 설계 가이드 |
| :--- | :--- |
| G8.1 | 주요 해상도·브라우저 전수 체크 |
| G8.2 | 단위 표기 형식(L, %, EA 등) 전역 통일 |
| G8.3 | 글로벌 상태(언어·테마·세션) 연속성 |

## G9. 방향성 충실도 (Brand Direction Fidelity)

생성물이 [R_Design_Build.md](file:///Users/earthquakeham/coding/.agents/governance/R_Design_Build.md)로 구체화된 **방향성 브리프(`design/*.md`)** 를 충실히 반영하는지 검증. 입력은 `design_report.md` 메타의 `방향성 브리프:` 포인터.

| ID | 설계 가이드 | 감사 포인트 |
| :--- | :--- | :--- |
| G9.1 | 색 정체성: `@theme` 색 토큰을 브리프 §2 팔레트·역할에서 도출 | 주요 색·semantic 역할이 브리프와 일치하는가 |
| G9.2 | 타이포 개성: 폰트·weight·스케일을 브리프 §3 위계에서 도출 | 디스플레이/본문 폰트와 weight가 브리프와 일치하는가 |
| G9.3 | 모양 언어: `--radius-*`를 브리프 §5에서 도출 | pill 중심·0px 엔지니어링 등 모양 언어가 보존되는가 |
| G9.4 | 깊이 철학: `--shadow-*`/elevation을 브리프 §6에서 도출 | 무그림자·다층 등 깊이 철학이 일치하는가 |
| G9.5 | 간격·여백 리듬: spacing·whitespace를 브리프 §4에서 도출 | base unit·섹션 리듬이 브리프와 일치하는가 |
| G9.6 | 시그니처 보존 | 브리프 Key Characteristics가 구현에 존재하는가 |
| G9.7 | Don'ts 준수 | 브리프 §8 금지 위반(예: 브랜드 색을 CTA 오용)이 없는가 |
| G9.8 | 예외 정합 | 브리프 §9 예외가 `design_report.md`에 기록·정당화됐는가 |
| G9.9 | 단일 브리프 출처 | 한 프로젝트가 하나의 방향성만 따르는가(혼합 금지) |

---

## 사후 감사

설계 완료 후 [A_Design_Quality.md](file:///Users/earthquakeham/coding/.agents/governance/A_Design_Quality.md) 체크리스트로 PASS/FAIL 판정. `/pjt_end` 워크플로우가 자동 수행.

---

*v2.1 (2026-06-01) — G2.4·5(패드·컨테이너쿼리)·G4g(원자 컨트롤)·G7.5(고대비 3축) 추가(projects 실증 반영). v2.0 — 폐기 자산 참조 제거.*
