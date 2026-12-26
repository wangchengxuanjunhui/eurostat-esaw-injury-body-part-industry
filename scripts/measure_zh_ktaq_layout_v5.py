# -*- coding: utf-8 -*-
"""统计 Manuscript_zh_v5_安全与环境工程_投稿排版.pdf 的分页、页面内容、字体与图表位置。"""
import re, json, sys
from pathlib import Path
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_injury_industry\stage3")
PDF = ROOT / "Manuscript_zh_v5_安全与环境工程_投稿排版.pdf"
OUT = SRC / "zh_ktaq_layout_meta_v5.json"

pdf = pymupdf.open(PDF)
pages = []
for k, pg in enumerate(pdf, 1):
    txt = pg.get_text()
    tn = re.sub(r"\s+", "", txt)
    pages.append({
        "page": k,
        "chars_nonws": len(tn),
        "images": len(pg.get_images()),
        "has_table1": "表1样本流与报告完整度" in tn,
        "has_table2": "表22024年21个行业非致死" in tn,
        "has_table3": "表32024年同国同年致死减非致死" in tn,
        "has_fig1": "图12014与2024年各国分解完整度" in tn,
        "has_fig2": "图22024年主样本21个行业" in tn,
        "has_fig3": "图3同国同年致死减非致死配对差" in tn,
        "rect": [round(pg.rect.width, 1), round(pg.rect.height, 1)],
    })
fonts = sorted({f[3] for pg in pdf for f in pg.get_fonts()})
meta = {
    "pdf": str(PDF),
    "pages": pdf.page_count,
    "page_rect_pt": [round(pdf[0].rect.width, 1), round(pdf[0].rect.height, 1)],
    "fonts": fonts,
    "page_chars_nonws": [p["chars_nonws"] for p in pages],
    "page_images": [p["images"] for p in pages],
    "table1_pages": [p["page"] for p in pages if p["has_table1"]],
    "table2_pages": [p["page"] for p in pages if p["has_table2"]],
    "table3_pages": [p["page"] for p in pages if p["has_table3"]],
    "fig1_pages": [p["page"] for p in pages if p["has_fig1"]],
    "fig2_pages": [p["page"] for p in pages if p["has_fig2"]],
    "fig3_pages": [p["page"] for p in pages if p["has_fig3"]],
    "pages_detail": pages,
}
OUT.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: v for k, v in meta.items() if k != "pages_detail"}, ensure_ascii=False, indent=2))
for p in pages:
    print(p["page"], p["chars_nonws"], "img", p["images"], [k for k in ("has_table1", "has_table2", "has_table3", "has_fig1", "has_fig2", "has_fig3") if p[k]])
