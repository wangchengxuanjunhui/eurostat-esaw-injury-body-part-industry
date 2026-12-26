# -*- coding: utf-8 -*-
"""门 C 机械检查补充（OHER v2 排版成品）：PDF 文本层、版式残留、匿名禁词、数字 token 对账、表图与 OMML 结构。"""
import json, re, sys, hashlib
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
MD = D3 / "Manuscript_zh_v2_职业卫生与应急救援.md"
DOCX = D3 / "Manuscript_zh_v2_职业卫生与应急救援_投稿排版.docx"
PDF = D3 / "Manuscript_zh_v2_职业卫生与应急救援_投稿排版.pdf"
STROBE = D3 / "STROBE_checklist_zh_v2_职业卫生与应急救援.md"

try:
    import pymupdf as fitz
except Exception:
    import fitz
import docx

res = {"checks": [], "tokens": {}}


def add(name, ok, detail=""):
    res["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)})
    print(("PASS " if ok else "FAIL ") + name + (" | " + str(detail) if detail else ""))


md_text = MD.read_text(encoding="utf-8")
doc = docx.Document(str(DOCX))
docx_paras = [p.text for p in doc.paragraphs]
docx_tables = []
for t in doc.tables:
    for r in t.rows:
        for c in r.cells:
            docx_tables.append(c.text)
docx_text = "\n".join(docx_paras + docx_tables)

pdf = fitz.open(str(PDF))
page_texts = []
img_per_page = []
for i in range(pdf.page_count):
    pg = pdf.load_page(i)
    page_texts.append(pg.get_text("text"))
    img_per_page.append(len(pg.get_images(full=True)))
pdf_text = "\n".join(page_texts)
res["pdf_pages"] = pdf.page_count
res["page_chars"] = [len(re.sub(r"\s", "", t)) for t in page_texts]
res["images_per_page"] = img_per_page
pdf.close()

add("PDF 页数 9", res["pdf_pages"] == 9, res["pdf_pages"])
add("每页文本非空", all(c > 50 for c in res["page_chars"]), res["page_chars"])
add("图页各 1 张内嵌图（第 4、5、7 页）", img_per_page == [0, 0, 0, 1, 1, 0, 1, 0, 0], img_per_page)
page_num_ok = True
for i, t in enumerate(page_texts):
    lines = [ln.strip() for ln in t.splitlines() if ln.strip()]
    if not lines or str(i + 1) not in (lines[0], lines[-1]):
        page_num_ok = False
add("页脚页码 1 至 9 连续", page_num_ok)

norm = lambda s: re.sub(r"\s+", " ", s).replace("\u2212", "-").replace("\u2013", "-")
pdf_norm = norm(pdf_text)
md_norm = norm(md_text)
docx_norm = norm(docx_text)

residue_pat = {"**": r"\*\*", "##": r"##", "pipe_table": r"\|", "hr": r"---", "dollar": r"\$", "frac": r"\\frac", "times": r"\\times", "header": r"(?m)^# "}
residue = {k: len(re.findall(v, pdf_text)) for k, v in residue_pat.items()}
add("PDF 无 Markdown/LaTeX 残留", sum(residue.values()) == 0, residue)

unfin_pat = ["TODO", "FIXME", "待补", "待确认", "待定", "???", "？？？", "v0.", "v1.", "v2.", "Manuscript_draft"]
unfin = {k: pdf_text.count(k) for k in unfin_pat if pdf_text.count(k)}
add("PDF 无未完成标记", not unfin, unfin)

anon_terms = ["王呈瑄", "WANG Chengxuan", "中国矿业大学", "cumt.edu.cn", "16263597",
              "15905213607", "0009-0002-9609-2968", "github.com", "wangchengxuanjunhui",
              "作者简介", "通信作者", "收稿日期", "通信地址", "杨卫华", "YANG Weihua"]
anon_hits_pdf = {k: pdf_norm.count(k) for k in anon_terms if pdf_norm.count(k)}
anon_hits_docx = {k: docx_norm.count(k) for k in anon_terms if docx_norm.count(k)}
add("PDF 匿名 15 项禁词全阴性", not anon_hits_pdf, anon_hits_pdf)
add("DOCX 匿名 15 项禁词全阴性", not anon_hits_docx, anon_hits_docx)

refs_md = re.findall(r"\[(\d{1,2})\]", md_text.split("参考文献")[-1])
refs_pdf = re.findall(r"\[(\d{1,2})\]", pdf_norm)
refs_present = sorted(set(int(x) for x in refs_pdf if int(x) <= 15))
add("PDF 参考文献 [1] 至 [15] 齐全", refs_present == list(range(1, 16)), refs_present)

self_cn = pdf_norm.count("职业卫生与应急救援")
self_en = pdf_norm.count("Occupational Health and Emergency Rescue")
add("本刊自引文献本刊名出现（中文 3 条与英文 3 条）", self_cn >= 3 and self_en >= 3, {"cn": self_cn, "en": self_en})

anchors = ["欧洲主样本国家职业事故行业伤害部位构成与严重度梯度",
           "Industry-specific injury body-part composition and severity gradients",
           "【目的】", "【方法】", "【结果】", "【结论】", "Objective:", "Methods:", "Results:", "Conclusions:",
           "关键词：", "Keywords:", "1 引言", "2 资料与方法", "2.1 数据来源与指标", "2.2 样本构建与定义",
           "2.3 统计分析与报告", "2.4 偏倚与缺失", "3 结果", "3.1 样本与报告完整性", "3.2 2024年行业层非致死伤害部位构成",
           "3.3 同国同年致死减非致死配对差", "3.4 2014年对照、跨年变化与敏感性", "4 讨论", "5 结论", "声明",
           "参考文献", "补充材料", "表1 样本流与报告完整度", "表2 2024年21个行业非致死", "表3 2024年同国同年致死减非致死配对差",
           "表 1 样本流与报告完整度", "表 2 2024 年 21 个行业非致死", "表 3 2024 年同国同年致死减非致死配对差",
           "图 1 2014 与 2024 年各国分解完整度", "图 2 2024 年主样本 21 个行业", "图 3 同国同年致死减非致死配对差",
           "Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv",
           "Share", "(1)"]
missing_anchor = [a for a in anchors if a not in pdf_norm and a.replace(" ", "") not in re.sub(r"\s+", "", pdf_text)]
add("PDF 关键结构锚点齐全", not missing_anchor, missing_anchor)

# 数字 token 对账
def tokens(s):
    return [t.rstrip("%") for t in re.findall(r"(?<![0-9A-Za-z.\-])-?\d+(?:\.\d+)?%?", s)]

pdf_body_lines = []
for i, t in enumerate(page_texts):
    tt = re.sub(r"-\s*\n\s*", "-", t)
    for ln in tt.splitlines():
        if ln.strip() == str(i + 1):
            continue
        pdf_body_lines.append(ln)
pdf_body = norm("\n".join(pdf_body_lines))
md_body = norm(md_text)
md_tok = Counter(tokens(md_body))
pdf_tok = Counter(tokens(pdf_body))
docx_body = norm("\n".join(docx_paras) + "\n" + "\n".join(docx_tables))
docx_tok = Counter(tokens(docx_body))
md_missing_in_pdf = sorted(k for k in md_tok if k not in pdf_tok)
md_missing_in_docx = sorted(k for k in md_tok if k not in docx_tok)
extra_pdf = sorted(set(pdf_tok) - set(md_tok))
extra_docx = sorted(set(docx_tok) - set(md_tok))
res["tokens"] = {
    "md_distinct": len(md_tok), "pdf_distinct": len(pdf_tok), "docx_distinct": len(docx_tok),
    "md_missing_in_pdf": md_missing_in_pdf, "md_missing_in_docx": md_missing_in_docx,
    "extra_pdf": extra_pdf, "extra_docx": extra_docx,
}
add("源稿数字 token 全部见于 PDF", not md_missing_in_pdf, md_missing_in_pdf)
add("源稿数字 token 全部见于 DOCX", not md_missing_in_docx, md_missing_in_docx)
add("PDF 无源稿外数字（页码除外）", set(extra_pdf) <= {str(i) for i in range(1, 10)}, extra_pdf)
add("DOCX 无源稿外数字", not extra_docx, extra_docx)

# DOCX 结构
sec = doc.sections[0]
res["docx"] = {
    "tables": [len(t.rows) for t in doc.tables],
    "inline_images": len(doc.inline_shapes),
    "sections": len(doc.sections),
    "paras": len([p for p in doc.paragraphs if p.text.strip()]),
    "two_column": sec._sectPr.xpath("./w:cols/@w:num"),
    "width_cm": round(sec.page_width.cm, 2), "height_cm": round(sec.page_height.cm, 2),
    "omml_nodes": doc.element.xml.count("oMath"),
}
add("DOCX 3 个表行数 12/22/13", res["docx"]["tables"] == [12, 22, 13], res["docx"]["tables"])
add("DOCX 3 张内嵌图", res["docx"]["inline_images"] == 3, res["docx"]["inline_images"])
add("DOCX 单栏 A4", res["docx"]["sections"] == 1 and res["docx"]["width_cm"] == 21.0 and res["docx"]["height_cm"] == 29.7, res["docx"])
add("DOCX 含原生 OMML 公式", res["docx"]["omml_nodes"] >= 1, res["docx"]["omml_nodes"])

# 表格数值抽查（与源稿逐格一致）
exp_t1 = [("有TOTAL数据的国家数", "31", "30（英国缺失）"), ("同国同年主配对数", "11", "12")]
t1_ok = True
for label, a, b in exp_t1:
    row = next((r for r in doc.tables[0].rows if r.cells[0].text == label), None)
    if row is None or row.cells[1].text != a or row.cells[2].text != b:
        t1_ok = False
add("表1 关键格复算一致", t1_ok)
row_c = next((r for r in doc.tables[1].rows if r.cells[0].text == "C 制造"), None)
add("表2 C制造业关键格一致", row_c is not None and row_c.cells[3].text == "53.38" and row_c.cells[4].text == "25.47")
row_tot = next((r for r in doc.tables[2].rows if r.cells[0].text == "TOTAL 全国层"), None)
add("表3 全国层关键格一致", row_tot is not None and row_tot.cells[1].text == "12" and row_tot.cells[2].text == "50.62")

for lbl, p in [("md", MD), ("docx", DOCX), ("pdf", PDF), ("strobe", STROBE)]:
    res[f"{lbl}_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
    res[f"{lbl}_size"] = p.stat().st_size

fails = [c for c in res["checks"] if not c["ok"]]
res["n_checks"] = len(res["checks"])
res["n_fails"] = len(fails)
res["verdict"] = "PASS" if not fails else "FAIL"
(SRC / "gateC_zh_v2_oher_extra_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"n_checks": res["n_checks"], "n_fails": res["n_fails"], "verdict": res["verdict"]}, ensure_ascii=False))
sys.exit(0 if not fails else 1)
