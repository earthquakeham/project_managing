#!/usr/bin/env python3
"""1단계 요구사항정의서 엑셀 양식 생성기 (조건부 구성판).

analysis_items.json(SSoT)을 읽어 사용자가 채워 제출할 '친절한 빈 양식'을 생성한다.
프로젝트 성격(모듈)에 따라 관련 항목만 포함한다(universal은 항상 포함).

- 시트1 '작성안내': 목적·작성법·현황코드·예시
- 시트2 '요구사항정의서': 그룹별 항목 + 답변칸(노란색) + 현황(선택 전용 드롭다운)
  · 현황 기본값은 '선택하세요'(미착수 아님). 답변을 적었는데 미선택이면 칸이 주황으로 강조되어 선택을 유도.
  · 현황은 목록에서만 선택 가능(자유 입력 차단).

사용법:
  python3 gen_analysis_xlsx.py <json> <출력xlsx> [프로젝트명] [모듈csv]
  모듈csv 예: "ui,payment"  (universal은 자동 포함) / 생략·"all"이면 전부 포함
"""
import sys, json
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter

SRC     = sys.argv[1] if len(sys.argv) > 1 else "analysis_items.json"
OUT     = sys.argv[2] if len(sys.argv) > 2 else "Project_Analysis.xlsx"
PROJECT = sys.argv[3] if len(sys.argv) > 3 else "신규 프로젝트"
MODARG  = sys.argv[4] if len(sys.argv) > 4 else "all"

data = json.load(open(SRC, encoding="utf-8"))
_m = MODARG.strip().lower()
if _m == "all":
    enabled = None       # 전부 포함
elif _m in ("", "none"):
    enabled = set()      # universal만 (조건부 모듈 모두 끔)
else:
    enabled = {m.strip() for m in MODARG.split(",") if m.strip()}

def keep(it):
    return it["applicability"] == "universal" or enabled is None or it["applicability"] in enabled

items = [it for it in data["items"] if keep(it)]
# 필터 후 일련번호 재부여
for i, it in enumerate(items, 1):
    it["no"] = i

STATUS_OPTS = "확정,검토중,2차보류,해당없음"   # 현황 선택지(자유입력 불가)
PLACEHOLDER = "선택하세요"

# --- 스타일 팔레트 ---
NAVY = "1F3A5F"; SKY = "DCE6F1"; YELLOW = "FFF6CC"; ORANGE = "FFC971"
GROUP_FILLS = ["E8EEF7","EAF3EA","FBF1E3","F3EAF3","EAF1F3","F5F0E8","EFEAF5"]
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
H_FONT = Font(name="맑은 고딕", size=10, bold=True, color="FFFFFF")
B_FONT = Font(name="맑은 고딕", size=10, color="222222")
PH_FONT = Font(name="맑은 고딕", size=10, italic=True, color="9A6A00")
WRAP_T = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center")

wb = openpyxl.Workbook()

# ===== 시트1: 작성안내 =====
g = wb.active; g.title = "작성안내"
g.sheet_view.showGridLines = False
guide = [
    (f"[ {PROJECT} ] 1단계 요구사항 정의서 — 작성 안내", 16, True, NAVY, "FFFFFF"),
    ("", 8, False, None, None),
    ("이 문서는 무엇인가요?", 12, True, SKY, "1F3A5F"),
    ("· 프로젝트를 '무엇을 만들지' 합의하기 위한 요구사항 정의서입니다.", 10, False, None, None),
    ("· 어려운 설문지가 아닙니다. 아는 만큼, 편하게 우리말로 적어주세요.", 10, False, None, None),
    ("· 여기에 적힌 내용이 그대로 설계·개발의 기준이 됩니다. (적힌 것만 만듭니다)", 10, False, None, None),
    ("· 프로젝트 성격에 맞는 항목만 추려서 담았습니다.", 10, False, None, None),
    ("", 8, False, None, None),
    ("어떻게 작성하나요?", 12, True, SKY, "1F3A5F"),
    ("① '요구사항정의서' 시트로 이동합니다.", 10, False, None, None),
    ("② 노란색 '답변' 칸에만 내용을 적습니다.", 10, False, None, None),
    ("③ '쉬운 질문'과 '기입 예시'를 참고하면 쉽습니다.", 10, False, None, None),
    ("④ 답변을 적은 뒤 '현황' 칸을 드롭다운(▼)에서 골라주세요. (직접 타이핑 불가, 선택만 가능)", 10, False, None, None),
    ("⑤ 답변을 적었는데 현황이 '선택하세요'로 남아 주황색으로 보이면, 상태를 골라 달라는 표시입니다.", 10, False, None, None),
    ("⑥ 모르거나 못 정한 항목은 '검토중'으로, 우리 프로젝트와 무관하면 '해당없음'으로 골라주세요.", 10, False, None, None),
    ("⑦ 다 적었으면 '작성 완료'라고 알려주세요. 내용을 기술 사양으로 정리해 드립니다.", 10, False, None, None),
    ("", 8, False, None, None),
    ("'현황' 선택지의 뜻", 12, True, SKY, "1F3A5F"),
    ("· 선택하세요 : (기본값) 아직 상태를 고르지 않음", 10, False, None, None),
    ("· 검토중   : 고민 중 / 결정 필요 (담당자와 함께 확정)", 10, False, None, None),
    ("· 확정     : 이대로 진행해도 좋음", 10, False, None, None),
    ("· 2차보류  : 이번엔 제외, 다음 고도화 때 진행", 10, False, None, None),
    ("· 해당없음 : 우리 프로젝트와 관련 없는 항목", 10, False, None, None),
    ("", 8, False, None, None),
    ("· 항목명 뒤 (선택) 표시는 필수가 아닙니다.", 10, False, None, None),
    (f"· 이 양식 {len(items)}개 항목이 모두 '확정/2차보류/해당없음'이 되면 1단계가 끝납니다.", 10, False, None, None),
    ("", 8, False, None, None),
    ("작성 후 — 경쟁분석 & 방향성 확정", 12, True, SKY, "1F3A5F"),
    ("· '작성 완료' 후, AI가 비슷한 경쟁 서비스를 조사해 '경쟁분석' 시트(①~④)를 채우고 보완점을 제안합니다.", 10, False, None, None),
    ("· 내용을 검토해 피드백하시면, AI가 반영하여 '⑤ 최종 방향성'을 함께 확정합니다(게이트1.5).", 10, False, None, None),
    ("· 이렇게 확정된 차별화 방향이 이후 설계·구현의 기준이 됩니다.", 10, False, None, None),
]
for i, (txt, sz, bold, fill, fc) in enumerate(guide, 1):
    c = g.cell(row=i, column=1, value=txt)
    c.font = Font(name="맑은 고딕", size=sz, bold=bold, color=(fc or "222222"))
    c.alignment = Alignment(vertical="center", wrap_text=True)
    if fill:
        c.fill = PatternFill("solid", fgColor=fill)
g.column_dimensions["A"].width = 105
g.row_dimensions[1].height = 30

# ===== 시트2: 요구사항정의서 =====
s = wb.create_sheet("요구사항정의서")
s.sheet_view.showGridLines = False
HEADERS = ["그룹","No","항목","목적 (왜 묻나요)","쉬운 질문","기입 예시","답변 (여기에 작성)","반영 내역 (담당자)","현황 (▼선택)"]
WIDTHS  = [16, 5, 20, 30, 38, 30, 40, 30, 12]
for j, (h, w) in enumerate(zip(HEADERS, WIDTHS), 1):
    c = s.cell(row=1, column=j, value=h)
    c.fill = PatternFill("solid", fgColor=NAVY); c.font = H_FONT
    c.alignment = CENTER; c.border = BORDER
    s.column_dimensions[get_column_letter(j)].width = w
s.row_dimensions[1].height = 26
s.freeze_panes = "A2"

# 현황 = 목록 선택 전용(자유 입력 시 거부)
dv = DataValidation(type="list", formula1=f'"{STATUS_OPTS}"',
                    allow_blank=False, showDropDown=False, showErrorMessage=True,
                    errorTitle="선택만 가능", error="현황은 드롭다운(▼) 목록에서만 선택할 수 있습니다.",
                    promptTitle="현황 선택", prompt="확정/검토중/2차보류/해당없음 중 선택")
s.add_data_validation(dv)

gkeys = list(data["groups"].keys())
row = 2
for it in items:
    gi = gkeys.index(it["group_key"])
    gfill = PatternFill("solid", fgColor=GROUP_FILLS[gi % len(GROUP_FILLS)])
    name = it["item"] + ("" if it["required"] else " (선택)")
    vals = [it["group"], it["no"], name, it["purpose"], it["q_easy"], it["example"], "", "", PLACEHOLDER]
    for j, v in enumerate(vals, 1):
        c = s.cell(row=row, column=j, value=v)
        c.border = BORDER; c.font = B_FONT
        c.alignment = CENTER if j in (1, 2, 9) else WRAP_T
        if j == 7:                       # 답변칸 = 노란색 강조
            c.fill = PatternFill("solid", fgColor=YELLOW)
        elif j == 9:                     # 현황 = 기본 '선택하세요' 플레이스홀더 톤
            c.font = PH_FONT
            c.fill = PatternFill("solid", fgColor="FFFFFF")
        elif j in (1, 3):
            c.fill = gfill
        else:
            c.fill = PatternFill("solid", fgColor="FFFFFF")
        if j == 3 and not it["required"]:
            c.font = Font(name="맑은 고딕", size=10, color="888888")
    dv.add(s.cell(row=row, column=9))
    s.row_dimensions[row].height = 48
    row += 1

last = row - 1
# 선택 유도: 답변(G) 채워졌는데 현황(I)이 '선택하세요'면 현황칸 주황 강조
if last >= 2:
    rule = FormulaRule(formula=[f'AND($G2<>"",$I2="{PLACEHOLDER}")'],
                       fill=PatternFill("solid", fgColor=ORANGE), stopIfTrue=False)
    s.conditional_formatting.add(f"I2:I{last}", rule)

# 그룹 경계 굵은 선
prev = None
for r in range(2, row):
    gk = s.cell(row=r, column=1).value
    if prev and gk != prev:
        for j in range(1, len(HEADERS) + 1):
            cell = s.cell(row=r, column=j)
            cell.border = Border(left=thin, right=thin, bottom=thin,
                                 top=Side(style="medium", color="1F3A5F"))
    prev = gk

# ===== 시트3: 경쟁분석 & 방향성 (AI 분석 → 사용자 피드백 → 방향 확정) =====
# 사용자 1차 작성 → AI가 ①~④를 채우고 보완점 제안 → 사용자 피드백 → AI가 ⑤ 최종 방향성 확정(게이트1.5).
cmp = wb.create_sheet("경쟁분석")
cmp.sheet_view.showGridLines = False
for j, w in enumerate([22, 34, 26, 26, 22], 1):
    cmp.column_dimensions[get_column_letter(j)].width = w

def _cmp_band(r, text, fill, color, size, height):
    """한 줄 전체 병합 밴드(제목·섹션머리)."""
    c = cmp.cell(r, 1, text)
    c.font = Font(name="맑은 고딕", size=size, bold=True, color=color)
    c.fill = PatternFill("solid", fgColor=fill)
    c.alignment = Alignment(vertical="center", wrap_text=True)
    cmp.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    cmp.row_dimensions[r].height = height
    return r + 1

def _cmp_header(r, cols):
    for j, h in enumerate(cols, 1):
        c = cmp.cell(r, j, h)
        c.fill = PatternFill("solid", fgColor="D9E1F2")
        c.font = Font(name="맑은 고딕", size=10, bold=True, color="1F3A5F")
        c.alignment = CENTER; c.border = BORDER
    return r + 1

def _cmp_blanks(r, n, fillcols=range(1, 6)):
    """AI가 채울 빈 입력 행(노란칸)."""
    for _ in range(n):
        for j in range(1, 6):
            c = cmp.cell(r, j); c.border = BORDER; c.alignment = WRAP_T
            c.fill = PatternFill("solid", fgColor=YELLOW if j in fillcols else "FFFFFF")
        cmp.row_dimensions[r].height = 34
        r += 1
    return r

r = 1
r = _cmp_band(r, f"[ {PROJECT} ] 경쟁 분석 & 방향성 확정", NAVY, "FFFFFF", 14, 30)
r += 1
gtxt = ("작성 흐름:  ① 사용자 1차 요구 작성  →  ② AI 경쟁 서비스 분석·보완점 제안  →  "
        "③ 사용자 판단·피드백  →  ④ AI 반영·이 시트 확정(방향성).   "
        "※ 노란칸은 AI가 채우고 사용자가 검수합니다.")
gc = cmp.cell(r, 1, gtxt); gc.font = B_FONT
gc.alignment = Alignment(wrap_text=True, vertical="top")
cmp.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
cmp.row_dimensions[r].height = 44
r += 2

r = _cmp_band(r, "① 직접 경쟁 — 유사 컨셉 서비스", SKY, "1F3A5F", 11, 22)
r = _cmp_header(r, ["앱/서비스", "핵심 특징", "장점", "단점(빈틈)", "수익 모델"])
r = _cmp_blanks(r, 4); r += 1

r = _cmp_band(r, "② 간접 경쟁 — 인접 시장 서비스", SKY, "1F3A5F", 11, 22)
r = _cmp_header(r, ["앱/서비스", "핵심 특징", "장점", "단점", "우리와의 관계"])
r = _cmp_blanks(r, 3); r += 1

r = _cmp_band(r, "③ 수익 구조 비교", SKY, "1F3A5F", 11, 22)
r = _cmp_header(r, ["구분", "경쟁 모델", "우리 모델", "비고", ""])
for label in ["사용자 동기", "지출 구조", "핵심 리스크", "생존 조건"]:
    lc = cmp.cell(r, 1, label)
    lc.font = Font(name="맑은 고딕", size=10, bold=True, color="222222")
    lc.fill = PatternFill("solid", fgColor="F2F2F2"); lc.border = BORDER; lc.alignment = WRAP_T
    for j in range(2, 6):
        c = cmp.cell(r, j); c.border = BORDER; c.alignment = WRAP_T
        c.fill = PatternFill("solid", fgColor=YELLOW if j in (2, 3) else "FFFFFF")
    cmp.row_dimensions[r].height = 30
    r += 1
r += 1

r = _cmp_band(r, "④ 시장 빈틈 — 경쟁자가 비워둔 곳", SKY, "1F3A5F", 11, 22)
r = _cmp_header(r, ["기회", "경쟁자 현황(빈틈)", "우리의 공략", "비고", ""])
r = _cmp_blanks(r, 4, fillcols=(1, 2, 3)); r += 1

r = _cmp_band(r, "⑤ 최종 방향성 (확정) — 게이트1.5", NAVY, "FFFFFF", 11, 24)
for label in ["차별화 포지션 (한 문장)", "핵심 USP ①", "핵심 USP ②", "핵심 USP ③",
              "1차 MVP 우선순위", "검증 필요 가정·리스크", "확정 여부 (확정/보류)"]:
    lc = cmp.cell(r, 1, label)
    lc.font = Font(name="맑은 고딕", size=10, bold=True, color="222222")
    lc.fill = PatternFill("solid", fgColor="E8EEF7"); lc.border = BORDER; lc.alignment = WRAP_T
    for j in range(2, 6):
        c = cmp.cell(r, j); c.border = BORDER; c.alignment = WRAP_T
        c.fill = PatternFill("solid", fgColor=YELLOW)
    cmp.merge_cells(start_row=r, start_column=2, end_row=r, end_column=5)
    cmp.row_dimensions[r].height = 30
    r += 1

wb.save(OUT)
mods = "전체" if enabled is None else "universal+" + ",".join(sorted(enabled))
print(f"생성 완료: {OUT}  ({len(items)}항목, 모듈={mods})")
