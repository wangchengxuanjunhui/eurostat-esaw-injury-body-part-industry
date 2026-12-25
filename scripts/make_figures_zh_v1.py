# -*- coding: utf-8 -*-
"""round-013 候选 3（Eurostat ESAW 行业 × 伤害部位 hsw_n2_06）
按《安全与环境工程》投稿须知与 2026-12-25 质量标准（600 dpi）生成中文投稿稿图件：
  图1 2014 与 2024 年各国分解完整度（D_GE4 与 FAT），0.90 门槛线，零值国以 0 标示，
      2014 年 b 旗标国空心标示
  图2 2024 年主样本 21 个行业（与 TOTAL 全国层参照）D_GE4 8 类伤害部位中位份额热图，
      n 为主样本国家数
  图3 全国层同国同年致死减非致死配对差，2024 年主配对 n=12 与 2014 年主配对 n=11，
      点和区间为中位差与 bootstrap 95% 区间
  补充图S1 完整度门槛与 FAT 计数门槛敏感性（2024 年）

数据全部直接读自阶段 2 的 results_stage2.json 与 injury_industry_panel.csv，不重算。
输出目录：论文流水线/阶段3-Eurostat伤害部位行业/figures/
  Figure1_completeness.png/.tif, Figure1_source.csv
  Figure2_2024_composition.png/.tif, Figure2_source.csv
  Figure3_paired_difference.png/.tif, Figure3_source.csv
  FigureS1_sensitivity.png/.tif, FigureS1_source.csv
  figure_sources.json
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat伤害部位行业"
S3 = BASE / "阶段3-Eurostat伤害部位行业"
OUT = S3 / "figures"
OUT.mkdir(exist_ok=True)

with open(S2 / "results_stage2.json", encoding="utf-8") as fh:
    R = json.load(fh)

# ------------------------------------------------------------------ panel CSV
PANEL = {}
with open(S2 / "injury_industry_panel.csv", encoding="utf-8-sig") as fh:
    for row in csv.DictReader(fh):
        if row["nace_r2"] == "TOTAL":
            PANEL[(int(row["year"]), row["geo"], row["severity"])] = row

BPS = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]
LABEL_CN = {
    "BP1": "头部", "BP2": "颈部", "BP3": "背部", "BP4": "躯干内脏",
    "BP5": "上肢", "BP6": "下肢", "BP7": "全身多处", "OTH": "其他部位",
}
BODY_HEAD = {"BP1": "BP1\n头部", "BP2": "BP2\n颈部", "BP3": "BP3\n背部",
             "BP4": "BP4\n躯干内脏", "BP5": "BP5\n上肢", "BP6": "BP6\n下肢",
             "BP7": "BP7\n全身多处", "OTH": "OTH\n其他部位"}

NACE_CN = {
    "TOTAL": "全国层", "A": "农林渔", "B": "采矿", "C": "制造", "D": "电力与燃气",
    "E": "供水与排水", "F": "建筑", "G": "批发零售", "H": "运输仓储",
    "I": "住宿餐饮", "J": "信息通信", "K": "金融保险", "L": "房地产",
    "M": "专业科技", "N": "行政支持", "O": "公共管理", "P": "教育",
    "Q": "卫生社会工作", "R": "娱乐文化", "S": "其他服务", "T": "家庭活动",
    "U": "境外组织",
}
INDUSTRIES = [c for c in R["meta"]["nace_r2"] if c != "TOTAL"]
assert len(INDUSTRIES) == 21, INDUSTRIES
FLAG_2014 = set(R["flags"]["2014"]["geos"])
assert FLAG_2014 == {"BE", "EL", "FR", "NL", "NO"}, FLAG_2014

BLUE = "#2166ac"
ORANGE = "#d95f02"
GREY = "#666666"
W_IN = 16.0 / 2.54

plt.rcParams.update({
    "font.family": "SimSun",
    "axes.unicode_minus": False,
    "font.size": 7.5,
    "axes.titlesize": 8,
    "axes.labelsize": 7.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 6.6,
    "figure.dpi": 150,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "mathtext.default": "regular",
})


def save(fig, stem):
    fig.savefig(OUT / (stem + ".png"), dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    fig.savefig(OUT / (stem + ".tif"), dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    plt.close(fig)


def fnum(x, nd=2):
    return None if x is None else round(float(x), nd)


# ================================================================== 数据校验
def build_figure1_rows():
    rows = []
    for year in (2014, 2024):
        geos = {g for (y, g, _s) in PANEL if y == year}
        if year == 2014:
            geos = set(R["meta"]["countries"])
        for geo in sorted(geos):
            for sev in ("D_GE4", "FAT"):
                r = PANEL[(year, geo, sev)]
                tot_s = r["total"].strip()
                total = float(tot_s) if tot_s else None
                sum_cls = float(r["sum_cls"]) if r["sum_cls"].strip() else 0.0
                comp_s = r["completeness"].strip()
                comp = float(comp_s) if comp_s else None
                valid = int(r["valid"])
                zero = int(r["zero_report"])
                flag = int(r["country_flag_cells"])
                fat_n = float(r["national_fat_total"]) if r["national_fat_total"].strip() else None
                if total is None:
                    in_main = 0
                    state = "missing"
                elif zero == 1:
                    in_main = 0
                    state = "zero_report"
                else:
                    eligible = (valid == 1 and comp is not None and comp >= 0.90 and flag == 0)
                    if sev == "FAT":
                        eligible = eligible and (fat_n is not None and fat_n >= 20.0)
                    in_main = int(eligible)
                    state = "valid"
                rows.append({
                    "year": year, "geo": geo, "severity": sev,
                    "total": None if total is None else int(round(total)),
                    "sum_cls": int(round(sum_cls)),
                    "completeness_pct": None if comp is None else round(comp * 100.0, 4),
                    "valid": valid, "zero_report": zero, "country_flag_cells": flag,
                    "state": state, "in_main_sample": in_main,
                })
    return rows


def check_all():
    # 1) 样本流与 JSON 一致
    expect = {
        (2014, "D_GE4"): dict(total=31, zero=0, valid=31, main=25),
        (2014, "FAT"): dict(total=31, zero=0, valid=31, main=12),
        (2024, "D_GE4"): dict(total=30, zero=0, valid=30, main=27),
        (2024, "FAT"): dict(total=30, zero=1, valid=29, main=14),
    }
    for (yr, sev), e in expect.items():
        flow = R["sample_flow"][str(yr)][sev]["TOTAL"]
        assert flow["n_total_present"] == e["total"], (yr, sev, flow["n_total_present"])
        assert flow["n_zero_zero_report"] == e["zero"], (yr, sev, flow["n_zero_zero_report"])
        assert flow["n_valid"] == e["valid"], (yr, sev, flow["n_valid"])
        assert flow["n_main"] == e["main"], (yr, sev, flow["n_main"])
    # 2) 完整度中位数与表1一致
    med = {
        (2014, "D_GE4"): 0.9945, (2014, "FAT"): 0.9362,
        (2024, "D_GE4"): 0.9937, (2024, "FAT"): 0.9755,
    }
    for (yr, sev), v in med.items():
        got = round(R["sample_flow"][str(yr)][sev]["TOTAL"]["completeness_median"], 4)
        assert abs(got - v) < 1e-9, (yr, sev, got, v)
    # 3) 2024 年构成关键值
    c = R["composition"]["2024"]
    assert c["D_GE4"]["TOTAL"]["main"]["n"] == 27
    assert round(c["D_GE4"]["TOTAL"]["main"]["categories"]["BP5"]["median_pp"], 2) == 41.15
    assert round(c["D_GE4"]["TOTAL"]["main"]["categories"]["BP6"]["median_pp"], 2) == 32.03
    assert round(c["FAT"]["TOTAL"]["main"]["n"], 2) == 14
    assert round(c["FAT"]["TOTAL"]["main"]["categories"]["BP7"]["median_pp"], 2) == 53.16
    c24 = c["D_GE4"]
    assert round(c24["C"]["main"]["categories"]["BP5"]["median_pp"], 2) == 53.38
    assert round(c24["I"]["main"]["categories"]["BP5"]["median_pp"], 2) == 50.35
    assert round(c24["R"]["main"]["categories"]["BP6"]["median_pp"], 2) == 46.21
    assert round(c24["R"]["main"]["categories"]["BP5"]["median_pp"], 2) == 27.89
    assert round(c24["C"]["main"]["categories"]["BP5"]["median_pp"], 2) == 53.38
    # 4) 配对主样本 n 与关键区间
    assert R["paired_fat_minus_ge4"]["2024"]["main"]["TOTAL"]["n_pairs"] == 12
    assert R["paired_fat_minus_ge4"]["2014"]["main"]["TOTAL"]["n_pairs"] == 11
    p24 = R["paired_fat_minus_ge4"]["2024"]["main"]["TOTAL"]["categories"]
    assert round(p24["BP7"]["median_pp"], 2) == 50.62
    assert round(p24["BP7"]["boot_ci_low_pp"], 2) == 38.91
    assert round(p24["BP7"]["boot_ci_high_pp"], 2) == 57.78
    assert round(p24["BP7"]["bh_q_wilcoxon"], 4) == 0.0040
    assert round(p24["BP5"]["median_pp"], 2) == -40.14
    assert round(p24["BP1"]["median_pp"], 2) == 16.02
    assert round(p24["BP4"]["median_pp"], 2) == 8.68
    # 5) 面板构建后的主样本名单与 JSON 一致
    rows = build_figure1_rows()
    for yr in (2014, 2024):
        for sev in ("D_GE4", "FAT"):
            got = sorted(r["geo"] for r in rows if r["year"] == yr and r["severity"] == sev and r["in_main_sample"] == 1)
            exp = sorted(R["sample_flow"][str(yr)][sev]["TOTAL"]["main_countries"])
            assert got == exp, (yr, sev, got, exp)
            zeros = sorted(r["geo"] for r in rows if r["year"] == yr and r["severity"] == sev and r["state"] == "zero_report")
            assert zeros == sorted(R["sample_flow"][str(yr)][sev]["TOTAL"]["zero_countries"]), (yr, sev, zeros)
    # 6) 2014 旗标国与标注值
    for geo in FLAG_2014:
        r = next(r for r in rows if r["year"] == 2014 and r["geo"] == geo and r["severity"] == "D_GE4")
        assert r["country_flag_cells"] > 0 and r["in_main_sample"] == 0, geo
    for geo, comp in [("CH", 4.90), ("NO", 16.91), ("NL", 73.40)]:
        r = next(r for r in rows if r["year"] == 2024 and r["geo"] == geo and r["severity"] == "D_GE4")
        assert abs(r["completeness_pct"] - comp) < 0.05, (geo, r["completeness_pct"])
    return rows


# ================================================================== 源数据 CSV
def write_source_csvs(fig1_rows):
    # Figure1_source.csv
    with open(OUT / "Figure1_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["year", "geo", "severity", "total", "sum_cls",
                                           "completeness_pct", "valid", "zero_report",
                                           "country_flag_cells", "state", "in_main_sample"])
        w.writeheader()
        for r in fig1_rows:
            w.writerow(r)

    # Figure2_source.csv（2024 年 D_GE4 21 个行业 + TOTAL 参照，8 类，长表）
    with open(OUT / "Figure2_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "severity", "nace_r2", "nace_label_cn", "n", "bodypart",
                    "label_cn", "median_pct", "q1_pct", "q3_pct"])
        comp = R["composition"]["2024"]["D_GE4"]
        for ind in INDUSTRIES + ["TOTAL"]:
            block = comp[ind]["main"]
            cats = block["categories"]
            assert set(cats) == set(BPS), ind
            for bp in BPS:
                v = cats[bp]
                w.writerow([2024, "D_GE4", ind, NACE_CN[ind], block["n"], bp, LABEL_CN[bp],
                            fnum(v["median_pp"]), fnum(v["q1_pp"]), fnum(v["q3_pp"])])

    # Figure3_source.csv（2024 与 2014 年主配对差，长表）
    with open(OUT / "Figure3_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "n_pairs", "bodypart", "label_cn", "median_pp", "q1_pp", "q3_pp",
                    "boot_ci_low_pp", "boot_ci_high_pp", "n_positive", "n_negative",
                    "wilcoxon_p", "bh_q_wilcoxon", "sign_test_p", "perm_mean_p",
                    "ci_excludes_zero", "q_lt_05"])
        for yr in ("2024", "2014"):
            block = R["paired_fat_minus_ge4"][yr]["main"]["TOTAL"]
            cats = block["categories"]
            assert set(cats) == set(BPS), yr
            for bp in BPS:
                v = cats[bp]
                ci_ex = int(v["boot_ci_low_pp"] > 0 or v["boot_ci_high_pp"] < 0)
                qlt = int(v["bh_q_wilcoxon"] < 0.05)
                w.writerow([int(yr), block["n_pairs"], bp, LABEL_CN[bp],
                            fnum(v["median_pp"]), fnum(v["q1_pp"]), fnum(v["q3_pp"]),
                            fnum(v["boot_ci_low_pp"]), fnum(v["boot_ci_high_pp"]),
                            v["n_positive"], v["n_negative"],
                            round(v["wilcoxon_p"], 6), round(v["bh_q_wilcoxon"], 6),
                            round(v["sign_test_p"], 6), round(v["perm_mean_p"], 6),
                            ci_ex, qlt])

    # FigureS1_source.csv（2024 年敏感性：完整度门槛 + FAT 计数门槛）
    with open(OUT / "FigureS1_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["panel", "year", "threshold", "severity", "n_countries",
                    "bodypart", "label_cn", "median_pct", "n_fat", "n_pairs",
                    "paired_median_pp"])
        sc = R["sensitivity"]["completeness_thresholds"]
        key_cats = {"D_GE4": ["BP5", "BP6"], "FAT": ["BP7"]}
        for thr in ["0.8", "0.85", "0.9", "0.95", "all_valid"]:
            for sev in ("D_GE4", "FAT"):
                d = sc[thr][sev]["TOTAL"]
                for bp in key_cats[sev]:
                    w.writerow(["A", 2024, thr, sev, d["n"], bp, LABEL_CN[bp],
                                fnum(d["medians_pp"][bp]), "", "", ""])
        ft = R["sensitivity"]["fat_count_thresholds"]
        for thr in ["0", "10", "20", "30", "50"]:
            d = ft[thr]["TOTAL"]
            for bp in ["BP7", "BP5", "BP1"]:
                w.writerow(["B", 2024, thr, "paired", "", bp, LABEL_CN[bp], "",
                            d["n_fat"], d["n_pairs"], fnum(d["paired_medians_pp"][bp])])

    # 元数据
    meta = {
        "stage": "阶段3-Eurostat伤害部位行业",
        "manuscript": "Manuscript_zh_v1_安全与环境工程.md",
        "created": "2026-12-26",
        "script": "_src/round013_injury_industry/stage3/make_figures_zh_v1.py",
        "journal_spec": {"width_cm": 16.0, "font": "SimSun", "font_size_pt": 7.5,
                         "dpi_png": 600, "dpi_tif": 600},
        "data_sources": [
            "阶段2-Eurostat伤害部位行业/results_stage2.json",
            "阶段2-Eurostat伤害部位行业/injury_industry_panel.csv",
        ],
        "figures": [
            {"id": "图1", "file_png": "Figure1_completeness.png",
             "file_tif": "Figure1_completeness.tif", "source_csv": "Figure1_source.csv",
             "panels": "上下两栏：A 2014年（31国）；B 2024年（30国，UK缺失）；国家横轴按2024年D_GE4完整度排序，纵轴分解完整度，D_GE4圆点与FAT三角分列两侧，横虚线0.90门槛，零值国空心菱形记0，2014年5个b旗标国空心标示",
             "values_from": "injury_industry_panel.csv 2014 与 2024 年各国两严重度 total/sum_cls/completeness/valid/zero_report/country_flag_cells/national_fat_total；样本流与 results_stage2.json sample_flow 一致"},
            {"id": "图2", "file_png": "Figure2_2024_composition.png",
             "file_tif": "Figure2_2024_composition.tif", "source_csv": "Figure2_source.csv",
             "panels": "2024年D_GE4主样本21个行业（n=12至28）与TOTAL全国层参照（n=27）的8类伤害部位中位份额热图，行按上肢BP5中位份额降序，单元格数值为中位份额（%），色标0至60",
             "values_from": "results_stage2.json composition.2024.D_GE4 各行业 main.categories，与表2逐格一致"},
            {"id": "图3", "file_png": "Figure3_paired_difference.png",
             "file_tif": "Figure3_paired_difference.tif", "source_csv": "Figure3_source.csv",
             "panels": "A 2024年全国层主配对（n=12）；B 2014年全国层主配对（n=11）；点为同国同年FAT减D_GE4中位差，误差线为bootstrap 95%区间，实心表示BH q<0.05，空心表示BH q>=0.05",
             "values_from": "results_stage2.json paired_fat_minus_ge4.2024.main.TOTAL 与 2014.main.TOTAL，与表3全国层行一致"},
            {"id": "图S1", "file_png": "FigureS1_sensitivity.png",
             "file_tif": "FigureS1_sensitivity.tif", "source_csv": "FigureS1_source.csv",
             "panels": "A 2024年完整度门槛0.80至0.95与全部valid下D_GE4上肢与下肢、FAT全身多处的全国层中位份额；B 2024年FAT计数门槛0至50下全国层配对中位差（全身多处、上肢与头部）与配对数",
             "values_from": "results_stage2.json sensitivity.completeness_thresholds 与 sensitivity.fat_count_thresholds"},
        ],
    }
    with open(OUT / "figure_sources.json", "w", encoding="utf-8") as fh:
        json.dump(meta, fh, ensure_ascii=False, indent=1)


# ================================================================== 图1
def fig1(rows):
    """2014 与 2024 年各国分解完整度（上下两栏，国家在横轴，横虚线为 0.90 门槛）。"""
    by = {(r["year"], r["geo"], r["severity"]): r for r in rows}
    geos = sorted(R["meta"]["countries"])

    def key2024(g):
        r = by[(2024, g, "D_GE4")]
        if r["state"] == "missing":
            return (3, g)
        if r["state"] == "zero_report":
            return (2, g)
        return (0, -(r["completeness_pct"] or 0.0))
    order = sorted(geos, key=key2024)
    xpos = {g: i for i, g in enumerate(order)}
    x = np.arange(len(order))

    fig, axes = plt.subplots(2, 1, figsize=(W_IN, 5.4), sharex=True,
                             gridspec_kw={"height_ratios": [1, 1], "hspace": 0.22})
    for ax, year, title in [(axes[0], 2014, "A. 2014年（31国）"),
                            (axes[1], 2024, "B. 2024年（30国，英国缺失）")]:
        ax.axhspan(90, 100, color="#efefef", zorder=0, lw=0)
        ax.axhline(90, color="#444444", ls="--", lw=0.9, zorder=1)
        for g in order:
            i = xpos[g]
            rd = by[(year, g, "D_GE4")]
            rf = by[(year, g, "FAT")]
            if rd["state"] == "missing":
                ax.text(i, 4.0, "无数据", fontsize=5.8, color="#999999",
                        va="bottom", ha="center", rotation=90)
                continue
            flagged = (year == 2014 and g in FLAG_2014)
            for sev, row, off, marker, col in [("D_GE4", rd, -0.17, "o", BLUE),
                                               ("FAT", rf, 0.17, "^", ORANGE)]:
                mfc = "white" if flagged else col
                if row["state"] == "zero_report":
                    ax.plot(i + off, 0.0, marker="D", ms=3.0, mfc="white", mec=col,
                            mew=0.8, ls="none", zorder=3)
                else:
                    ax.plot(i + off, row["completeness_pct"], marker=marker, ms=3.0,
                            mfc=mfc, mec=col, mew=0.7, ls="none", zorder=3)
        ax.set_ylim(-4, 104)
        ax.set_yticks([0, 20, 40, 60, 80, 100])
        ax.set_ylabel("分解完整度（%）", labelpad=2)
        ax.set_title(title, loc="left", pad=3)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(axis="x", length=2.2, pad=1.5)

    # 2024 年低完整度标注（与正文 2.4 节一致；错开高度避免与点或门槛线重叠）
    ann = {"CH": ("4.90%", -1.1, 1.2, "right"), "NO": ("16.91%", 0.5, 28.0, "center"),
           "NL": ("73.40%", 0.5, 63.0, "center")}
    ax = axes[1]
    for g, (lab, dx, ytxt, ha) in ann.items():
        ax.annotate(lab, (xpos[g] - 0.17, by[(2024, g, "D_GE4")]["completeness_pct"]),
                    xytext=(xpos[g] + dx, ytxt), textcoords="data",
                    fontsize=5.6, color="#333333", ha=ha, va="bottom",
                    arrowprops=dict(arrowstyle="-", color="#888888", lw=0.5,
                                    shrinkA=0, shrinkB=2))

    axes[1].set_xticks(x)
    axes[1].set_xticklabels(order, fontsize=6.2, rotation=90)
    axes[1].set_xlim(-0.8, len(order) - 0.2)
    axes[1].set_xlabel("国家（按2024年D_GE4完整度排序）", labelpad=2)

    handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE, markeredgecolor=BLUE,
               markersize=4, label="D_GE4（非致死4天及以上缺勤）"),
        Line2D([0], [0], marker="^", color="none", markerfacecolor=ORANGE, markeredgecolor=ORANGE,
               markersize=4, label="FAT（致死）"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor="white", markeredgecolor=GREY,
               markeredgewidth=0.8, markersize=3.4, label="空心：2014年b旗标国（主样本排除）"),
        Line2D([0], [0], marker="D", color="none", markerfacecolor="white", markeredgecolor=GREY,
               markeredgewidth=0.8, markersize=3.4, label="零值国（IE未上报FAT分解，记为0）"),
        Line2D([0], [0], color="#444444", ls="--", lw=0.9, label="0.90完整度门槛"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False,
               bbox_to_anchor=(0.5, 0.01), handletextpad=0.4, columnspacing=1.0)
    fig.subplots_adjust(left=0.10, right=0.995, top=0.94, bottom=0.20)
    save(fig, "Figure1_completeness")


# ================================================================== 图2
def fig2():
    """2024 年 D_GE4 主样本 21 个行业（+TOTAL 参照）8 类伤害部位中位份额热图。"""
    comp = R["composition"]["2024"]["D_GE4"]
    inds = sorted(INDUSTRIES, key=lambda c: (-comp[c]["main"]["categories"]["BP5"]["median_pp"], c))
    row_keys = inds + ["TOTAL"]
    n = len(row_keys)
    M = np.zeros((n, len(BPS)))
    for i, ind in enumerate(row_keys):
        for j, bp in enumerate(BPS):
            M[i, j] = comp[ind]["main"]["categories"][bp]["median_pp"]

    cmap = LinearSegmentedColormap.from_list(
        "share_blue", ["#f7fbff", "#c6dbef", "#6baed6", "#2171b5", "#08306b"])
    fig, ax = plt.subplots(figsize=(W_IN, 5.5))
    im = ax.imshow(M, cmap=cmap, vmin=0, vmax=60, aspect="auto")

    for i in range(n):
        for j in range(len(BPS)):
            v = M[i, j]
            col = "white" if v >= 34 else "#1a1a1a"
            ax.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=5.9, color=col)
    # 用细白线分格，并在 TOTAL 参照行前加粗分隔线
    ax.set_xticks(np.arange(len(BPS)))
    ax.set_xticklabels([BODY_HEAD[b] for b in BPS], fontsize=6.6, linespacing=1.1)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(n))
    ax.set_yticklabels([f"{c} {NACE_CN[c]}（n={comp[c]['main']['n']}）" for c in inds] +
                       [f"TOTAL {NACE_CN['TOTAL']}（n={comp['TOTAL']['main']['n']}）"], fontsize=6.4)
    ax.set_xticks(np.arange(-0.5, len(BPS), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, n, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=0.8)
    ax.tick_params(which="minor", length=0)
    ax.tick_params(length=0, pad=2.0)
    ax.axhline(n - 1.5, color="#333333", lw=0.9)
    ax.spines[:].set_visible(False)

    cbar = fig.colorbar(im, ax=ax, fraction=0.030, pad=0.015)
    cbar.set_label("中位份额（%）", labelpad=3, fontsize=6.6)
    cbar.ax.tick_params(labelsize=6.2, length=2, pad=1)
    cbar.set_ticks([0, 10, 20, 30, 40, 50, 60])
    fig.tight_layout(pad=0.25)
    save(fig, "Figure2_2024_composition")


# ================================================================== 图3
def fig3():
    """全国层同国同年致死减非致死配对差，2024 n=12 与 2014 n=11。"""
    pm = {yr: R["paired_fat_minus_ge4"][yr]["main"]["TOTAL"] for yr in ("2024", "2014")}
    order = sorted(BPS, key=lambda b: (-pm["2024"]["categories"][b]["median_pp"], b))
    y = np.arange(len(order))

    fig, axes = plt.subplots(1, 2, figsize=(W_IN * 1.12, 3.6), sharey=True,
                             gridspec_kw={"width_ratios": [1, 1], "wspace": 0.12})
    for ax, yr, title in [
        (axes[0], "2024", "A. 2024年主配对（n=12对）"),
        (axes[1], "2014", "B. 2014年主配对（n=11对）"),
    ]:
        cats = pm[yr]["categories"]
        ax.axvline(0, color="black", lw=0.8, zorder=1)
        for i, bp in enumerate(order):
            v = cats[bp]
            col = BLUE if v["median_pp"] > 0 else ORANGE
            filled = v["bh_q_wilcoxon"] < 0.05
            ax.plot([v["boot_ci_low_pp"], v["boot_ci_high_pp"]], [i, i],
                    color=col if filled else "#9a9a9a",
                    lw=1.1 if filled else 0.9, zorder=2)
            ax.plot(v["median_pp"], i, marker="o", ms=3.6,
                    mfc=col if filled else "white", mec=col, mew=0.9, ls="none", zorder=3)
            med = v["median_pp"]
            if med > 2:
                ax.text(v["boot_ci_high_pp"] + 1.6, i, f"{med:.2f}", va="center", ha="left",
                        fontsize=6.0, color="#333333")
            elif med < -2:
                ax.text(v["boot_ci_low_pp"] - 1.6, i, f"-{abs(med):.2f}", va="center", ha="right",
                        fontsize=6.0, color="#333333")
            else:
                ax.text(max(v["boot_ci_high_pp"], 0.0) + 1.6, i, f"{med:.2f}", va="center",
                        ha="left", fontsize=6.0, color="#333333")
        ax.set_xlim(-62, 66)
        ax.set_xticks([-50, -25, 0, 25, 50])
        ax.set_xlabel("致死减非致死配对中位差（百分点；95%区间）", labelpad=2)
        ax.set_title(title, loc="left", pad=4)
        ax.set_ylim(len(order) - 0.4, -1.75)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(axis="y", pad=1.5)
        h = [Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE,
                    markeredgecolor=BLUE, markersize=3.6, label="实心：BH q<0.05"),
             Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
                    markeredgecolor="#555555", markersize=3.6, label="空心：BH q≥0.05")]
        ax.legend(handles=h, loc="upper right", frameon=False, fontsize=5.9,
                  handletextpad=0.3, borderaxespad=0.3, bbox_to_anchor=(0.99, 0.99))

    axes[0].set_yticks(y)
    axes[0].set_yticklabels([LABEL_CN[b] for b in order], fontsize=6.8)
    axes[1].tick_params(axis="y", left=False)
    fig.tight_layout(pad=0.3, w_pad=0.6)
    save(fig, "Figure3_paired_difference")


# ================================================================== 图S1
def figS1():
    sc = R["sensitivity"]["completeness_thresholds"]
    thrs = ["0.8", "0.85", "0.9", "0.95", "all_valid"]
    x = np.arange(len(thrs))
    fig, axes = plt.subplots(1, 2, figsize=(W_IN * 1.20, 3.5),
                             gridspec_kw={"width_ratios": [1.12, 1.0], "wspace": 0.30})
    ax = axes[0]
    series = [
        ("D_GE4", "BP5", BLUE, "-", "o", "D_GE4 上肢"),
        ("D_GE4", "BP6", BLUE, "--", "s", "D_GE4 下肢"),
        ("FAT", "BP7", ORANGE, "-", "^", "FAT 全身多处"),
    ]
    for sev, bp, col, ls, mk, lab in series:
        ys = [sc[t][sev]["TOTAL"]["medians_pp"][bp] for t in thrs]
        ax.plot(x, ys, color=col, ls=ls, marker=mk, ms=3.2, lw=1.0, label=lab, zorder=3)
    n_d = [sc[t]["D_GE4"]["TOTAL"]["n"] for t in thrs]
    n_f = [sc[t]["FAT"]["TOTAL"]["n"] for t in thrs]
    ax.set_xticks(x)
    ax.set_xticklabels([f"{'全部有效' if t == 'all_valid' else t}\n{n_d[i]}/{n_f[i]}"
                        for i, t in enumerate(thrs)], fontsize=6.3)
    ax.set_ylim(0, 62)
    ax.set_yticks([0, 20, 40, 60])
    ax.set_xlabel("完整度门槛（下方为D_GE4/FAT国家数）", labelpad=2)
    ax.set_ylabel("2024年中位份额（%）", labelpad=2)
    ax.set_title("A. 完整度门槛敏感性", loc="left", pad=4)
    ax.legend(loc="lower left", frameon=False, ncol=1, fontsize=5.9,
              handlelength=1.8, borderaxespad=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(pad=1.5)

    ax = axes[1]
    ft = R["sensitivity"]["fat_count_thresholds"]
    fthrs = ["0", "10", "20", "30", "50"]
    xf = np.arange(len(fthrs))
    for bp, col, ls, mk, lab in [("BP7", BLUE, "-", "o", "全身多处"),
                                 ("BP5", ORANGE, "-", "s", "上肢"),
                                 ("BP1", GREY, "--", "^", "头部")]:
        ys = [ft[t]["TOTAL"]["paired_medians_pp"][bp] for t in fthrs]
        ax.plot(xf, ys, color=col, ls=ls, marker=mk, ms=3.2, lw=1.0, label=lab, zorder=3)
    ax.axhline(0, color="#888888", lw=0.7, zorder=1)
    npairs = [ft[t]["TOTAL"]["n_pairs"] for t in fthrs]
    nfat = [ft[t]["TOTAL"]["n_fat"] for t in fthrs]
    ax.set_xticks(xf)
    ax.set_xticklabels([f"{t}\n({npairs[i]}/{nfat[i]})" for i, t in enumerate(fthrs)], fontsize=6.3)
    ax.set_ylim(-55, 62)
    ax.set_yticks([-40, -20, 0, 20, 40, 60])
    ax.set_xlabel("FAT计数门槛（起；下方为配对数/FAT国家数）", labelpad=2)
    ax.set_ylabel("配对中位差（百分点）", labelpad=2)
    ax.set_title("B. FAT计数门槛敏感性", loc="left", pad=4)
    ax.legend(loc="center left", bbox_to_anchor=(0.02, 0.33), frameon=False, fontsize=6.0)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(pad=1.5)
    fig.tight_layout(pad=0.3, w_pad=0.5)
    save(fig, "FigureS1_sensitivity")


if __name__ == "__main__":
    rows = check_all()
    write_source_csvs(rows)
    fig1(rows)
    fig2()
    fig3()
    figS1()
    print("Figures and source CSVs written to", OUT)
    for p in sorted(OUT.iterdir()):
        print(" ", p.name, p.stat().st_size)
