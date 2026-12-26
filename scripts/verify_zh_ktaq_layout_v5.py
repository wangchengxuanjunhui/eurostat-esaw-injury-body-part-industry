# -*- coding: utf-8 -*-
"""核验 Manuscript_zh_v5_安全与环境工程_投稿排版.docx / .pdf 与 Manuscript_zh_v5_安全与环境工程.md 的排版一致性。"""
import re, json, hashlib, sys, zipfile
from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
MD = ROOT / "Manuscript_zh_v5_安全与环境工程.md"
DOCX = ROOT / "Manuscript_zh_v5_安全与环境工程_投稿排版.docx"
PDF = ROOT / "Manuscript_zh_v5_安全与环境工程_投稿排版.pdf"
OUT_JSON = SRC / "verify_zh_ktaq_layout_v5.json"
FIGZ = ROOT / "figures"

MD_SHA_EXPECT = "062bd855d07f6b09e258c85d9b644a292c124d33f0dd7744c41e20e928bfa495"
EN_TITLE = ("Industry-specific injury body-part composition and severity gradients "
            "of occupational accidents in main-sample European countries")

md_bytes = MD.read_bytes()
md_sha = hashlib.sha256(md_bytes).hexdigest()
md_lines = md_bytes.decode("utf-8").splitlines()

d = Document(DOCX)
doc_text = "\n".join(p.text for p in d.paragraphs)
for t in d.tables:
    for row in t.rows:
        doc_text += "\n" + "\t".join(c.text for c in row.cells)
doc_norm = re.sub(r"\s+", "", doc_text)

pdf = pymupdf.open(PDF)
pdf_pages = pdf.page_count
pdf_text = "\n".join(pg.get_text() for pg in pdf)


def body_text_blocks(pg):
    """只取版心内文本块（剔除页脚页码），避免页码插入正文导致误判。"""
    out = []
    for b in pg.get_text("blocks"):
        if b[6] != 0:
            continue
        x0, y0, x1, y1 = b[:4]
        if y1 > 780 or y0 < 50:
            continue
        out.append(b[4])
    return out


pdf_body_text = "\n".join(t for pg in pdf for t in body_text_blocks(pg))
pdf_norm = re.sub(r"\s+", "", pdf_body_text)

checks = []
def chk(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL:", name, detail)

# 1) manuscript unchanged
chk("md_sha_unchanged", md_sha == MD_SHA_EXPECT, md_sha)
chk("md_lines_242", len(md_lines) == 242, len(md_lines))

# 2) layout / page geometry
chk("pdf_pages_8_to_16", 8 <= pdf_pages <= 16, pdf_pages)
chk("sections_1", len(d.sections) == 1, len(d.sections))
cols = [s._sectPr.xpath("./w:cols/@w:num") or ["1"] for s in d.sections]
chk("section_single_column", cols == [["1"]], cols)
s0 = d.sections[0]
chk("a4_page", abs(s0.page_width.cm - 21.0) < 0.01 and abs(s0.page_height.cm - 29.7) < 0.01)
chk("margins_2.5cm", all(abs(x.cm - 2.5) < 0.01 for x in [s0.left_margin, s0.right_margin, s0.top_margin, s0.bottom_margin]),
    [round(x.cm, 2) for x in [s0.left_margin, s0.right_margin, s0.top_margin, s0.bottom_margin]])

# 3) title block (anonymous review version)
title = md_lines[2][2:].strip()
chk("title_25_cjk", len(re.findall(r"[\u4e00-\u9fff]", title)) == 25, len(re.findall(r"[\u4e00-\u9fff]", title)))
chk("title_in_docx", title in doc_text)
chk("english_title_in_docx", EN_TITLE in doc_text)
chk("english_title_in_pdf", re.sub(r"\s+", "", EN_TITLE) in pdf_norm)
chk("cn_classification", "中图分类号：X928" in doc_norm and "文献标志码：A" in doc_norm)
# 匿名：不得出现作者身份信息
anon_forbidden = ["王呈瑄", "WANG Chengxuan", "中国矿业大学", "cumt.edu.cn", "16263597",
                  "15905213607", "0009-0002-9609-2968", "github.com", "wangchengxuanjunhui",
                  "作者简介", "通信作者", "收稿日期", "通信地址"]
for tok in anon_forbidden:
    chk("anonymous_no_" + tok, tok not in doc_text and tok not in pdf_norm, tok)

# 4) Chinese abstract / keywords
abs_zh = md_lines[8].strip()
chk("zh_abstract_present", abs_zh[:50] in doc_text and abs_zh[-50:] in doc_text)
chk("zh_abstract_4labels", all(x in doc_text for x in ["【目的】", "【方法】", "【结果】", "【结论】"]))
zh_cjk = len(re.findall(r"[\u4e00-\u9fff]", abs_zh))
zh_tok = len(re.findall(r"[A-Za-z0-9]+(?:[.%][0-9]+)?", abs_zh))
zh_wordlike = zh_cjk + zh_tok
chk("zh_abstract_wordlike_300", zh_wordlike == 300, zh_wordlike)
chk("zh_abstract_cjk_250_to_300", 250 <= zh_cjk <= 300, zh_cjk)
kw_zh = md_lines[10].replace("**关键词：**", "").strip()
kw_zh_list = [x for x in re.split(r"[，；]", kw_zh) if x.strip()]
chk("zh_keywords_6", len(kw_zh_list) == 6, len(kw_zh_list))
chk("zh_keywords_first_safety_engineering", kw_zh_list[0] == "安全工程", kw_zh_list[0])
chk("zh_keywords_in_docx", all(x.strip() in doc_text for x in kw_zh_list))

# 5) English abstract / keywords
en_abs = md_lines[14].strip().replace("**", "")
chk("en_abstract_4labels", all(x in doc_text for x in ["Purpose:", "Methods:", "Results:", "Conclusions:"]))
chk("en_abstract_present", en_abs[:60] in doc_text and en_abs[-60:] in doc_text)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-\.=%]*", en_abs))
chk("en_abstract_ge_300_words", en_words >= 300, en_words)
en_kw = md_lines[16].replace("**Keywords:**", "").strip()
en_kw_list = [x for x in en_kw.split(";") if x.strip()]
chk("en_keywords_6", len(en_kw_list) == 6, len(en_kw_list))
chk("en_keywords_first_safety_engineering", en_kw_list[0] == "Safety engineering", en_kw_list[0])
chk("en_keywords_in_docx", all(x.strip() in doc_text for x in en_kw_list))

# 6) body paragraphs complete
body_start = next(i for i, l in enumerate(md_lines) if l.startswith("## 1 "))
refs_start = next(i for i, l in enumerate(md_lines) if l.strip() == "## 参考文献")
fig_start = next(i for i, l in enumerate(md_lines) if l.strip() == "## 图注")
supp_start = next(i for i, l in enumerate(md_lines) if l.strip() == "## 补充材料")
body_lines = md_lines[body_start:refs_start]
missing = []
skipped_headings = []
skipped_notes = []
skipped_table_lines = []
for s in body_lines:
    s = s.strip()
    if not s:
        continue
    if s.startswith("## ") or s.startswith("### "):
        skipped_headings.append(s)
        continue
    if s == "$$" or s.startswith("\\"):
        continue
    if s.startswith("|"):
        skipped_table_lines.append(s)
        continue
    if s.startswith("**Table"):
        continue
    if s.startswith("注："):
        skipped_notes.append(s)
        if re.sub(r"\s+", "", s) not in doc_norm:
            missing.append(s[:80])
        continue
    t = s.replace("**", "")
    tn = re.sub(r"\s+", "", t)
    if tn and tn not in doc_norm:
        missing.append(t[:80])
chk("all_body_paragraphs_present", len(missing) == 0, missing[:5])

# 7) headings
headings = [s.strip()[3:].strip() for s in body_lines if s.strip().startswith("## ")] + \
           [s.strip()[4:].strip() for s in body_lines if s.strip().startswith("### ") and not s.strip().startswith("### 表")]
for h in headings:
    chk("heading:" + h, re.sub(r"\s+", "", h) in doc_norm, h)
chk("headings_count_14", len(headings) == 14, len(headings))
table_caps_zh = [s.strip()[4:].strip() for s in body_lines if s.strip().startswith("### 表")]
chk("table_captions_3", len(table_caps_zh) == 3, len(table_caps_zh))
for c in table_caps_zh:
    chk("table_caption:" + c[:12], re.sub(r"\s+", "", c) in doc_norm, c)
table_caps_en = [s.strip().replace("**", "") for s in body_lines if s.strip().startswith("**Table")]
chk("table_captions_en_3", len(table_caps_en) == 3, len(table_caps_en))
for c in table_caps_en:
    chk("table_caption_en:" + c[:12], re.sub(r"\s+", "", c) in doc_norm, c)

# 8) OMML formula
xml = d.element.xml
chk("omml_formula_present", "<m:oMath" in xml, xml.count("oMath"))
chk("omml_contains_share", "Share" in xml and "<m:f>" in xml)
chk("no_linear_latex_residue", "\\frac" not in doc_text and "Share_{m}" not in doc_text and "\\sum" not in doc_text)
chk("formula_label_eq1", "式(1)" in doc_text and "(1)" in doc_text)
chk("formula_denom_present", "100%" in doc_text)

# 9) superscript citations
CITE_RE = re.compile(r"\[\d+(?:\s*[,\-–]\s*\d+)*\]")
expected_cites = 0
for s in body_lines:
    s = s.strip()
    if not s or s.startswith("## ") or s.startswith("### ") or s == "$$" or s.startswith("\\"):
        continue
    if s.startswith("|") or s.startswith("注：") or s.startswith("**Table"):
        continue
    expected_cites += len(CITE_RE.findall(s))
sup_cites = 0
for p in d.paragraphs:
    for r in p.runs:
        if r.font.superscript and re.fullmatch(r"\[\d+(?:\s*[,\-–]\s*\d+)*\]", r.text or ""):
            sup_cites += 1
chk("superscript_citation_runs_ge_10", sup_cites >= 10, sup_cites)
chk("superscript_citation_runs_match_md", sup_cites == expected_cites, (sup_cites, expected_cites))

# 10) references
ref_lines = [l.strip() for l in md_lines[refs_start:fig_start] if l.strip().startswith("[")]
chk("refs_16", len(ref_lines) == 16, len(ref_lines))
refs_missing = [r[:40] for r in ref_lines if re.sub(r"\s+", "", r) not in doc_norm]
chk("all_refs_in_docx", len(refs_missing) == 0, refs_missing[:3])
chk("refs_numbering_1_to_16", [int(re.match(r"\[(\d+)\]", r).group(1)) for r in ref_lines] == list(range(1, 17)))
ref_cont = [l.strip() for l in md_lines[refs_start:fig_start]
            if l.strip() and not l.strip().startswith("[") and l.strip()[:2].isupper()]
chk("zh_refs_english_lines_3", len(ref_cont) == 3, len(ref_cont))
chk("zh_refs_english_present", all(re.sub(r"\s+", "", x) in doc_norm for x in ref_cont))
chk("zh_refs_selfcite_sfee_3", doc_norm.count("安全与环境工程") == 3, doc_norm.count("安全与环境工程"))
chk("zh_refs_selfcite_en_3", doc_norm.count("SafetyandEnvironmentalEngineering") == 3,
    doc_norm.count("SafetyandEnvironmentalEngineering"))
chk("cn_refs_present", all(x in doc_text for x in ["李悦", "晋良海", "钟化雨"]))

# 11) tables structure
chk("tables_3", len(d.tables) == 3, len(d.tables))
chk("table_rows_pattern", [len(t.rows) for t in d.tables] == [12, 22, 13],
    [len(t.rows) for t in d.tables])
chk("tables_have_content", all(len(t.rows) > 1 and all(any(c.text.strip() for c in r.cells) for r in t.rows) for t in d.tables))


def md_tables():
    out = []
    i = body_start
    end = refs_start
    while i < end:
        if md_lines[i].strip().startswith("|"):
            rows = []
            j = i
            while j < end and md_lines[j].strip().startswith("|"):
                raw = md_lines[j].strip()
                cells = [c.strip() for c in raw.strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells):
                    rows.append(cells)
                j += 1
            out.append(rows)
            i = j
        else:
            i += 1
    return out


mdt = md_tables()
chk("md_tables_3", len(mdt) == 3, len(mdt))
for ti, (mt, dt) in enumerate(zip(mdt, d.tables)):
    same = len(mt) == len(dt.rows) and all(
        len(mr) == len(dr.cells) and all(
            re.sub(r"\s+", "", mc) == re.sub(r"\s+", "", dc.text) for mc, dc in zip(mr, dr.cells))
        for mr, dr in zip(mt, dt.rows))
    chk(f"table{ti+1}_cells_match_md", same, ti + 1)

t1, t2, t3 = d.tables
r_d4 = next(r for r in t1.rows if r.cells[0].text == "D_GE4主样本国家数")
chk("t1_ge4_main_25_27", r_d4.cells[1].text == "25" and r_d4.cells[2].text == "27", "|".join(c.text for c in r_d4.cells))
r_fat = next(r for r in t1.rows if r.cells[0].text.startswith("FAT主样本国家数"))
chk("t1_fat_main_12_14", r_fat.cells[1].text == "12" and r_fat.cells[2].text == "14", "|".join(c.text for c in r_fat.cells))
r_pair = next(r for r in t1.rows if r.cells[0].text == "同国同年主配对数")
chk("t1_pair_11_12", r_pair.cells[1].text == "11" and r_pair.cells[2].text == "12", "|".join(c.text for c in r_pair.cells))
r_d = next(r for r in t2.rows if r.cells[0].text.startswith("D 电力与燃气"))
chk("t2_D_tie_33.33", r_d.cells[2].text == "BP5与BP6并列" and r_d.cells[3].text == "33.33" and r_d.cells[4].text == "33.33",
    "|".join(c.text for c in r_d.cells))
r_a = next(r for r in t2.rows if r.cells[0].text.startswith("A 农林渔"))
chk("t2_A_values", all(x in "|".join(c.text for c in r_a.cells) for x in ["28", "39.12", "34.73", "8.78", "5.74", "8.42", "2.67"]),
    "|".join(c.text for c in r_a.cells))
r_u = next(r for r in t2.rows if r.cells[0].text.startswith("U 境外组织"))
chk("t2_U_values", all(x in "|".join(c.text for c in r_u.cells) for x in ["14", "29.17", "8.33", "0.00", "6.76"]),
    "|".join(c.text for c in r_u.cells))
r_tot = next(r for r in t3.rows if r.cells[0].text == "TOTAL 全国层")
chk("t3_TOTAL_values", all(x in "|".join(c.text for c in r_tot.cells) for x in ["12", "50.62", "−40.14", "16.02", "8.68", "79.5"]),
    "|".join(c.text for c in r_tot.cells))
r_m = next(r for r in t3.rows if r.cells[0].text.startswith("M 专业科技"))
chk("t3_M_values", all(x in "|".join(c.text for c in r_m.cells) for x in ["10", "73.78", "−37.39", "−6.11", "−3.35", "1.0"]),
    "|".join(c.text for c in r_m.cells))
chk("t3_dagger_6_rows", sum(1 for r in t3.rows if "†" in r.cells[0].text) == 6,
    sum(1 for r in t3.rows if "†" in r.cells[0].text))


def three_line_ok(t):
    tblPr = t._tbl.tblPr
    tb = tblPr.find(qn("w:tblBorders"))
    if tb is None:
        return False
    for edge, val in [("top", "single"), ("bottom", "single"), ("insideH", "none"), ("insideV", "none"),
                      ("left", "none"), ("right", "none")]:
        el = tb.find(qn("w:" + edge))
        if el is None or el.get(qn("w:val")) != val:
            return False
    for cell in t.rows[0].cells:
        tcPr = cell._tc.find(qn("w:tcPr"))
        tcb = tcPr.find(qn("w:tcBorders")) if tcPr is not None else None
        if tcb is None or tcb.find(qn("w:bottom")) is None or tcb.find(qn("w:bottom")).get(qn("w:val")) != "single":
            return False
    return True
chk("tables_three_line_all", all(three_line_ok(t) for t in d.tables))
cell_sizes = set()
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    if r.text.strip():
                        cell_sizes.add(round(r.font.size.pt, 2) if r.font.size else None)
chk("table_cell_font_8pt", cell_sizes == {8.0}, sorted(x for x in cell_sizes if x is not None))
hdr_ok = all(t.rows[0]._tr.trPr is not None and t.rows[0]._tr.trPr.find(qn("w:tblHeader")) is not None for t in d.tables)
chk("table_header_repeat", hdr_ok)
cant_ok = all(row._tr.trPr is not None and row._tr.trPr.find(qn("w:cantSplit")) is not None for t in d.tables for row in t.rows)
chk("table_rows_cant_split", cant_ok)
tbl_widths = []
for t in d.tables:
    grid = t._tbl.find(qn("w:tblGrid"))
    w_sum = sum(int(gc.get(qn("w:w"))) for gc in grid.findall(qn("w:gridCol"))) / 567.0
    tbl_widths.append(round(w_sum, 2))
chk("table_total_width_le_16cm", all(w <= 16.05 for w in tbl_widths), tbl_widths)

# 12) figures
chk("images_3", len(d.inline_shapes) == 3, len(d.inline_shapes))
img_widths = [round(sh.width.cm, 2) for sh in d.inline_shapes]
chk("images_width_15.0cm", all(abs(w - 15.0) < 0.05 for w in img_widths), img_widths)
img_heights = [round(sh.height.cm, 2) for sh in d.inline_shapes]
chk("image_heights_ratio", abs(img_heights[0] - 12.74) < 0.1 and abs(img_heights[1] - 13.10) < 0.1 and abs(img_heights[2] - 8.30) < 0.1, img_heights)
src_names = ["Figure1_completeness.png", "Figure2_2024_composition.png", "Figure3_paired_difference.png"]
src_hashes = {hashlib.sha256((FIGZ / f).read_bytes()).hexdigest() for f in src_names}
with zipfile.ZipFile(DOCX) as z:
    media = [n for n in z.namelist() if n.startswith("word/media/")]
    media_hashes = {hashlib.sha256(z.read(n)).hexdigest() for n in media}
chk("media_3_files", len(media) == 3, media)
chk("media_match_source_png", media_hashes == src_hashes, len(media_hashes & src_hashes))

fig_caps = {}
for s in md_lines[fig_start:supp_start]:
    m = re.match(r"\*\*(图|Figure)\s*(\d+)\*\*\s*(.*)", s.strip())
    if m:
        fig_caps.setdefault(int(m.group(2)), {})["zh" if m.group(1) == "图" else "en"] = s.strip().replace("**", "")
for n in (1, 2, 3):
    chk(f"fig_caption_zh_{n}", re.sub(r"\s+", "", fig_caps[n]["zh"]) in doc_norm)
    chk(f"fig_caption_en_{n}", re.sub(r"\s+", "", fig_caps[n]["en"]) in doc_norm)
    chk(f"fig_caption_pair_{n}", f"图{n}" in doc_text and f"Figure {n}" in doc_text)
chk("fig_sources_mentioned", all(x in doc_norm for x in ["Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv"]))

# 13) declarations / supplementary
decl_labels = ["伦理声明：", "数据与代码可用性：", "利益冲突声明与基金项目：", "作者贡献：", "AI使用声明：", "报告规范："]
for lab in decl_labels:
    chk("decl:" + lab, lab in doc_text)
chk("repo_statement_in_docx", "公开仓库" in doc_text and "作者信息页" in doc_text)
supp_lines = [s.strip()[2:].strip() for s in md_lines[supp_start:] if s.strip().startswith("- ")]
chk("supp_items_8", len(supp_lines) == 8, len(supp_lines))
chk("supp_items_present", all(re.sub(r"\s+", "", x) in doc_norm for x in supp_lines))
chk("no_author_info_footer", "收稿日期" not in doc_text and "作者简介" not in doc_text and "通信作者" not in doc_text)

# 14) markdown artifacts
chk("no_md_artifacts", all(x not in doc_text for x in ["**", "## ", "$$", "|---", "`"]))
chk("no_todo_placeholders", all(x not in doc_text for x in ["TODO", "待补", "???", "TBD", "占位"]))

# 15) PDF text sanity
chk("pdf_title_page1", re.sub(r"\s+", "", title) in re.sub(r"\s+", "", pdf[0].get_text()))
chk("pdf_tables_present", all(x in pdf_norm for x in ["表1", "表2", "表3"]))
chk("pdf_figures_present", "图3" in pdf_norm and "Figure3" in pdf_norm)
chk("pdf_no_todo", all(x not in pdf_text for x in ["TODO", "待补", "???", "TBD"]))
page_text_lens = [len(re.sub(r"\s+", "", pg.get_text())) for pg in pdf]
page_has_content = [(n > 120 or len(pg.get_images()) > 0) for n, pg in zip(page_text_lens, pdf)]
chk("pdf_all_pages_have_content", all(page_has_content), page_text_lens)
body_missing_pdf = []
for s in body_lines:
    s = s.strip()
    if not s or s.startswith("## ") or s.startswith("### ") or s == "$$" or s.startswith("\\"):
        continue
    if s.startswith("|") or s.startswith("**Table"):
        continue
    tn = re.sub(r"\s+", "", s.replace("**", ""))
    if tn and tn not in pdf_norm:
        body_missing_pdf.append(tn[:80])
chk("all_body_paragraphs_in_pdf", len(body_missing_pdf) == 0, body_missing_pdf[:3])
chk("pdf_total_images_3", sum(len(pg.get_images()) for pg in pdf) == 3,
    sum(len(pg.get_images()) for pg in pdf))
chk("pdf_page_numbers_1_to_n", all(
    re.search(r"^\s*%d\s*$" % (k + 1), pg.get_text(), re.M) for k, pg in enumerate(pdf)))
chk("pdf_minus_sign_preserved", "−40.14" in pdf_norm or "−40.14" in pdf_text, "−40.14")
chk("pdf_dagger_present", "†" in pdf_text)

n_fail = sum(1 for c in checks if not c["ok"])
summary = {
    "checks": len(checks),
    "failed": n_fail,
    "pass": n_fail == 0,
    "pdf_pages": pdf_pages,
    "docx_bytes": DOCX.stat().st_size,
    "pdf_bytes": PDF.stat().st_size,
    "md_sha256": md_sha,
    "docx_sha256": hashlib.sha256(DOCX.read_bytes()).hexdigest(),
    "pdf_sha256": hashlib.sha256(PDF.read_bytes()).hexdigest(),
    "checks_detail": checks,
}
OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: v for k, v in summary.items() if k != "checks_detail"}, ensure_ascii=False))
for c in checks:
    if not c["ok"]:
        print("FAILED:", c["name"], "->", c["detail"])
sys.exit(0 if n_fail == 0 else 1)
