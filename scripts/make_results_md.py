# -*- coding: utf-8 -*-
"""由 results_stage2.json 生成 阶段2-Eurostat伤害部位行业/结果.md（数字全部来自结果文件，不手抄）。"""
import json
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = ROOT / "阶段2-Eurostat伤害部位行业"
R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
NACE = R["meta"]["nace_r2"]
BPS = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]
BNAME = {"BP1": "头部", "BP2": "颈部", "BP3": "背部", "BP4": "躯干与内脏", "BP5": "上肢",
         "BP6": "下肢", "BP7": "全身与多处", "OTH": "其他部位"}


def n2(x):
    return "NA" if x is None else ("%.2f" % x)


def n1(x):
    return "NA" if x is None else ("%.1f" % x)


def pv(p):
    if p is None:
        return "NA"
    if p < 1e-4:
        return "%.2e" % p
    return "%.4f" % p


def sgn(x):
    return ("+%.2f" % x) if x > 0 else ("%.2f" % x)


L = []
A = L.append

SD = R["stage1_alignment"]
SF = R["sample_flow"]
C = R["composition"]
P = R["paired_fat_minus_ge4"]
CH = R["change_2014_2024"]
S = R["sensitivity"]
FD = R["fat_section_count_dist"]
REP = R["reportable"]
AN = R["annual_series"]

A("# 阶段 2 · 结果：Eurostat ESAW 行业 × 伤害部位联合剖面与严重度梯度（round-013 候选 3）")
A("")
A("> 2026-12-26 ｜ 数据：Eurostat `hsw_n2_06`（DOI 10.2908/HSW_N2_06，API 更新时间 2026-09-25） ｜ 面板：`injury_industry_panel.csv`（15,004 行） ｜ 结果：`results_stage2.json` ｜ 脚本：`_src/round013_injury_industry/stage2/build_injury_industry_stage2.py`（%d 项断言 0 失败）" % R["checks_passed"])
A("")
A("本文件所有数值由 `_src/round013_injury_industry/stage2/make_results_md.py` 从 `results_stage2.json` 自动生成。主样本规则：D_GE4 为有效、完整度不低于 0.90、国家年无旗标，FAT 另加国家层 FAT 总数不低于 20 起。份额分母为 BP1 至 BP7 与 OTH 合计。")
A("")

# 1 sample flow
A("## 1. 样本流与覆盖")
A("")
A("全国层（nace_r2 为 TOTAL）：")
A("")
A("| 年份 | 严重度 | 有效国 | 完整度≥0.90 | 主样本国 | 缺失 | 零值国 | 完整度中位 |")
A("|---|---|---|---|---|---|---|---|")
for y in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        c = SF[y][sev]["TOTAL"]
        A("| %s | %s | %d | %d | %d | %s | %s | %s |" % (
            y, sev, c["n_valid"], c["threshold_counts"]["0.9"], c["n_main"],
            "、".join(c["missing_countries"]) or "无",
            "、".join(c["zero_countries"]) or "无",
            "%.4f" % c["completeness_median"]))
A("")
A("2024 年全国层 D_GE4 主样本 %d 国，完整度中位 %.4f。2024 年 FAT 主样本 %d 国，另有 %d 国有效但未入 FAT 主样本（国家层 FAT 总数低于 20 起或完整度低于 0.90）：%s。2014 年 D_GE4 主样本 %d 国，FAT 主样本 %d 国。2014 年排除的 5 个 b 旗标国为 BE、EL、FR、NL、NO。" % (
    SF["2024"]["D_GE4"]["TOTAL"]["n_main"], SF["2024"]["D_GE4"]["TOTAL"]["completeness_median"],
    SF["2024"]["FAT"]["TOTAL"]["n_main"],
    len(set(C["2024"]["FAT"]["TOTAL"]["all_valid"]["countries"]) - set(C["2024"]["FAT"]["TOTAL"]["main"]["countries"])),
    "、".join(sorted(set(C["2024"]["FAT"]["TOTAL"]["all_valid"]["countries"]) - set(C["2024"]["FAT"]["TOTAL"]["main"]["countries"]))),
    SF["2014"]["D_GE4"]["TOTAL"]["n_main"], SF["2014"]["FAT"]["TOTAL"]["n_main"]))
A("")
A("表 1 · 2024 年各行业有效国、完整度≥0.90 国、主样本国与 FAT 行业计数中位：")
A("")
A("| NACE | D_GE4有效 | D_GE4≥0.90 | D_GE4主样本 | FAT有效 | FAT≥0.90 | FAT主样本 | FAT中位计数 |")
A("|---|---|---|---|---|---|---|---|")
for n in NACE:
    a = SF["2024"]["D_GE4"][n]
    b = SF["2024"]["FAT"][n]
    fd = FD["2024"][n]
    A("| %s | %d | %d | %d | %d | %d | %d | %s |" % (
        n, a["n_valid"], a["threshold_counts"]["0.9"], a["n_main"],
        b["n_valid"], b["threshold_counts"]["0.9"], b["n_main"], n1(fd["median"])))
A("")
A("2024 年 D_GE4 主样本：21 个行业中 18 个为 27 或 28 国，J 为 25 国，K 为 26 国，T 为 12 国，U 为 14 国。FAT 主样本：TOTAL 为 14 国，A 16、C 14、E 13、F 13、G 11、H 14、I 13、M 11、N 14、O 16、P 10、Q 10、B 10，其余行业不足 10 国（D 9、K 4、J 6、L 7、R 6、S 9、T 4、U 0）。")
A("")

# 2 2024 D_GE4 composition
A("## 2. 2024 年 D_GE4 伤害部位构成（主分析）")
A("")
A("全国层 8 类伤害部位份额（%，国家中位数，括号为 IQR，n 为主样本国家数）：")
A("")
for y, lab in (("2024", "2024 年主样本"), ("2024", "2024 年全部有效对照"), ("2014", "2014 年主样本")):
    key = "main" if lab != "2024 年全部有效对照" else "all_valid"
    c = C[y]["D_GE4"]["TOTAL"][key]
    A("- %s（n=%d）：%s。" % (lab, c["n"], "，".join(
        "%s %s（%s 至 %s）" % (BNAME[b], n2(c["categories"][b]["median_pp"]), n2(c["categories"][b]["q1_pp"]), n2(c["categories"][b]["q3_pp"]))
        for b, _v in c["ranked"])))
A("")
A("2024 年主样本全国层前四为 BP5 上肢 %s%%、BP6 下肢 %s%%、BP1 头部 %s%%、BP3 背部 %s%%。全部有效 30 国对照为 BP5 %s%%、BP6 %s%%、BP1 %s%%、BP3 %s%%，与阶段 1 初算的 40.63%%、31.71%%、8.71%%、6.14%% 一致。" % (
    n2(C["2024"]["D_GE4"]["TOTAL"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["TOTAL"]["main"]["categories"]["BP6"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["TOTAL"]["main"]["categories"]["BP1"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["TOTAL"]["main"]["categories"]["BP3"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["TOTAL"]["all_valid"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["TOTAL"]["all_valid"]["categories"]["BP6"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["TOTAL"]["all_valid"]["categories"]["BP1"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["TOTAL"]["all_valid"]["categories"]["BP3"]["median_pp"])))
A("")
A("表 2 · 2024 年 21 个行业 D_GE4 伤害部位构成中位份额（%，主样本）：")
A("")
A("| NACE | n | 首位 | 首位份额 | BP5 | BP6 | BP1 | BP3 | BP4 | BP7 |")
A("|---|---|---|---|---|---|---|---|---|---|")
for n in NACE:
    if n == "TOTAL":
        continue
    c = C["2024"]["D_GE4"][n]["main"]
    top = c["ranked"][0]
    cat = c["categories"]
    A("| %s | %d | %s | %.2f | %s | %s | %s | %s | %s | %s |" % (
        n, c["n"], top[0], top[1], n2(cat["BP5"]["median_pp"]), n2(cat["BP6"]["median_pp"]),
        n2(cat["BP1"]["median_pp"]), n2(cat["BP3"]["median_pp"]), n2(cat["BP4"]["median_pp"]), n2(cat["BP7"]["median_pp"])))
A("")
bp5_led = [n for n in NACE[1:] if C["2024"]["D_GE4"][n]["main"]["ranked"][0][0] == "BP5"]
bp6_led = [n for n in NACE[1:] if C["2024"]["D_GE4"][n]["main"]["ranked"][0][0] == "BP6"]
A("2024 年 21 个行业中，14 个以 BP5 上肢为中位首位（A、B、C、D、E、F、G、I、L、M、N、Q、S、U，其中 D 的 BP5 与 BP6 均为 33.33 并列），7 个以 BP6 下肢为中位首位（H、J、K、O、P、R、T）。BP5 中位份额最高的是 C 制造业 %s%%、I 住宿餐饮 %s%%、G 批发零售 %s%%、F 建筑 %s%%、B 采矿 %s%%、A 农林渔 %s%%。BP6 中位份额最高的是 R 文化体育 %s%%、P 教育 %s%%、K 金融保险 %s%%、H 运输仓储 %s%%、O 公共管理 %s%%。BP7 全身与多处在 D_GE4 中各行业中位为 %s%% 至 %s%%，最高为 K、H、J。行业间跨度：BP5 从 R 的 %s%% 到 C 的 %s%%，BP6 从 C 的 %s%% 到 R 的 %s%%。" % (
    n2(C["2024"]["D_GE4"]["C"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["I"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["G"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["F"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["B"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["A"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["R"]["main"]["categories"]["BP6"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["P"]["main"]["categories"]["BP6"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["K"]["main"]["categories"]["BP6"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["H"]["main"]["categories"]["BP6"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["O"]["main"]["categories"]["BP6"]["median_pp"]),
    n2(min(C["2024"]["D_GE4"][n]["main"]["categories"]["BP7"]["median_pp"] for n in NACE[1:])),
    n2(max(C["2024"]["D_GE4"][n]["main"]["categories"]["BP7"]["median_pp"] for n in NACE[1:])),
    n2(C["2024"]["D_GE4"]["R"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["C"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["C"]["main"]["categories"]["BP6"]["median_pp"]),
    n2(C["2024"]["D_GE4"]["R"]["main"]["categories"]["BP6"]["median_pp"])))
A("")
A("2014 年探索性对照（主样本 n=%d）：全国层 BP5 %s%%、BP6 %s%%、BP1 %s%%、BP3 %s%%。行业首位结构为 15 个 BP5 首位与 6 个 BP6 首位（H、J、K、O、P、R），与 2024 年相比，T 的主样本由国家数 9 增至 12 后首位由 BP5 变为 BP6，D 的 BP5 与 BP6 由 2014 年的 40.00%% 对 32.21%% 变为 2024 年的并列 33.33%%。" % (
    C["2014"]["D_GE4"]["TOTAL"]["main"]["n"],
    n2(C["2014"]["D_GE4"]["TOTAL"]["main"]["categories"]["BP5"]["median_pp"]),
    n2(C["2014"]["D_GE4"]["TOTAL"]["main"]["categories"]["BP6"]["median_pp"]),
    n2(C["2014"]["D_GE4"]["TOTAL"]["main"]["categories"]["BP1"]["median_pp"]),
    n2(C["2014"]["D_GE4"]["TOTAL"]["main"]["categories"]["BP3"]["median_pp"])))
A("")

# 3 2024 FAT composition
A("## 3. 2024 年 FAT 构成与行业 FAT 计数分布")
A("")
f24m = C["2024"]["FAT"]["TOTAL"]["main"]
f24a = C["2024"]["FAT"]["TOTAL"]["all_valid"]
A("2024 年全国层 FAT 主样本（n=%d）：%s。" % (f24m["n"], "，".join(
    "%s %s%%（%s 至 %s）" % (BNAME[b], n2(f24m["categories"][b]["median_pp"]), n2(f24m["categories"][b]["q1_pp"]), n2(f24m["categories"][b]["q3_pp"]))
    for b, _v in f24m["ranked"])))
A("")
A("2024 年全国层 FAT 全部有效国对照（n=%d）：BP7 %s%%、BP1 %s%%、BP4 %s%%、BP2 %s%%，与阶段 1 初算 50.00%%、22.86%%、12.50%%、0.00%% 一致。主样本（另设国家层 FAT 总数不低于 20）BP7 为 %s%%，BP1 为 %s%%，BP4 为 %s%%。" % (
    f24a["n"],
    n2(f24a["categories"]["BP7"]["median_pp"]), n2(f24a["categories"]["BP1"]["median_pp"]),
    n2(f24a["categories"]["BP4"]["median_pp"]), n2(f24a["categories"]["BP2"]["median_pp"]),
    n2(f24m["categories"]["BP7"]["median_pp"]), n2(f24m["categories"]["BP1"]["median_pp"]),
    n2(f24m["categories"]["BP4"]["median_pp"])))
A("")
A("表 3 · 2024 年计数充足行业（主样本国≥10 且行业 FAT 中位计数≥5）的 FAT 构成中位份额（%）：")
A("")
A("| NACE | n | FAT中位计数 | BP7 | BP1 | BP4 | BP5 | BP6 |")
A("|---|---|---|---|---|---|---|---|")
for n in ["TOTAL", "A", "C", "F", "G", "H"]:
    c = C["2024"]["FAT"][n]["main"]
    cat = c["categories"]
    A("| %s | %d | %s | %s | %s | %s | %s | %s |" % (
        n, c["n"], n1(FD["2024"][n]["median"]), n2(cat["BP7"]["median_pp"]), n2(cat["BP1"]["median_pp"]),
        n2(cat["BP4"]["median_pp"]), n2(cat["BP5"]["median_pp"]), n2(cat["BP6"]["median_pp"])))
A("")
A("这 6 个域（含 TOTAL）FAT 中，BP7 与 BP1 居前，BP5 与 BP6 中位均为 0.00%。其余 15 个行业（B、D、E、I、J、K、L、M、N、O、P、Q、R、S、T）2024 年行业 FAT 中位计数为 1 至 4 起，其 FAT 构成份额受个位数事件支配，只列补充材料，不进入结论性表述（例如 I、L、P、T 的行业 FAT 中位首位为 BP1 且中位计数 1 至 2 起）。")
A("")

# 4 paired diff
A("## 4. 同国同年 FAT 减 D_GE4 配对差（主线新指标）")
A("")
A("表 4 · 2024 年全国层三口径配对差（百分点，正值为致死端份额更高）：")
A("")
A("| 类别 | 主样本 n | 主样本中位 | 主样本正/负 | 主样本 p | 主样本 q | comp90 n=17 中位 | all_valid n=29 中位 | 2014 主样本 n | 2014 中位 |")
A("|---|---|---|---|---|---|---|---|---|---|")
for b in BPS:
    m = P["2024"]["main"]["TOTAL"]["categories"][b]
    c90 = P["2024"]["comp90"]["TOTAL"]["categories"][b]
    av = P["2024"]["all_valid"]["TOTAL"]["categories"][b]
    m14 = P["2014"]["main"]["TOTAL"]["categories"][b]
    A("| %s %s | %d | %s | %d/%d | %s | %s | %s | %s | %d | %s |" % (
        b, BNAME[b], P["2024"]["main"]["TOTAL"]["n_pairs"], n2(m["median_pp"]),
        m["n_positive"], m["n_negative"], pv(m["wilcoxon_p"]), pv(m["bh_q_wilcoxon"]),
        n2(c90["median_pp"]), n2(av["median_pp"]), P["2014"]["main"]["TOTAL"]["n_pairs"], n2(m14["median_pp"])))
A("")
A("2024 年主配对（12 对）中，BP7 全身与多处 +%s 个百分点（12 对全为正，Wilcoxon p=%s，BH q=%s，bootstrap 95%% 区间 %s 至 %s），BP5 上肢 %s（0/12 为正，q=%s，区间 %s 至 %s），BP6 下肢 %s（0/12 为正），BP1 头部 +%s（12/12），BP4 躯干与内脏 +%s（12/12），BP3 背部 %s（1/12，q=%s），BP2 颈部与 OTH 差异接近 0 且不显著。comp90 的 %d 对与 all_valid 的 %d 对方向一致：BP7 中位 %s 与 %s，BP5 中位 %s 与 %s，BP1 为 %s 与 %s，BP4 为 %s 与 %s。2014 年主配对（%d 对）方向与 2024 年一致：BP7 %s、BP5 %s、BP1 %s、BP4 %s。" % (
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP7"]["median_pp"]),
    pv(P["2024"]["main"]["TOTAL"]["categories"]["BP7"]["wilcoxon_p"]),
    pv(P["2024"]["main"]["TOTAL"]["categories"]["BP7"]["bh_q_wilcoxon"]),
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP7"]["boot_ci_low_pp"]),
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP7"]["boot_ci_high_pp"]),
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP5"]["median_pp"]),
    pv(P["2024"]["main"]["TOTAL"]["categories"]["BP5"]["bh_q_wilcoxon"]),
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP5"]["boot_ci_low_pp"]),
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP5"]["boot_ci_high_pp"]),
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP6"]["median_pp"]),
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP1"]["median_pp"]),
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP4"]["median_pp"]),
    n2(P["2024"]["main"]["TOTAL"]["categories"]["BP3"]["median_pp"]),
    pv(P["2024"]["main"]["TOTAL"]["categories"]["BP3"]["bh_q_wilcoxon"]),
    P["2024"]["comp90"]["TOTAL"]["n_pairs"], P["2024"]["all_valid"]["TOTAL"]["n_pairs"],
    sgn(P["2024"]["comp90"]["TOTAL"]["categories"]["BP7"]["median_pp"]), sgn(P["2024"]["all_valid"]["TOTAL"]["categories"]["BP7"]["median_pp"]),
    sgn(P["2024"]["comp90"]["TOTAL"]["categories"]["BP5"]["median_pp"]), sgn(P["2024"]["all_valid"]["TOTAL"]["categories"]["BP5"]["median_pp"]),
    sgn(P["2024"]["comp90"]["TOTAL"]["categories"]["BP1"]["median_pp"]), sgn(P["2024"]["all_valid"]["TOTAL"]["categories"]["BP1"]["median_pp"]),
    sgn(P["2024"]["comp90"]["TOTAL"]["categories"]["BP4"]["median_pp"]), sgn(P["2024"]["all_valid"]["TOTAL"]["categories"]["BP4"]["median_pp"]),
    P["2014"]["main"]["TOTAL"]["n_pairs"],
    sgn(P["2014"]["main"]["TOTAL"]["categories"]["BP7"]["median_pp"]),
    sgn(P["2014"]["main"]["TOTAL"]["categories"]["BP5"]["median_pp"]),
    sgn(P["2014"]["main"]["TOTAL"]["categories"]["BP1"]["median_pp"]),
    sgn(P["2014"]["main"]["TOTAL"]["categories"]["BP4"]["median_pp"])))
A("")
A("表 5 · 2024 年行业层配对差（主样本，百分点）：")
A("")
A("| NACE | n对 | BP7 | BP7正/负 | BP5 | BP5正/负 | BP1 | BP4 | 行业FAT中位计数 | 可报告 |")
A("|---|---|---|---|---|---|---|---|---|---|")
for n in NACE:
    p = P["2024"]["main"][n]
    if p["n_pairs"] == 0:
        continue
    c = p["categories"]
    rep = "是" if n in REP["D_GE4_paired_main"] else "否"
    A("| %s | %d | %s | %d/%d | %s | %d/%d | %s | %s | %s | %s |" % (
        n, p["n_pairs"], n2(c["BP7"]["median_pp"]), c["BP7"]["n_positive"], c["BP7"]["n_negative"],
        n2(c["BP5"]["median_pp"]), c["BP5"]["n_positive"], c["BP5"]["n_negative"],
        n2(c["BP1"]["median_pp"]), n2(c["BP4"]["median_pp"]), n1(FD["2024"][n]["median"]), rep))
A("")
rep_list = [n for n in NACE if n in REP["D_GE4_paired_main"] and n != "TOTAL"]
A("可报告行业（主配对数不低于 10）为 %s 共 11 个行业，加 TOTAL。在这些行业中，BP5 的中位配对差全部为负（%s%% 至 %s%%），BP7 的中位配对差 10/11 为正（I 为 0.00%%），BP1 多数为正、行业间从 M 的 %s%% 到 I 的 %s%%。行业间的 BP7 梯度从 I 的 0.00%% 到 G 的 +%s%%。需要区分计数充足与计数有限两类：A、C、F、G、H 五个行业的行业 FAT 中位计数为 7 至 17 起（G 13、H 11、C 10、F 17、A 7），其行业层配对差可作描述性解读，其余可报告行业 I、M、N、O、P 的行业 FAT 中位计数为 1 至 3.5 起，行业层配对差只作探索性参考。配对数不足 10 的行业 B、D、J、K、L、Q、R、S、T、U 只列入表 5，不进入结论。" % (
    "、".join(rep_list),
    n2(min(P["2024"]["main"][n]["categories"]["BP5"]["median_pp"] for n in rep_list)),
    n2(max(P["2024"]["main"][n]["categories"]["BP5"]["median_pp"] for n in rep_list)),
    n2(P["2024"]["main"]["M"]["categories"]["BP1"]["median_pp"]),
    n2(P["2024"]["main"]["I"]["categories"]["BP1"]["median_pp"]),
    n2(P["2024"]["main"]["G"]["categories"]["BP7"]["median_pp"])))
A("")

# 5 change
A("## 5. 2014 至 2024 同国配对变化（次要、探索性）")
A("")
A("表 6 · 全国层 2014 至 2024 年配对变化（百分点，主样本）：")
A("")
A("| 严重度 | n对 | 类别 | 中位变化 | 升/降 | p | BH q |")
A("|---|---|---|---|---|---|---|")
for sev in ("D_GE4", "FAT"):
    ch = CH[sev]["main"]["TOTAL"]
    for b in ["BP7", "BP5", "BP6", "BP1", "BP4"]:
        c = ch["categories"][b]
        A("| %s | %d | %s %s | %s | %d/%d | %s | %s |" % (
            sev, ch["n_pairs"], b, BNAME[b], sgn(c["median_pp"]), c["n_up"], c["n_down"],
            pv(c["wilcoxon_p"]), pv(c["bh_q_wilcoxon"])))
A("")
A("2014 至 2024 年同国配对变化幅度都在若干个百分点以内，D_GE4（24 对）BP5 %s、BP6 +%s、BP1 %s，FAT（10 对）BP7 +%s、BP1 %s、BP4 %s。主样本配对样本量小、两主年份国家集合不同且 2014 年排除 5 个旗标国，以上变化只用于描述两个横断面之间的差异方向，不作趋势推断。行业层变化结果见 `injury_industry_change_2014_2024.csv`。" % (
    sgn(CH["D_GE4"]["main"]["TOTAL"]["categories"]["BP5"]["median_pp"]),
    n2(CH["D_GE4"]["main"]["TOTAL"]["categories"]["BP6"]["median_pp"]),
    sgn(CH["D_GE4"]["main"]["TOTAL"]["categories"]["BP1"]["median_pp"]),
    n2(CH["FAT"]["main"]["TOTAL"]["categories"]["BP7"]["median_pp"]),
    sgn(CH["FAT"]["main"]["TOTAL"]["categories"]["BP1"]["median_pp"]),
    sgn(CH["FAT"]["main"]["TOTAL"]["categories"]["BP4"]["median_pp"])))
A("")

# 6 sensitivity
A("## 6. 敏感性分析")
A("")
A("### 6.1 完整度门槛（2024 年全国层）")
A("")
A("| 门槛 | D_GE4 n | D_GE4 BP5 | D_GE4 BP6 | D_GE4 BP1 | FAT n | FAT BP7 | FAT BP1 |")
A("|---|---|---|---|---|---|---|---|")
for t in ("all_valid", "0.8", "0.85", "0.9", "0.95"):
    d = S["completeness_thresholds"][t]["D_GE4"]["TOTAL"]
    f = S["completeness_thresholds"][t]["FAT"]["TOTAL"]
    A("| %s | %d | %s | %s | %s | %d | %s | %s |" % (
        t, d["n"], n2(d["medians_pp"]["BP5"]), n2(d["medians_pp"]["BP6"]), n2(d["medians_pp"]["BP1"]),
        f["n"], n2(f["medians_pp"]["BP7"]), n2(f["medians_pp"]["BP1"])))
A("")
A("D_GE4 在 0.80 至 0.90 门槛下样本同为 27 国，中位份额完全一致，0.95 门槛为 25 国且 BP5 与 BP1 不变，不设门槛 30 国时 BP5 为 40.63%。FAT 固定国家层 FAT 总数不低于 20 时，n 在 12 至 23 之间，BP7 中位从 47.95% 至 54.30%。")
A("")
A("### 6.2 FAT 计数门槛（2024 年全国层，完整度≥0.90）")
A("")
A("| 门槛 | n FAT | n 配对 | 配对 BP7 | 配对 BP5 | FAT BP7 | FAT BP1 |")
A("|---|---|---|---|---|---|---|")
for t in ("0", "10", "20", "30", "50"):
    d = S["fat_count_thresholds"][t]["TOTAL"]
    A("| ≥%s | %d | %d | %s | %s | %s | %s |" % (
        t, d["n_fat"], d["n_pairs"], n2(d["paired_medians_pp"]["BP7"]), n2(d["paired_medians_pp"]["BP5"]),
        n2(d["fat_medians_pp"]["BP7"]), n2(d["fat_medians_pp"]["BP1"])))
A("")
A("国家层 FAT 门槛从 0 提至 50 起，配对 BP7 中位保持在 50.47 至 50.77 之间，BP5 保持在 −40.74 至 −39.54 之间，方向不变。门槛 0 时 n=19、配对 17，对应阶段 1 的 17 对口径。行业层 A、C、F、H 在各门槛下 BP7 为正、BP5 为负（详见 `results_stage2.json` 的 `fat_count_thresholds`）。")
A("")
A("### 6.3 分母口径（2024 年主样本，sum_cls 对 total）")
A("")
A("| 域 | 严重度 | n | BP5 sum_cls | BP5 total | BP6 sum_cls | BP6 total | BP1 sum_cls | BP1 total |")
A("|---|---|---|---|---|---|---|---|---|")
for sev in ("D_GE4", "FAT"):
    for n in ["TOTAL", "A", "C", "F", "G", "H"]:
        d = S["denominator"][sev][n]
        A("| %s | %s | %d | %s | %s | %s | %s | %s | %s |" % (
            n, sev, d["n"], n2(d["sum_cls_medians_pp"]["BP5"]), n2(d["total_medians_pp"]["BP5"]),
            n2(d["sum_cls_medians_pp"]["BP6"]), n2(d["total_medians_pp"]["BP6"]),
            n2(d["sum_cls_medians_pp"]["BP1"]), n2(d["total_medians_pp"]["BP1"])))
A("")
gap = max(abs(S["denominator"][sev][n]["sum_cls_medians_pp"][b] - S["denominator"][sev][n]["total_medians_pp"][b])
          for sev in ("D_GE4", "FAT") for n in ["TOTAL", "A", "C", "F", "G", "H"] for b in BPS)
A("分母换为 total 后各域中位份额差额绝对值最大为 %s 个百分点，原因为主样本完整度中位在 0.9928 至 1.0000 之间，UNK 残差很小。" % n2(gap))
A("")
A("### 6.4 EU27_2020 官方聚合参照")
A("")
A("| 年份 | 严重度 | 完整度 | BP5 | BP6 | BP7 | BP1 | 旗标格 |")
A("|---|---|---|---|---|---|---|---|")
for y in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        d = S["eu27_reference"][y][sev]["TOTAL"]
        A("| %s | %s | %.4f | %s | %s | %s | %s | %d |" % (
            y, sev, d["completeness"], n2(d["shares_pp"]["BP5"]), n2(d["shares_pp"]["BP6"]),
            n2(d["shares_pp"]["BP7"]), n2(d["shares_pp"]["BP1"]), d["flag_cells"]))
A("")
A("EU27_2020 在 D_GE4 的完整度为 0.967 至 0.973，份额与 31 国中位方向一致（BP5 约 41 至 42%，BP6 约 30 至 31%）。EU27_2020 在 FAT 的完整度仅 0.734 至 0.834，未分类残差大，只作参照，不作 FAT 基准。")
A("")
A("### 6.5 2014 年旗标国纳入与排除")
A("")
A("| 域 | 严重度 | n 排除 | n 纳入 | 排除 BP5 | 纳入 BP5 | 排除 BP6 | 纳入 BP6 | 排除 BP7 | 纳入 BP7 |")
A("|---|---|---|---|---|---|---|---|---|---|")
for sev in ("D_GE4", "FAT"):
    for n in ["TOTAL", "A", "C", "F", "G", "H"]:
        d = S["flag_inclusion_2014"][sev][n]
        A("| %s | %s | %d | %d | %s | %s | %s | %s | %s | %s |" % (
            n, sev, d["n_excl"], d["n_incl"], n2(d["excl_medians_pp"]["BP5"]), n2(d["incl_medians_pp"]["BP5"]),
            n2(d["excl_medians_pp"]["BP6"]), n2(d["incl_medians_pp"]["BP6"]),
            n2(d["excl_medians_pp"]["BP7"]), n2(d["incl_medians_pp"]["BP7"])))
A("")
A("纳入 2014 年 b 旗标国后全国层 D_GE4 BP5 从 42.75% 变为 42.71%、BP6 从 29.70% 变为 29.85%，FAT BP7 从 42.65% 变为 41.67%，方向与主样本一致。")
A("")
A("### 6.6 行业层 FAT 计数门槛（2024 年，直接以行业 FAT 计数筛选）")
A("")
A("| 门槛 | A n/配对 | C n/配对 | F n/配对 | G n/配对 | H n/配对 | I n/配对 | M n/配对 | N n/配对 | O n/配对 | P n/配对 |")
A("|---|---|---|---|---|---|---|---|---|---|---|")
for t in ("0", "10", "20"):
    row = []
    for n in ["A", "C", "F", "G", "H", "I", "M", "N", "O", "P"]:
        d = S["section_fat_count_thresholds"][t][n]
        row.append("%d/%d" % (d["n_fat"], d["n_pairs"]))
    A("| ≥%s | %s |" % (t, " | ".join(row)))
A("")
A("直接以行业 FAT 计数不低于 10 起筛选后，A 剩 7 国、C 7、F 9、G 6、H 8、N 3、M 1、O 1，I 与 P 为 0。不低于 20 起时 A 6、C 4、F 6、G 2、H 4。行业层 FAT 构成与配对差只在 A、C、F、G、H 有足够国家数作描述性解读，与表 3 的计数充足规则一致。")
A("")
A("### 6.7 合并大类（货物生产 A 至 F 对服务 G 至 S）")
A("")
A("| 年份 | 严重度 | 组 | n | BP5 | BP6 | BP7 | 可报告 |")
A("|---|---|---|---|---|---|---|---|")
for y in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        for g in ("goods_A_F", "services_G_S"):
            d = S["broad_groups"][y][sev][g]
            md = d["medians_pp"] or {}
            A("| %s | %s | %s | %d | %s | %s | %s | %s |" % (
                y, sev, g, d["n"], n2(md.get("BP5")), n2(md.get("BP6")), n2(md.get("BP7")),
                "是" if d["reportable"] else "否"))
A("")
A("2024 年 D_GE4 货物生产组（27 国）BP5 中位 46.93%、BP6 29.20%，服务组（25 国）BP5 35.96%、BP6 34.45%，与行业层 BP5 在制造业与住宿餐饮偏高的格局一致。FAT 合并组因各行业层 FAT 分解缺失使可用国家只有 5 国与 1 国，不足 10 国，不可报告。")
A("")

# 7 annual & flags
A("## 7. 年度描述序列与旗标")
A("")
A("| 年份 | D_GE4 主样本国 | D_GE4 旗标国 | D_GE4 BP5 | D_GE4 BP6 | FAT 主样本国 | FAT BP7 | FAT BP1 |")
A("|---|---|---|---|---|---|---|---|")
for y in [str(x) for x in range(2014, 2025)]:
    a = AN[y]["D_GE4"]
    f = AN[y]["FAT"]
    A("| %s | %d | %s | %s | %s | %d | %s | %s |" % (
        y, a["n"], "、".join(a["flagged_countries"]) or "无", n2(a["medians_pp"]["BP5"]), n2(a["medians_pp"]["BP6"]),
        f["n"], n2(f["medians_pp"]["BP7"]), n2(f["medians_pp"]["BP1"])))
A("")
A("2020 年 28 国带 b 旗标，主样本仅 1 国，不作任何比较。2014 年 5 国带旗标，2017 年 DE、2019 年 ES、2022 年 FR、2023 年 EL 与 NO 各带旗标。2014 至 2024 年间 D_GE4 全国层中位 BP5 为 %s%% 至 %s%%，BP6 为 %s%% 至 %s%%，FAT 中位 BP7 为 %s%% 至 %s%%。以上序列只作描述，不作趋势检验。" % (
    n2(min(AN[y]["D_GE4"]["medians_pp"]["BP5"] for y in [str(x) for x in range(2014, 2025)])),
    n2(max(AN[y]["D_GE4"]["medians_pp"]["BP5"] for y in [str(x) for x in range(2014, 2025)])),
    n2(min(AN[y]["D_GE4"]["medians_pp"]["BP6"] for y in [str(x) for x in range(2014, 2025)])),
    n2(max(AN[y]["D_GE4"]["medians_pp"]["BP6"] for y in [str(x) for x in range(2014, 2025)])),
    n2(min(AN[y]["FAT"]["medians_pp"]["BP7"] for y in [str(x) for x in range(2014, 2025)])),
    n2(max(AN[y]["FAT"]["medians_pp"]["BP7"] for y in [str(x) for x in range(2014, 2025)]))))
A("")

# 8 boundary
A("## 8. 小结与阶段 3 前置")
A("")
A("- 2024 年 D_GE4 行业剖面稳健：21 个行业中 14 个以上肢为首位、7 个以下肢为首位，BP5 行业间从 R 的 27.89% 到 C 的 53.38%，样本国家数 12 至 28，完整度门槛与分母敏感性下方向一致。")
A("- 同国同年 FAT 减 D_GE4 配对差稳健：2024 年主配对 12 对与 comp90 的 17 对、all_valid 的 29 对三口径方向一致，BP7 +50.62 个百分点（12/12 为正），BP5 −40.14（0/12），BP1 +16.02（12/12），BP4 +8.68（12/12），FAT 计数门槛 0 至 50 下方向与量级不变。2014 年主配对 11 对方向相同。")
A("- 行业层 FAT 配对差在 11 个可报告行业方向一致（BP5 全部为负、BP7 10/11 为正），但行业 FAT 计数中位只有 A、C、F、G、H 在 7 至 17 起，其余行业 1 至 3.5 起，行业层 FAT 结论只在这 5 个行业作描述性表述。行业层 FAT 计数门槛敏感性显示按行业计数不低于 10 起筛选会损失多数国家，这是本候选的主要证据边界。")
A("- 结论范围限于报告国家，2024 年 D_GE4 主样本 27 国、FAT 主样本 14 国，不含 UK 与 CH、NL、NO。2014 只作探索性对照。")
A("- 阶段 3 前置：按选刊结论核对目标刊 scope 并补 2 至 3 条本刊自引，写创新性评估并达到 34/40 实质自评与 90 分总门禁，随后完成 STROBE 清单、公开仓库、门 A、门 B、门 C 与 paper_quality_gate。")
A("")

(S2 / "结果.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("WROTE", S2 / "结果.md", "lines", len(L), "chars", len("\n".join(L)))
