# -*- coding: utf-8 -*-
"""校验阶段 1 简报引用的关键数字与 stage1_injury_industry_check.json 一致。只读。"""
import json, hashlib, re
from pathlib import Path

S1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-Eurostat伤害部位行业")
J = json.loads((S1 / "stage1_injury_industry_check.json").read_text(encoding="utf-8"))
brief = S1 / "2026-12-26-Eurostat伤害部位行业-阶段1正式查新与可行性简报.md"
t = brief.read_text(encoding="utf-8")
fails = []
n = 0


def ck(cond, msg):
    global n
    n += 1
    if not cond:
        fails.append(msg)


ck(J["checks_passed"] == 9 and J["fails"] == [], "assertions")
ck(J["radar_subset_match"]["same"] is True, "radar same")
cov = J["coverage"]
ck(cov["2024"]["D_GE4"]["n_computable"] == 30 and cov["2024"]["D_GE4"]["missing"] == ["UK"], "2024 D_GE4 comp")
ck(cov["2024"]["D_GE4"]["completeness_median"] == 0.9937, "2024 dge4 med")
ck(cov["2024"]["D_GE4"]["completeness_min"] == 0.049, "2024 dge4 min")
ck(cov["2024"]["D_GE4"]["n_ge_090"] == 27, "2024 dge4 ge90")
ck(cov["2014"]["D_GE4"]["n_computable"] == 31 and cov["2014"]["D_GE4"]["n_ge_090"] == 28, "2014 dge4")
ck(cov["2014"]["D_GE4"]["completeness_median"] == 0.9945, "2014 dge4 med")
ck(cov["2024"]["FAT"]["n_computable"] == 30 and cov["2024"]["FAT"]["zero"] == ["IE"], "2024 FAT comp")
ck(cov["2024"]["FAT"]["completeness_median"] == 0.9716, "2024 FAT med")
ck(cov["2024"]["FAT"]["completeness_min"] == 0.0, "2024 FAT min")
ck(cov["2024"]["FAT"]["n_ge_090"] == 19, "2024 FAT ge90")
ck(cov["2024"]["FAT"]["n_unk_gt_20"] == 10, "2024 FAT unk")
ck(cov["2014"]["FAT"]["n_computable"] == 31 and cov["2014"]["FAT"]["n_ge_090"] == 18, "2014 FAT")
ck(cov["2014"]["FAT"]["completeness_median"] == 0.9362, "2014 FAT med")
sec = J["section_2024"]
from collections import Counter
c24 = Counter(v["top_bodypart"] for k, v in sec["D_GE4"].items() if k != "TOTAL")
ck(dict(c24) == {"BP5": 15, "BP6": 6}, "D_GE4 top count")
cfat = Counter(v["top_bodypart"] for k, v in sec["FAT"].items() if k != "TOTAL")
ck(dict(cfat) == {"BP7": 13, "BP1": 7}, "FAT top count")
ck(sec["D_GE4"]["TOTAL"]["n_countries"] == 30 and sec["D_GE4"]["TOTAL"]["median_share_top"] == 0.4063, "D_GE4 national top")
ck(sec["D_GE4"]["C"]["median_share_top"] == 0.5311, "C top")
ck(sec["D_GE4"]["I"]["median_share_top"] == 0.5001, "I top")
ck(sec["D_GE4"]["R"]["median_share_top"] == 0.4621, "R top")
ck(sec["D_GE4"]["G"]["median_share_top"] == 0.4202, "G top")
ck(sec["D_GE4"]["P"]["median_share_top"] == 0.4058, "P top")
ck(sec["D_GE4"]["F"]["median_share_top"] == 0.4056, "F top")
ck(sec["D_GE4"]["A"]["median_share_top"] == 0.4012, "A top")
ck(sec["FAT"]["B"]["n_total_ge_20"] == 0 and sec["FAT"]["F"]["n_total_ge_20"] == 10, "fat count F")
ck(sec["FAT"]["TOTAL"]["n_total_ge_20"] == 23 and sec["FAT"]["TOTAL"]["n_total_ge_50"] == 13, "fat count TOTAL")
ck(sec["FAT"]["H"]["n_total_ge_50"] == 4 and sec["FAT"]["A"]["n_total_ge_50"] == 3, "fat count 50")
ck("U" not in sec["FAT"], "U no fat")
ck(J["flags"]["2014"]["total"] == 1658 and J["flags"]["2014"]["n_geos"] == 5, "flags 2014")
ck(dict(J["flags"]["2014"]["top"]) == {"EL": {"b": 440}, "NL": {"b": 440}, "FR": {"b": 322}, "BE": {"b": 256}, "NO": {"b": 200}}, "flags top")
ck(J["flag_detail"]["2014"] == {"D_GE4": {"b": 1038}, "FAT": {"b": 620}}, "flag detail 2014")
ck(J["flags"]["2020"]["total"] == 12320 and J["flags"]["2020"]["n_geos"] == 28, "flags 2020")
ck(J["flags"]["2024"]["total"] == 0, "flags 2024")
ck(J["flags"]["2008"]["by_type"] == {"|C": 43}, "flags 2008")
p = J["paired_fat_minus_ge4_2024"]
ck(p["TOTAL"]["n_pairs_all"] == 29 and p["TOTAL"]["n_pairs_ge090"] == 17, "pairs TOTAL")
ck(p["TOTAL"]["targets"]["BP7"]["median_pp_all"] == 46.31 and p["TOTAL"]["targets"]["BP7"]["n_positive_all"] == 27, "BP7 total")
ck(p["TOTAL"]["targets"]["BP7"]["median_pp_ge090"] == 50.77 and p["TOTAL"]["targets"]["BP7"]["n_positive_ge090"] == 17, "BP7 ge90")
ck(p["TOTAL"]["targets"]["BP5"]["median_pp_all"] == -39.72 and p["TOTAL"]["targets"]["BP5"]["n_positive_all"] == 0, "BP5 total")
ck(p["TOTAL"]["targets"]["BP1"]["median_pp_all"] == 14.91 and p["TOTAL"]["targets"]["BP1"]["n_positive_all"] == 25, "BP1 total")
ck(p["TOTAL"]["targets"]["BP4"]["median_pp_all"] == 8.36 and p["TOTAL"]["targets"]["BP4"]["n_positive_all"] == 24, "BP4 total")
ck(p["TOTAL"]["targets"]["BP6"]["median_pp_all"] == -30.39 and p["TOTAL"]["targets"]["BP6"]["n_positive_all"] == 1, "BP6 total")
ck(p["TOTAL"]["targets"]["BP3"]["median_pp_all"] == -4.14 and p["TOTAL"]["targets"]["BP3"]["n_positive_all"] == 3, "BP3 total")
ck(p["B"]["targets"]["BP7"]["median_pp_all"] == 78.26 and p["B"]["n_pairs_all"] == 11 and p["B"]["targets"]["BP7"]["n_positive_all"] == 8, "B BP7")
ck(p["M"]["targets"]["BP7"]["median_pp_all"] == 73.78 and p["M"]["n_pairs_all"] == 12 and p["M"]["targets"]["BP7"]["n_positive_all"] == 9, "M BP7")
ck(p["D"]["targets"]["BP7"]["median_pp_all"] == 68.2 and p["D"]["n_pairs_all"] == 12 and p["D"]["targets"]["BP7"]["n_positive_all"] == 8, "D BP7")
ck(p["H"]["targets"]["BP7"]["median_pp_all"] == 55.26 and p["H"]["n_pairs_all"] == 26 and p["H"]["targets"]["BP7"]["n_positive_all"] == 23, "H BP7")
ck(p["K"]["targets"]["BP7"]["median_pp_all"] == 56.36 and p["K"]["n_pairs_all"] == 6 and p["K"]["targets"]["BP7"]["n_positive_all"] == 4, "K BP7")
ck(p["C"]["targets"]["BP5"]["median_pp_all"] == -51.64 and p["C"]["n_pairs_all"] == 26, "C BP5")
ck(p["I"]["targets"]["BP5"]["median_pp_all"] == -52.38 and p["I"]["n_pairs_all"] == 16, "I BP5")
ck(p["B"]["targets"]["BP1"]["median_pp_all"] == -6.6 and p["B"]["n_pairs_all"] == 11, "B BP1")
ck(p["I"]["targets"]["BP1"]["median_pp_all"] == 32.85 and p["I"]["targets"]["BP1"]["n_positive_all"] == 11, "I BP1")
ck(p["L"]["targets"]["BP1"]["median_pp_all"] == 89.45 and p["L"]["n_pairs_all"] == 7, "L BP1")
ch = J["change_2014_2024"]
ck(ch["D_GE4"]["n_common"] == 30 and ch["D_GE4"]["n_common_ge090"] == 27, "chg dge4 n")
ck(ch["D_GE4"]["all"]["BP5"]["median_pp_all"] == -1.37 and ch["D_GE4"]["all"]["BP5"]["n_up_all"] == 9, "chg BP5")
ck(ch["D_GE4"]["all"]["BP6"]["median_pp_all"] == 1.34 and ch["D_GE4"]["all"]["BP6"]["n_up_all"] == 21, "chg BP6")
ck(ch["D_GE4"]["all"]["BP7"]["median_pp_all"] == 0.75 and ch["D_GE4"]["all"]["BP7"]["n_up_all"] == 23, "chg BP7 dge4")
ck(ch["FAT"]["n_common"] == 29 and ch["FAT"]["n_common_ge090"] == 16, "chg fat n")
ck(ch["FAT"]["all"]["BP7"]["median_pp_all"] == 5.43 and ch["FAT"]["all"]["BP7"]["n_up_all"] == 19, "chg fat BP7")
ck(ch["FAT"]["all"]["BP4"]["median_pp_all"] == -3.31 and ch["FAT"]["all"]["BP4"]["n_up_all"] == 11, "chg fat BP4")
ck(ch["FAT"]["all"]["BP1"]["median_pp_all"] == -2.99 and ch["FAT"]["all"]["BP1"]["n_up_all"] == 8, "chg fat BP1")
# strings that should appear in the brief
for s in ["13,640", "0.9937", "0.9716", "1,658", "12,320", "78.26", "73.78", "56.36", "46.31", "-39.72", "50.77",
          "34/40", "安全与环境工程", "International Archives", "Journal of Occupational Medicine and Toxicology"]:
    ck(s in t, "brief contains " + s)
sha = hashlib.sha256(brief.read_bytes()).hexdigest()
out = dict(checks=n, fails=fails, brief_bytes=brief.stat().st_size, brief_chars=len(t), brief_sha256=sha)
(S1 / "stage1_brief_verify.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("CHECKS", n, "FAILS", len(fails), fails[:10])
print("bytes", brief.stat().st_size, "chars", len(t), "sha256", sha)
