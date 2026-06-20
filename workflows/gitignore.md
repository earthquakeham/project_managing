---
description: "Analyze project structure and update .gitignore with Security > Dependencies > Build > Environment priority, including post-cleanup"
---

# gitignore Workflow (Optimized)

---
## [Context & Connectivity]
- **Applies to**: Antigravity
- **Parent Rule**: [R_Technical_Standards.md](file:///Users/earthquakeham/coding/.agents/governance/R_Technical_Standards.md)
- **Workflow**: `/gitignore`
- **Status**: gitignore 4단 자동화 (v1.0)
---

---
## 0. 작업 시작 전 (MUST DO)
1. **FIRST READ**: 위 `Parent Rule` file:// 링크를 Read 도구로 로드한다.
2. **CONFIRM**: 적용 표준을 사용자에게 한 줄로 확인한다.
3. **THEN START**: 본 워크플로우의 1단계로 진입한다.
---

---
## 0.5. 핵심 표준 (인라인 — 본 룰 강제)
- **4단 우선순위**: Security > Dependencies > Build > Environment
- **필수 패턴**: `.env`, `*.pem`, `*.key`, `node_modules/`, `__pycache__/`, `.venv/`, `dist/`
- 동기화 충돌 패턴 검출: `* (1).*`, `* 2.*`
- 상세 표준: [R_Technical_Standards.md §4](file:///Users/earthquakeham/coding/.agents/governance/R_Technical_Standards.md)
---


이 워크플로우는 프로젝트의 모든 하위 폴더를 분석하여 언어 및 프레임워크를 식별하고, 보안과 효율성을 고려한 4단계 계층 구조의 `.gitignore` 규칙을 제안 및 적용합니다. 특히 이미 추적 중인 불필요한 파일을 Git 인덱스에서 제거하는 후속 조치(Cleanup) 과정을 포함합니다.

## 0. 사전 분석 (Inventory Analysis) - [New]

- **확장자 분포 확인**: `find . -type f | sed 's/.*\.//' | sort | uniq -c | sort -nr | head -n 10` 명령 등을 통해 현재 프로젝트에서 가장 많이 사용되는 확장자 10개를 식별합니다.
- **대용량 폴더 확인**: `du -sh *` 등을 통해 의도치 않게 커진 폴더가 있는지 점검하고, 이를 통해 누락된 무시 규칙을 찾아냅니다.

## 1. 정밀 스캔 (Scan & Analyze)

- 프로젝트 루트 및 하위 디렉토리를 스캔하여 다음 요소를 식별합니다.
  - **언어/프레임워크**: `package.json` (Node), `requirements.txt`/`pyproject.toml` (Python), `CMakeLists.txt`/`Makefile` (C/C++), `pom.xml` (Java) 등.
  - **민감 파일 패턴**: `*.pem`, `*.key`, `.env` 등이 존재하는지 확인 (이미 ignore 되었는지 체크).
  - **빌드/임시 폴더**: `build/`, `dist/`, `target/`, `bin/`, `obj/` 등 존재하는지 확인.
  - **동기화 중복 패턴**: `* (1).*`, `* 2.*` 등 클라우드 동기화로 인한 충돌 파일 존재 여부 확인.

## 2. 규칙 생성 및 4단 구조화 (Draft & Categorize)

식별된 패턴들을 다음 4가지 카테고리로 정리하며, 반드시 이 순서를 준수해야 합니다.

### 그룹 1: Security & Credentials (최우선)
- **대상**: `*.pem`, `*.key`, `.env*`, `secrets.yaml`, `credentials.json`, `id_rsa`, `*.jks`

### 그룹 2: Dependencies & Workspace Scope (의존성 및 작업 범위 격리)
- **목적**: 외부 라이브러리 제외 및 루트 저장소의 추적 범위에서 하위 프로젝트 폴더를 통째로 제외하여 개별 관리 보장
- **대상**:
  - `Projects/` (각 프로젝트를 루트에서 분리하여 독자적인 Git 저장소로 운영할 경우 추가)
  - `node_modules/`, `venv/`, `.venv/`, `__pycache__/`

### 그룹 3: Build Artifacts (빌드 결과물)
- **대상**: `*.o`, `*.obj`, `*.exe`, `*.so`, `*.dll`, `*.bin`, `*.hex`, `.next/`, `build/`, `dist/`, `*.apk`, `*.jar`

### 그룹 4: Environment & IDE (환경 및 동기화)
- **대상**: `.DS_Store`, `.vscode/`, `.idea/`, `*.log`, `*.bak`, `*.tmp`, `* (1).*`, `* 2.*`, `* [1].*`

### 💡 주요 기술 스택별 추천 무시 패턴 (Preset)
스캔 단계에서 식별된 기술 스택에 따라 아래의 패턴이 누락되지 않도록 적절한 그룹에 배치합니다.
- **Node.js / TypeScript**: `tsconfig.tsbuildinfo`, `*.tsbuildinfo`, `.npm/`, `npm-debug.log`, `yarn-error.log` (그룹 3 또는 4)
- **Python**: `.pytest_cache/`, `.mypy_cache/`, `.poetry/`, `poetry.lock` (선택), `pip-log.txt` (그룹 2 또는 4)
- **C/C++ / Embedded**: `CMakeCache.txt`, `CMakeFiles/`, `cmake_install.cmake`, `sdkconfig.old` (그룹 3)
- **Java / Gradle**: `.gradle/`, `build/`, `*.class` (그룹 2 또는 3)


## 3. 적용 및 사용자 승인 (Apply & Approve)

1. 사용자에게 제안된 규칙(변경 사항)을 보여주고 승인을 받습니다.
2. 아래의 **표준 헤더** 형식을 사용하여 `.gitignore`를 업데이트합니다.

   ```gitignore
   # ==========================================
   # [1] Security & Credentials (Private)
   # ==========================================
   ...

   # ==========================================
   # [2] Dependencies & Workspace Scope
   # ==========================================
   ...

   # ==========================================
   # [3] Build Artifacts (Reproducible)
   # ==========================================
   ...

   # ==========================================
   # [4] Environment & IDE (Local Settings)
   # ==========================================
   ...
   ```

## 4. 인덱스 사후 정리 (Post-Cleanup) - [New]

`.gitignore`에 추가된 파일 중 이미 Git에 의해 추적(Staged/Committed)되고 있는 파일이 있다면, 실제 파일을 삭제하지 않고 Git 추적 목록에서만 제거해야 합니다.

```bash
# 1. 특정 파일 추적 취소 (예: .env)
# git rm --cached .env

# 2. 전체 파일 추적 해제 후 다시 적용 (가장 확실함)
# git rm -r --cached .
# git add .
# git commit -m "chore: apply optimized .gitignore rules"
```

위 명령어를 상황에 맞게 실행하여 `.gitignore` 규칙이 즉각 반영되도록 조치합니다.

> [!WARNING]
> **권한 부족 경고 발생 시 조치**
> macOS 등 일부 환경에서 `git` 명령어 수행 시 `unable to access '~/.gitignore_global': Operation not permitted` 같은 권한 오류가 발생할 경우, 글로벌 설정을 우회하기 위해 아래와 같이 `-c core.excludesfile=/dev/null` 옵션을 임시 적용하여 명령어 오류를 우회합니다.
> * 예시: `git -c core.excludesfile=/dev/null status` 또는 `git -c core.excludesfile=/dev/null rm -r --cached .`


## 5단계: 워크플로우 관련 임시 파일 정리 [New]

워크플로우 수행 중 생성된 전용 기획 문서(`gitignore_plan.md` 등)를 삭제하여 프로젝트를 깔끔하게 유지합니다.

```bash
rm -f "./gitignore_plan.md" "./gitignore.md_plan.md"
rm -f "${workspaceFolder}/gitignore_plan.md" "${workspaceFolder}/gitignore.md_plan.md"
```
