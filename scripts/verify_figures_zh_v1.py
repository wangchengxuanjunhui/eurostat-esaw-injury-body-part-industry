# -*- coding: utf-8 -*-
"""round-013 候选 3 中文投稿图件 v1 独立核验：
逐格解析 Manuscript_zh_v1_安全与环境工程.md 表2、表3，与阶段 2 results_stage2.json、
injury_industry_panel.csv 及 figures/ 下 4 个源数据 CSV 比对，并核对图像 600 dpi 与尺寸。
结果写 verify_figures_zh_v1.json 与 verify_figures_zh_v1_out.txt。
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat伤害部位行业"
S3 = BASE / "阶段3-Eurostat伤害部位行业"
FIG = S3 / "figures"
MD = S3 / "Manuscript_zh_v1_安全与环境工程.md"
SC = Path(__file__).resolve().parent

CHECKS = []
FAILS = []


def check(cond, name, detail=""):
    CHECKS.append(name)
    if not cond:
        FAILS.append({"check": name, "detail": str(detail)})
    return cond


def norm_num(s):
    return float(s.replace("−", "-").replace("–", "-").replace("—", "-").strip())


with open(S2 / "results_stage2.json", encoding="utf-8") as fh:
    R = json.load(fh)
md_text = MD.read_text(encoding="utf-8")
md_sha = hashlib.sha256(MD.read_bytes()).hexdigest()
check(md_sha == "110979b8dcb84f3cf797e344e794034389aee86a69a0af72c4801c711b816a17",
      "manuscript_sha256", md_sha)

BPS = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]
INDUSTRIES = [c for c in R["meta"]["nace_r2"] if c != "TOTAL"]
assert len(INDUSTRIES) == 21


# ------------------------------------------------------------ 解析稿件表2
def parse_table2(text):
    start = text.index("### 表2")
    end = text.index("### 表3")
    block = text[start:end]
    out = {}
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|") or line.startswith("|---") or "NACE行业" in line:
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) != 9:
            continue
        m = re.match(r"([A-U])\s+(.+)", parts[0])
        if not m:
            continue
        code = m.group(1)
        out[code] = {
            "name": m.group(2),
            "n": int(parts[1]),
            "lead": parts[2],
            "BP5": norm_num(parts[3]),
            "BP6": norm_num(parts[4]),
            "BP1": norm_num(parts[5]),
            "BP3": norm_num(parts[6]),
            "BP4": norm_num(parts[7]),
            "BP7": norm_num(parts[8]),
        }
    return out


# ------------------------------------------------------------ 解析稿件表3
def parse_table3(text):
    start = text.index("### 表3")
    end = text.index("### 3.4")
    block = text[start:end]
    out = {}
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|") or line.startswith("|---") or "NACE行业" in line:
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) != 7:
            continue
        m = re.match(r"(TOTAL|[A-U])\s+(.+)", parts[0])
        if not m:
            continue
        out[m.group(1)] = {
            "name": m.group(2),
            "n_pairs": int(parts[1]),
            "BP7": norm_num(parts[2]),
            "BP5": norm_num(parts[3]),
            "BP1": norm_num(parts[4]),
            "BP4": norm_num(parts[5]),
            "fat_median": float(parts[6]),
        }
    return out


T2 = parse_table2(md_text)
T3 = parse_table3(md_text)
check(len(T2) == 21 and sorted(T2) == sorted(INDUSTRIES), "table2_rows_21", len(T2))
check(len(T3) == 12 and set(T3) == {"TOTAL", "A", "C", "E", "F", "G", "H", "I", "M", "N", "O", "P"},
      "table3_rows_12", sorted(T3))

# ------------------------------------------------------------ 读源数据 CSV
def read_csv(name):
    with open(FIG / name, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


F1 = read_csv("Figure1_source.csv")
F2 = read_csv("Figure2_source.csv")
F3 = read_csv("Figure3_source.csv")
FS = read_csv("FigureS1_source.csv")

check(len(F1) == 124, "f1_rows_124", len(F1))
check(len(F2) == 176, "f2_rows_176", len(F2))
check(len(F3) == 16, "f3_rows_16", len(F3))
check(len(FS) == 30, "fS1_rows_30", len(FS))

# ------------------------------------------------------------ 图2 与表2、JSON
comp = R["composition"]["2024"]["D_GE4"]
for code, row in T2.items():
    block = comp[code]["main"]
    cats = block["categories"]
    check(row["n"] == block["n"], f"t2_n_{code}", (row["n"], block["n"]))
    for bp in ["BP5", "BP6", "BP1", "BP3", "BP4", "BP7"]:
        j = round(cats[bp]["median_pp"], 2)
        check(abs(row[bp] - j) < 1e-9, f"t2_{bp}_{code}", (row[bp], j))

# 表2 首位部位判定：比较 BP5 与 BP6 中位份额（并列允许）
for code, row in T2.items():
    bp5, bp6 = row["BP5"], row["BP6"]
    if abs(bp5 - bp6) < 1e-9:
        check("并列" in row["lead"], f"t2_lead_tie_{code}", row["lead"])
    elif bp5 > bp6:
        check(row["lead"] == "BP5", f"t2_lead_bp5_{code}", row["lead"])
    else:
        check(row["lead"] == "BP6", f"t2_lead_bp6_{code}", row["lead"])
check(sum(1 for r in T2.values() if r["lead"].startswith("BP5")) == 14, "t2_bp5_lead_14",
      [c for c, r in T2.items() if r["lead"].startswith("BP5")])
check(sum(1 for r in T2.values() if r["lead"] == "BP6") == 7, "t2_bp6_lead_7")

# Figure2_source 与 JSON 逐行
f2_index = {(r["nace_r2"], r["bodypart"]): r for r in F2}
check(len(f2_index) == 176, "f2_unique_176", len(f2_index))
for code in INDUSTRIES + ["TOTAL"]:
    block = comp[code]["main"]
    cats = block["categories"]
    for bp in BPS:
        r = f2_index[(code, bp)]
        v = cats[bp]
        check(int(r["n"]) == block["n"], f"f2_n_{code}_{bp}", (r["n"], block["n"]))
        check(abs(float(r["median_pct"]) - round(v["median_pp"], 2)) < 1e-9,
              f"f2_med_{code}_{bp}", (r["median_pct"], v["median_pp"]))
        check(abs(float(r["q1_pct"]) - round(v["q1_pp"], 2)) < 1e-9,
              f"f2_q1_{code}_{bp}", (r["q1_pct"], v["q1_pp"]))
        check(abs(float(r["q3_pct"]) - round(v["q3_pp"], 2)) < 1e-9,
              f"f2_q3_{code}_{bp}", (r["q3_pct"], v["q3_pp"]))
    for bp in ["BP5", "BP6", "BP1", "BP3", "BP4", "BP7"]:
        if code in T2:
            check(abs(T2[code][bp] - float(f2_index[(code, bp)]["median_pct"])) < 1e-9,
                  f"f2_vs_t2_{code}_{bp}")

# ------------------------------------------------------------ 图3 与表3、JSON
pm24 = R["paired_fat_minus_ge4"]["2024"]["main"]
pm14 = R["paired_fat_minus_ge4"]["2014"]["main"]
f3_index = {(r["year"], r["bodypart"]): r for r in F3}
check(len(f3_index) == 16, "f3_unique_16", len(f3_index))
for year, pm, n_exp in [("2024", pm24, 12), ("2014", pm14, 11)]:
    block = pm["TOTAL"]
    check(block["n_pairs"] == n_exp, f"f3_n_pairs_{year}", block["n_pairs"])
    for bp in BPS:
        r = f3_index[(year, bp)]
        v = block["categories"][bp]
        check(int(r["n_pairs"]) == n_exp, f"f3_n_{year}_{bp}", r["n_pairs"])
        for k in ["median_pp", "q1_pp", "q3_pp", "boot_ci_low_pp", "boot_ci_high_pp"]:
            check(abs(float(r[k]) - round(v[k], 2)) < 1e-9, f"f3_{k}_{year}_{bp}",
                  (r[k], v[k]))
        check(int(r["n_positive"]) == v["n_positive"] and int(r["n_negative"]) == v["n_negative"],
              f"f3_posneg_{year}_{bp}")
        check(abs(float(r["wilcoxon_p"]) - round(v["wilcoxon_p"], 6)) < 1e-9, f"f3_p_{year}_{bp}")
        check(abs(float(r["bh_q_wilcoxon"]) - round(v["bh_q_wilcoxon"], 6)) < 1e-9, f"f3_q_{year}_{bp}")
        check(int(r["q_lt_05"]) == int(v["bh_q_wilcoxon"] < 0.05), f"f3_qflag_{year}_{bp}")
        check(int(r["ci_excludes_zero"]) == int(v["boot_ci_low_pp"] > 0 or v["boot_ci_high_pp"] < 0),
              f"f3_ciflag_{year}_{bp}")

for code, row in T3.items():
    block = pm24[code]
    check(row["n_pairs"] == block["n_pairs"], f"t3_npairs_{code}", (row["n_pairs"], block["n_pairs"]))
    cats = block["categories"]
    for bp in ["BP7", "BP5", "BP1", "BP4"]:
        j = round(cats[bp]["median_pp"], 2)
        check(abs(row[bp] - j) < 1e-9, f"t3_{bp}_{code}", (row[bp], j))
    fm = round(R["fat_section_count_dist"]["2024"][code]["median"], 1)
    check(abs(row["fat_median"] - fm) < 1e-9, f"t3_fatmedian_{code}", (row["fat_median"], fm))
    if code == "TOTAL":
        for bp in BPS:
            check(abs(float(f3_index[("2024", bp)]["median_pp"]) - round(cats[bp]["median_pp"], 2)) < 1e-9,
                  f"t3_total_vs_f3_{bp}")
        for bp in ["BP7", "BP5", "BP1", "BP4"]:
            check(abs(row[bp] - float(f3_index[("2024", bp)]["median_pp"])) < 1e-9,
                  f"t3_total_vs_f3_{bp}")

# 2014 年表3 对照数值（正文 3.3）
for bp, exp in [("BP7", 39.69), ("BP5", -40.03), ("BP1", 17.51), ("BP4", 14.80)]:
    check(abs(round(pm14["TOTAL"]["categories"][bp]["median_pp"], 2) - exp) < 1e-9,
          f"2014_{bp}_{exp}")
# q<0.05 类别数：2024 5 个（BP7, BP5, BP6, BP1, BP4, BP3 共 6 个？）逐项按 J 判定
q24 = [bp for bp in BPS if pm24["TOTAL"]["categories"][bp]["bh_q_wilcoxon"] < 0.05]
q14 = [bp for bp in BPS if pm14["TOTAL"]["categories"][bp]["bh_q_wilcoxon"] < 0.05]
check(set(q24) == {"BP1", "BP3", "BP4", "BP5", "BP6", "BP7"}, "q24_set", q24)
check(set(q14) == {"BP1", "BP3", "BP4", "BP5", "BP6", "BP7"}, "q14_set", q14)

# ------------------------------------------------------------ 图1 与面板 CSV、JSON
panel = {}
with open(S2 / "injury_industry_panel.csv", encoding="utf-8-sig", newline="") as fh:
    for row in csv.DictReader(fh):
        if row["nace_r2"] == "TOTAL":
            panel[(int(row["year"]), row["geo"], row["severity"])] = row

check(len(F1) == 124, "f1_124")
missing_uk = [r for r in F1 if r["geo"] == "UK" and r["year"] == "2024"]
check(len(missing_uk) == 2 and all(r["state"] == "missing" for r in missing_uk), "f1_uk_missing")
for r in F1:
    yr, geo, sev = int(r["year"]), r["geo"], r["severity"]
    src = panel[(yr, geo, sev)]
    check(r["total"] == ("" if src["total"].strip() == "" else str(int(round(float(src["total"]))))),
          f"f1_total_{yr}_{geo}_{sev}")
    check(r["sum_cls"] == str(int(round(float(src["sum_cls"])))), f"f1_sum_{yr}_{geo}_{sev}")
    cs = src["completeness"].strip()
    exp_comp = round(float(cs) * 100.0, 4) if cs else None
    got_comp = "" if r["completeness_pct"] == "" else float(r["completeness_pct"])
    check((exp_comp is None and got_comp == "") or
          (exp_comp is not None and abs(got_comp - exp_comp) < 1e-9),
          f"f1_comp_{yr}_{geo}_{sev}", (r["completeness_pct"], src["completeness"]))
    check(int(r["valid"]) == int(src["valid"]) and int(r["zero_report"]) == int(src["zero_report"]),
          f"f1_flags_{yr}_{geo}_{sev}")
    check(int(r["country_flag_cells"]) == int(src["country_flag_cells"]), f"f1_flagcells_{yr}_{geo}_{sev}")

# 主样本与 JSON 一致
for yr, sev in [(2014, "D_GE4"), (2014, "FAT"), (2024, "D_GE4"), (2024, "FAT")]:
    got = sorted(r["geo"] for r in F1 if int(r["year"]) == yr and r["severity"] == sev and int(r["in_main_sample"]) == 1)
    exp = sorted(R["sample_flow"][str(yr)][sev]["TOTAL"]["main_countries"])
    check(got == exp, f"f1_main_{yr}_{sev}", (len(got), len(exp)))
    zeros = sorted(r["geo"] for r in F1 if int(r["year"]) == yr and r["severity"] == sev and r["state"] == "zero_report")
    check(zeros == sorted(R["sample_flow"][str(yr)][sev]["TOTAL"]["zero_countries"]),
          f"f1_zero_{yr}_{sev}", zeros)
    check(sum(1 for r in F1 if int(r["year"]) == yr and r["severity"] == sev and int(r["in_main_sample"]) == 1)
          == R["sample_flow"][str(yr)][sev]["TOTAL"]["n_main"], f"f1_nmain_{yr}_{sev}")

# 2014 旗标国
for geo in ["BE", "EL", "FR", "NL", "NO"]:
    rs = [r for r in F1 if int(r["year"]) == 2014 and r["geo"] == geo]
    check(len(rs) == 2 and all(int(r["country_flag_cells"]) > 0 and int(r["in_main_sample"]) == 0 for r in rs),
          f"f1_flag2014_{geo}")

# 标注值
for geo, exp in [("CH", 4.90), ("NO", 16.91), ("NL", 73.40)]:
    r = next(r for r in F1 if int(r["year"]) == 2024 and r["geo"] == geo and r["severity"] == "D_GE4")
    check(abs(float(r["completeness_pct"]) - exp) < 0.01, f"f1_low_{geo}", r["completeness_pct"])

# ------------------------------------------------------------ 图S1 与 JSON sensitivity
sc = R["sensitivity"]["completeness_thresholds"]
fSA = {(r["threshold"], r["severity"], r["bodypart"]): r for r in FS if r["panel"] == "A"}
check(len(fSA) == 15, "fS1_A_15", len(fSA))
for thr in ["0.8", "0.85", "0.9", "0.95", "all_valid"]:
    for sev, bps in [("D_GE4", ["BP5", "BP6"]), ("FAT", ["BP7"])]:
        d = sc[thr][sev]["TOTAL"]
        for bp in bps:
            r = fSA[(thr, sev, bp)]
            check(int(r["n_countries"]) == d["n"], f"fS1A_n_{thr}_{sev}_{bp}", (r["n_countries"], d["n"]))
            check(abs(float(r["median_pct"]) - round(d["medians_pp"][bp], 2)) < 1e-9,
                  f"fS1A_med_{thr}_{sev}_{bp}", (r["median_pct"], d["medians_pp"][bp]))
ft = R["sensitivity"]["fat_count_thresholds"]
fSB = {(r["threshold"], r["bodypart"]): r for r in FS if r["panel"] == "B"}
check(len(fSB) == 15, "fS1_B_15", len(fSB))
for thr in ["0", "10", "20", "30", "50"]:
    d = ft[thr]["TOTAL"]
    for bp in ["BP7", "BP5", "BP1"]:
        r = fSB[(thr, bp)]
        check(int(r["n_fat"]) == d["n_fat"] and int(r["n_pairs"]) == d["n_pairs"],
              f"fS1B_n_{thr}_{bp}", (r["n_fat"], r["n_pairs"]))
        check(abs(float(r["paired_median_pp"]) - round(d["paired_medians_pp"][bp], 2)) < 1e-9,
              f"fS1B_med_{thr}_{bp}", (r["paired_median_pp"], d["paired_medians_pp"][bp]))
# 正文 3.4 关键敏感性数字抽查
check(abs(round(sc["0.95"]["D_GE4"]["TOTAL"]["medians_pp"]["BP6"], 2) - 32.45) < 1e-9, "sens_bp6_095")
check(abs(round(sc["all_valid"]["D_GE4"]["TOTAL"]["medians_pp"]["BP5"], 2) - 40.63) < 1e-9, "sens_bp5_allvalid")
check(abs(round(ft["20"]["TOTAL"]["paired_medians_pp"]["BP7"], 2) - 50.62) < 1e-9, "sens_bp7_20")

# ------------------------------------------------------------ 图像文件
IMG_INFO = {}
for stem in ["Figure1_completeness", "Figure2_2024_composition",
             "Figure3_paired_difference", "FigureS1_sensitivity"]:
    png = FIG / (stem + ".png")
    tif = FIG / (stem + ".tif")
    check(png.exists() and tif.exists(), f"img_exists_{stem}")
    check(png.stat().st_size > 100_000 and tif.stat().st_size > 1_000_000, f"img_size_{stem}")
    im_png = Image.open(png)
    im_tif = Image.open(tif)
    check(im_png.size == im_tif.size, f"img_dims_equal_{stem}", (im_png.size, im_tif.size))
    check(abs(im_png.info["dpi"][0] - 600) < 0.1 and abs(im_png.info["dpi"][1] - 600) < 0.1,
          f"img_dpi_png_{stem}", im_png.info.get("dpi"))
    check(abs(im_tif.info["dpi"][0] - 600) < 0.1 and abs(im_tif.info["dpi"][1] - 600) < 0.1,
          f"img_dpi_tif_{stem}", im_tif.info.get("dpi"))
    w, h = im_png.size
    w_cm, h_cm = round(w / 600 * 2.54, 2), round(h / 600 * 2.54, 2)
    check(13.5 <= w_cm <= 16.5, f"img_width_cm_{stem}", w_cm)
    a = np.asarray(im_png.convert("RGB"))
    mask = (a < 245).any(axis=2)
    ys, xs = np.where(mask)
    margins = [int(xs.min()), int(w - 1 - xs.max()), int(ys.min()), int(h - 1 - ys.max())]
    check(min(margins) >= 5, f"img_no_clip_{stem}", margins)
    IMG_INFO[stem] = {"px": [w, h], "cm": [w_cm, h_cm], "dpi": im_png.info["dpi"],
                      "margins_px": margins, "png_bytes": png.stat().st_size,
                      "tif_bytes": tif.stat().st_size}

# ------------------------------------------------------------ figure_sources.json
with open(FIG / "figure_sources.json", encoding="utf-8") as fh:
    FS_JSON = json.load(fh)
check(len(FS_JSON["figures"]) == 4, "meta_4_figures", len(FS_JSON["figures"]))
for f in FS_JSON["figures"]:
    for k in ["file_png", "file_tif", "source_csv"]:
        check((FIG / f[k]).exists(), f"meta_file_{f['id']}_{k}", f[k])
check(FS_JSON["manuscript"] == MD.name, "meta_manuscript")
for ds in FS_JSON["data_sources"]:
    check((BASE / ds).exists(), f"meta_datasource_{ds}")

# ============================================================ 输出
res = {
    "stage": "阶段3-Eurostat伤害部位行业",
    "manuscript": MD.name,
    "manuscript_sha256": md_sha,
    "checks_total": len(CHECKS),
    "checks_passed": len(CHECKS) - len(FAILS),
    "fails": FAILS,
    "verdict": "PASS" if not FAILS else "FAIL",
    "table2_rows": len(T2),
    "table3_rows": len(T3),
    "figure1_rows": len(F1),
    "figure2_rows": len(F2),
    "figure3_rows": len(F3),
    "figureS1_rows": len(FS),
    "q_lt_05_counts": {
        "2024": sum(1 for r in F3 if r["year"] == "2024" and r["q_lt_05"] == "1"),
        "2014": sum(1 for r in F3 if r["year"] == "2014" and r["q_lt_05"] == "1"),
    },
    "images": IMG_INFO,
}
with open(SC / "verify_figures_zh_v1.json", "w", encoding="utf-8") as fh:
    json.dump(res, fh, ensure_ascii=False, indent=1)
with open(SC / "verify_figures_zh_v1_out.txt", "w", encoding="utf-8") as fh:
    fh.write(f"checks_total={len(CHECKS)} passed={len(CHECKS)-len(FAILS)} fails={len(FAILS)} verdict={res['verdict']}\n")
    for f in FAILS:
        fh.write("FAIL " + json.dumps(f, ensure_ascii=False) + "\n")
    for k, v in IMG_INFO.items():
        fh.write(f"{k} px={v['px']} cm={v['cm']} margins={v['margins_px']} png={v['png_bytes']} tif={v['tif_bytes']}\n")
print(f"checks_total={len(CHECKS)} passed={len(CHECKS)-len(FAILS)} fails={len(FAILS)} verdict={res['verdict']}")
for f in FAILS[:30]:
    print("FAIL", f)
for k, v in IMG_INFO.items():
    print(k, v["px"], v["cm"], v["margins_px"], v["png_bytes"], v["tif_bytes"])
