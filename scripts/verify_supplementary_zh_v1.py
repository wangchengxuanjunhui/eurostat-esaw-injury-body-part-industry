# -*- coding: utf-8 -*-
"""独立复核 round-013 候选 3 补充材料 v1：重读生成文件并与阶段2 JSON 逐项核对。"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
S2 = BASE / "论文流水线" / "阶段2-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
SUPP = S3 / "补充材料"

DATA = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
STROBE2 = S3 / "STROBE_checklist_zh_v2.md"
FIG = S3 / "figures"

checks = []
fails = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
    if not cond:
        fails.append(f"{name}: {detail}")


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def rows_of(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    return [ln for ln in lines if ln.startswith("|")]


def data_rows(path):
    """返回所有数据行（去掉表头与分隔行）。"""
    out = []
    for ln in rows_of(path):
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
            continue
        out.append(cells)
    return out


def f2(x):
    return f"{x:.2f}"


NAME_S1 = "补充表S1_样本流_国家名单与各国完整度_2014_2024.md"
NAME_S2 = "补充表S2_2024年21个行业样本覆盖与FAT计数中位.md"
NAME_S3 = "补充表S3_2014年与2024年全国层及计数充足行业FAT构成.md"
NAME_S4 = "补充表S4_全部行业配对差与2014年对照.md"
NAME_S5 = "补充表S5_敏感性_完整度门槛_FAT计数门槛_分母_EU27_旗标国_合并大类.md"
NAME_S6 = "补充表S6_年度描述序列与旗标_2014_2024.md"
NAME_S7 = "补充表S7_STROBE报告清单.md"
NAME_FIGPNG = "补充图S1_完整度与FAT计数门槛敏感性.png"
NAME_FIGTIF = "补充图S1_完整度与FAT计数门槛敏感性.tif"
NAME_FIGCSV = "补充图S1_source.csv"
NAME_CAP = "补充图注.md"
NAME_MANIFEST = "补充材料清单.md"
EXPECTED = [NAME_S1, NAME_S2, NAME_S3, NAME_S4, NAME_S5, NAME_S6, NAME_S7,
            NAME_FIGPNG, NAME_FIGTIF, NAME_FIGCSV, NAME_CAP, NAME_MANIFEST]

for n in EXPECTED:
    check(f"exists_{n}", (SUPP / n).exists())

# 构建记录的哈希与现有文件一致
build_rec = json.loads((SRC / "build_supplementary_zh_v1_check.json").read_text(encoding="utf-8"))
check("build_fails_0", build_rec["n_fails"] == 0)
for n in EXPECTED:
    p = SUPP / n
    check(f"sha_matches_build_{n}",
          p.exists() and build_rec["files"].get(n, {}).get("sha256") == sha256(p))

# S7 与 STROBE v2 逐字节一致；图件与源 CSV 与 figures 逐字节一致
check("s7_identical_strobe_v2", sha256(SUPP / NAME_S7) == sha256(STROBE2))
check("figpng_identical", sha256(SUPP / NAME_FIGPNG) == sha256(FIG / "FigureS1_sensitivity.png"))
check("figtif_identical", sha256(SUPP / NAME_FIGTIF) == sha256(FIG / "FigureS1_sensitivity.tif"))
check("figcsv_identical", sha256(SUPP / NAME_FIGCSV) == sha256(FIG / "FigureS1_source.csv"))

# 文本卫生与格式
for n in [NAME_S1, NAME_S2, NAME_S3, NAME_S4, NAME_S5, NAME_S6, NAME_CAP, NAME_MANIFEST]:
    t = (SUPP / n).read_text(encoding="utf-8")
    check(f"no_semi_{n}", "；" not in t)
    check(f"no_dash_{n}", "——" not in t)
    check(f"no_ell_{n}", "……" not in t)
    check(f"no_cnquote_{n}", "“" not in t and "”" not in t)
    for bad in ("TODO", "待补", "待确认", "草稿", "???", "TBD"):
        check(f"no_marker_{bad}_{n}", bad not in t)
    check(f"headed_{n}", t.startswith("#"))

# ---------- S1 ----------
r1 = data_rows(SUPP / NAME_S1)
# S1A: 4 rows with year in (2014,2024) and severity D_GE4/FAT and 16 cols
s1a = [r for r in r1 if len(r) == 16 and r[0] in ("2014", "2024") and r[1] in ("D_GE4", "FAT")]
check("s1a_rows_4", len(s1a) == 4, len(s1a))
for r in s1a:
    sf = DATA["sample_flow"][r[0]][r[1]]["TOTAL"]
    check(f"s1a_val_{r[0]}_{r[1]}",
          r[2] == str(sf["grid"]) and r[3] == str(sf["n_total_present"])
          and r[4] == str(sf["n_zero_zero_report"]) and r[5] == str(sf["n_valid"])
          and r[6] == str(sf["n_missing"]) and r[7] == str(sf["n_flagged_country_years"])
          and r[8] == f"{sf['completeness_median']:.4f}" and r[15] == str(sf["n_main"]),
          r[:9] + [r[15]])
# S1C: 124 detail rows: len 12, first cell year, third cell 国家
s1c = [r for r in r1 if len(r) == 12 and r[0] in ("2014", "2024") and r[3] in ("D_GE4", "FAT")]
check("s1c_rows_124", len(s1c) == 124, len(s1c))
main_cnt = {}
for r in s1c:
    if r[9] == "是":
        main_cnt[(r[0], r[3])] = main_cnt.get((r[0], r[3]), 0) + 1
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        check(f"s1c_main_{yr}_{sev}",
              main_cnt.get((yr, sev), 0) == DATA["sample_flow"][yr][sev]["TOTAL"]["n_main"],
              main_cnt.get((yr, sev), 0))
uk24 = [r for r in s1c if r[0] == "2024" and r[1] == "UK"]
check("s1c_uk_missing_2", len(uk24) == 2 and all(r[11] == "原表缺失" for r in uk24))
ie24fat = [r for r in s1c if r[0] == "2024" and r[1] == "IE" and r[3] == "FAT"]
check("s1c_ie_zero", len(ie24fat) == 1 and ie24fat[0][11] == "零值上报")
flag_rows = [r for r in s1c if "带b旗标" in r[11]]
flag_countries_2014 = sorted({r[1] for r in flag_rows if r[0] == "2014"})
check("s1c_flag_2014_5", flag_countries_2014 == sorted(DATA["flags"]["2014"]["geos"]), flag_countries_2014)
check("s1c_flag_2024_0", not [r for r in flag_rows if r[0] == "2024"])
s1_text = (SUPP / NAME_S1).read_text(encoding="utf-8")
check("s1_note_natfat20", "24国" in s1_text and "26国" in s1_text)

# ---------- S2 ----------
r2 = [r for r in data_rows(SUPP / NAME_S2) if len(r) == 14 and re.fullmatch(r"(TOTAL|[A-U])", r[0])]
check("s2_rows_22", len(r2) == 22, len(r2))
by_nace = {r[0]: r for r in r2}
for nace, r in by_nace.items():
    sf_dg = DATA["sample_flow"]["2024"]["D_GE4"][nace]
    sf_fat = DATA["sample_flow"]["2024"]["FAT"][nace]
    pair = DATA["paired_fat_minus_ge4"]["2024"]["main"][nace]
    check(f"s2_{nace}_dg", r[2] == str(sf_dg["n_main"]), (r[2], sf_dg["n_main"]))
    check(f"s2_{nace}_fat", r[3] == str(sf_fat["n_main"]))
    check(f"s2_{nace}_pairs", r[12] == str(pair["n_pairs"]))
cat_counts = {}
for r in r2:
    cat_counts[r[13]] = cat_counts.get(r[13], 0) + 1
check("s2_cat_counts", cat_counts.get("全国层参照") == 1 and cat_counts.get("计数充足行业") == 5
      and cat_counts.get("FAT计数未达标（探索性参考）") == 6
      and cat_counts.get("配对数不足10（不进入结论）") == 10, cat_counts)
check("s2_adeq_countries", [n for n in ["A", "C", "F", "G", "H"] if by_nace[n][13] == "计数充足行业"] == ["A", "C", "F", "G", "H"])
check("s2_T_12", by_nace["T"][2] == "12")
check("s2_U_fat_0", by_nace["U"][3] == "0" and by_nace["U"][4] == "—")

# ---------- S3 ----------
r3 = data_rows(SUPP / NAME_S3)
# S3A/S3B 12 data rows
s3d = [r for r in r3 if len(r) == 13 and re.fullmatch(r"(TOTAL|[A-U])", r[0])]
check("s3_rows_12", len(s3d) == 12, len(s3d))
for i, r in enumerate(s3d):
    year = "2024" if i < 6 else "2014"
    nace = r[0]
    blk = DATA["composition"][year]["FAT"][nace]["main"]
    check(f"s3_{year}_{nace}_n", r[2] == str(blk["n"]), (r[2], blk["n"]))
    for j, bp in enumerate(["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]):
        check(f"s3_{year}_{nace}_{bp}",
              r[4 + j] == f2(blk["categories"][bp]["median_pp"]),
              (r[4 + j], f2(blk["categories"][bp]["median_pp"])))
s3c = [r for r in r3 if len(r) == 8 and r[0].startswith("BP") or (len(r) == 8 and r[0].startswith("OTH"))]
check("s3c_rows_8", len(s3c) == 8, len(s3c))
s3_text = (SUPP / NAME_S3).read_text(encoding="utf-8")
check("s3_note_2014_8_30", "8至30起" in s3_text and "2至10起" not in s3_text)
check("s3_note_2024_range", "48.32%至65.52%" in s3_text and "15.38%至25.71%" in s3_text)

# ---------- S4 ----------
r4 = data_rows(SUPP / NAME_S4)
s4long = [r for r in r4 if len(r) == 10 and re.fullmatch(r"(TOTAL|[A-U])", r[0]) and r[3] in
          ("BP1头部", "BP2颈部", "BP3背部", "BP4躯干内脏", "BP5上肢", "BP6下肢", "BP7全身多处", "OTH其他部位")]
check("s4_long_rows_352", len(s4long) == 352, len(s4long))
# 2024 块 176 行，2014 块 176 行；核对 TOTAL 2024 BP7
tot24bp7 = [r for r in s4long if r[0] == "TOTAL" and r[3] == "BP7全身多处" and r[2] == "12"]
check("s4_total24_bp7", len(tot24bp7) == 1 and tot24bp7[0][4] == "50.62" and tot24bp7[0][9] == "0.0040",
      tot24bp7[:1])
check("s4_total24_bp5", any(r[0] == "TOTAL" and r[3] == "BP5上肢" and r[4] == "-40.14" for r in s4long))
check("s4_u2024_dash", any(r[0] == "U" and r[2] == "0" and r[3] == "BP7全身多处" and r[4] == "—" for r in s4long))
# S4C 6 行、S4D 8 行
# S4C 行形如 | 2024 | 主配对... | 12 | ...
s4c = [r for r in r4 if len(r) == 11 and r[0] in ("2014", "2024")]
check("s4c_rows_6", len(s4c) == 6, len(s4c))
s4d = [r for r in r4 if len(r) == 9 and r[0].startswith(("BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"))]
check("s4d_rows_8", len(s4d) == 8, len(s4d))
s4_text = (SUPP / NAME_S4).read_text(encoding="utf-8")
check("s4_note_2014_list", "2014年主配对数不低于10的行业为 A、B、C、F、G、I、M、N、O、Q 与 S 共11个行业" in s4_text)
check("s4_no_wrong_claim", "2014年主配对数不低于10的行业同样为上述11个行业" not in s4_text)

# ---------- S5 ----------
t5 = (SUPP / NAME_S5).read_text(encoding="utf-8")
for sec in ("S5A", "S5B", "S5C", "S5D", "S5E", "S5F", "S5G"):
    check(f"s5_has_{sec}", f"## {sec}" in t5 or f"### {sec}" in t5)
for token in ("40.63", "41.15", "32.45", "52.73", "53.16", "54.30", "50.77", "50.47",
              "-40.74", "-39.54", "2.27", "97.28", "73.36", "40.75", "30.80", "43.97", "42.71",
              "41.67", "46.93", "35.96"):
    check(f"s5_has_{token}", token in t5)
r5 = data_rows(SUPP / NAME_S5)
# S5F1: 22 rows with 10 cols starting NACE
s5f1 = [r for r in r5 if len(r) == 10 and re.fullmatch(r"(TOTAL|[A-U])", r[0])]
check("s5f1_rows_22", len(s5f1) == 22, len(s5f1))
# S5A1 5 rows D_GE4, S5A2 5 rows FAT
s5a1 = [r for r in r5 if len(r) == 11 and (r[0].startswith("全部valid") or r[0] in ("0.80", "0.85", "0.90（主样本）", "0.95"))]
# S5A1 与 S5A2 合计 10 行
check("s5a_rows_10", len(s5a1) == 10, len(s5a1))
# S5B1 5 rows with thr 0/10/20/30/50 and 19 cols
s5b1 = [r for r in r5 if len(r) == 19 and r[0] in ("0", "10", "20", "30", "50")]
check("s5b1_rows_5", len(s5b1) == 5, len(s5b1))
pairs_seq = [r[2] for r in s5b1]
check("s5b1_pairs_seq", pairs_seq == ["17", "13", "12", "11", "9"], pairs_seq)

# ---------- S6 ----------
r6 = data_rows(SUPP / NAME_S6)
s6a = [r for r in r6 if len(r) == 6 and r[0] in [str(y) for y in range(2014, 2025)]]
check("s6_rows_year_ge_11", len(s6a) >= 11, len(s6a))
s6_year_rows = [r for r in r6 if len(r) == 6 and re.fullmatch(r"20(1[4-9]|2[0-4])", r[0])]
check("s6a_rows_11", len(s6_year_rows) == 11, len(s6_year_rows))
s6b_rows = [r for r in r6 if len(r) == 5 and re.fullmatch(r"20(1[4-9]|2[0-4])", r[0])]
check("s6b_rows_11", len(s6b_rows) == 11, len(s6b_rows))
s6c = [r for r in r6 if len(r) == 12 and r[0] in ("BP1头部", "BP2颈部", "BP3背部", "BP4躯干内脏", "BP5上肢", "BP6下肢", "BP7全身多处", "OTH其他部位")]
check("s6c_d_rows_16", len(s6c) == 16, len(s6c))
t6 = (SUPP / NAME_S6).read_text(encoding="utf-8")
check("s6_total_15958", "15,958" in t6)
# 校验 2024 D_GE4 BP5 与 2024 FAT BP7
row_bp5 = [r for r in s6c if r[0] == "BP5上肢"]
check("s6_bp5_2024", len(row_bp5) == 2 and row_bp5[0][-1] == f2(DATA["annual_series"]["2024"]["D_GE4"]["medians_pp"]["BP5"])
      and row_bp5[1][-1] == f2(DATA["annual_series"]["2024"]["FAT"]["medians_pp"]["BP5"]))

# ---------- 清单与图注 ----------
man = (SUPP / NAME_MANIFEST).read_text(encoding="utf-8")
for n in EXPECTED:
    if n == NAME_MANIFEST:
        continue
    check(f"manifest_lists_{n}", n in man)
cap = (SUPP / NAME_CAP).read_text(encoding="utf-8")
for kw in ("补充图S1", "Panel A", "Panel B", "600 dpi", "15.82"):
    check(f"caption_has_{kw}", kw in cap)
check("manifest_refs_v2", "Manuscript_zh_v2_安全与环境工程.md" in man)

res = {
    "checks": checks,
    "fails": fails,
    "n_checks": len(checks),
    "n_fails": len(fails),
    "files": {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p)}
              for p in sorted(SUPP.iterdir()) if p.is_file()},
}
(SRC / "verify_supplementary_zh_v1.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"checks={len(checks)} fails={len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
