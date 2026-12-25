# -*- coding: utf-8 -*-
"""生成 round-013 候选 3 补充材料 v1（S1 至 S7、补充图 S1 归档）并逐项断言。"""
import csv
import hashlib
import json
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
S2 = BASE / "论文流水线" / "阶段2-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
SUPP = S3 / "补充材料"
SUPP.mkdir(parents=True, exist_ok=True)

DATA = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
MD2 = S3 / "Manuscript_zh_v2_安全与环境工程.md"
STROBE2 = S3 / "STROBE_checklist_zh_v2.md"
FIG = S3 / "figures"

checks = []
fails = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
    if not cond:
        fails.append(f"{name}: {detail}")


CN = {
    "AT": "奥地利", "BE": "比利时", "BG": "保加利亚", "CH": "瑞士", "CY": "塞浦路斯",
    "CZ": "捷克", "DE": "德国", "DK": "丹麦", "EE": "爱沙尼亚", "EL": "希腊",
    "ES": "西班牙", "FI": "芬兰", "FR": "法国", "HR": "克罗地亚", "HU": "匈牙利",
    "IE": "爱尔兰", "IS": "冰岛", "IT": "意大利", "LT": "立陶宛", "LU": "卢森堡",
    "LV": "拉脱维亚", "MT": "马耳他", "NL": "荷兰", "NO": "挪威", "PL": "波兰",
    "PT": "葡萄牙", "RO": "罗马尼亚", "SE": "瑞典", "SI": "斯洛文尼亚", "SK": "斯洛伐克",
    "UK": "英国",
}
GEOS = list(CN.keys())

NACE_ZH = {
    "TOTAL": "全国层（TOTAL）",
    "A": "农林渔", "B": "采矿", "C": "制造", "D": "电力与燃气", "E": "供水与排水",
    "F": "建筑", "G": "批发零售", "H": "运输仓储", "I": "住宿餐饮", "J": "信息通信",
    "K": "金融保险", "L": "房地产", "M": "专业科技", "N": "行政支持", "O": "公共管理",
    "P": "教育", "Q": "卫生社会工作", "R": "娱乐文化", "S": "其他服务",
    "T": "家庭活动", "U": "境外组织",
}
NACE_ORDER = ["TOTAL", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L",
              "M", "N", "O", "P", "Q", "R", "S", "T", "U"]
ADEQ = ["TOTAL", "A", "C", "F", "G", "H"]
BP_ORDER = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]
BP_COLS = {
    "BP1": "BP1头部", "BP2": "BP2颈部", "BP3": "BP3背部", "BP4": "BP4躯干内脏",
    "BP5": "BP5上肢", "BP6": "BP6下肢", "BP7": "BP7全身多处", "OTH": "OTH其他部位",
}
YEARS = [str(y) for y in range(2014, 2025)]


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def f2(x):
    if x is None:
        return "—"
    return f"{x:.2f}"


def fp(p):
    if p is None:
        return "—"
    if p < 0.0001:
        return "<0.0001"
    return f"{p:.4f}"


def pct(frac):
    if frac is None:
        return "—"
    return f"{frac * 100:.2f}"


def num(v):
    if v is None or v == "":
        return "—"
    return f"{int(round(float(v))):,}"


def cnt(v):
    if v is None:
        return "—"
    return str(int(v))


def join_list(xs):
    return "、".join(xs) if xs else "无"


# 读面板
with (S2 / "injury_industry_panel.csv").open(encoding="utf-8-sig") as fh:
    panel_rows = list(csv.DictReader(fh))
NUM_COLS = ["total", "sum_cls", "completeness", "valid", "zero_report", "n_missing_cls",
            "flag_cells_stratum", "country_flag_cells", "national_fat_total",
            "BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH", "UNK"]
for r in panel_rows:
    for k in NUM_COLS:
        r[k] = float(r[k]) if r.get(k, "") != "" else None
check("panel_rows_15004", len(panel_rows) == 15004, len(panel_rows))
tot_panel = {(r["year"], r["geo"], r["severity"]): r
             for r in panel_rows if r["nace_r2"] == "TOTAL"}
check("panel_total_rows_682", len(tot_panel) == 682, len(tot_panel))
check("panel_total_main_years_124",
      sum(1 for k in tot_panel if k[0] in ("2014", "2024")) == 124,
      sum(1 for k in tot_panel if k[0] in ("2014", "2024")))

# 稿件补充材料引用的表号
md2_text = MD2.read_text(encoding="utf-8")
for sx in ("补充表S1", "补充表S2", "补充表S3", "补充表S4", "补充表S5", "补充表S6",
           "补充表S7", "补充图S1"):
    check(f"md2_cites_{sx}", sx in md2_text)

# ================= S1 =================
L = []
L.append("# 补充表S1 样本流、国家名单与各国完整度（2014年与2024年）")
L.append("")
L.append("**Supplementary Table S1** Sample flow, country lists and country-level completeness, 2014 and 2024")
L.append("")
L.append("> 数据源：阶段2 `injury_industry_panel.csv`（15,004 行，其中全国层 TOTAL 在 2014 与 2024 两个主比较年共 124 行）与 `results_stage2.json` 的 `sample_flow`、`paired_fat_minus_ge4` 与 `flags`。完整度＝8 类伤害部位合计 sum_cls 除以官方 TOTAL。主样本要求 valid 且完整度不低于 0.90 且国家年无旗标，FAT 另要求国家层 FAT 总数不低于 20 起。零值上报指 TOTAL 有值而 8 类与 OTH 全为 0，不视为零份额。")
L.append("")
L.append("## S1A 全国层样本流（2014年与2024年，D_GE4与FAT）")
L.append("")
L.append("| 年份 | 严重度 | 网格国家数 | 有TOTAL数据国家数 | 零值上报国家数 | valid国家数 | 原表缺失国家数 | 带旗标国家数 | 完整度中位 | 完整度最小 | 完整度最大 | 门槛0.80国家数 | 门槛0.85国家数 | 门槛0.90国家数 | 门槛0.95国家数 | 主样本国家数 |")
L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")

for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        sf = DATA["sample_flow"][yr][sev]["TOTAL"]
        tc = sf["threshold_counts"]
        L.append("| " + " | ".join([
            yr, sev, str(sf["grid"]), str(sf["n_total_present"]), str(sf["n_zero_zero_report"]),
            str(sf["n_valid"]), str(sf["n_missing"]), str(sf["n_flagged_country_years"]),
            f"{sf['completeness_median']:.4f}", f"{sf['completeness_min']:.4f}",
            f"{sf['completeness_max']:.4f}", str(tc["0.8"]), str(tc["0.85"]),
            str(tc["0.9"]), str(tc["0.95"]), str(sf["n_main"]),
        ]) + " |")
        check(f"s1a_grid_{yr}_{sev}", sf["grid"] == 31)
        check(f"s1a_main_len_{yr}_{sev}", sf["n_main"] == len(sf["main_countries"]))
        check(f"s1a_zero_len_{yr}_{sev}", sf["n_zero_zero_report"] == len(sf["zero_countries"]))
        check(f"s1a_miss_len_{yr}_{sev}", sf["n_missing"] == len(sf["missing_countries"]))
        check(f"s1a_thr090_len_{yr}_{sev}", tc["0.9"] == len(sf["threshold090_countries"]))
        # 由面板独立复算样本流
        prs = [tot_panel[(yr, g, sev)] for g in GEOS]
        n_valid = sum(1 for r in prs if r["valid"] == 1)
        n_zero = sum(1 for r in prs if r["zero_report"] == 1)
        n_miss = sum(1 for r in prs if r["total"] is None)
        n_flag = sum(1 for r in prs if (r["country_flag_cells"] or 0) > 0)
        check(f"s1a_valid_recalc_{yr}_{sev}", n_valid == sf["n_valid"], (n_valid, sf["n_valid"]))
        check(f"s1a_zero_recalc_{yr}_{sev}", n_zero == sf["n_zero_zero_report"])
        check(f"s1a_miss_recalc_{yr}_{sev}", n_miss == sf["n_missing"])
        check(f"s1a_flag_recalc_{yr}_{sev}", n_flag == sf["n_flagged_country_years"],
              (n_flag, sf["n_flagged_country_years"]))
        thr090 = [g for g in GEOS if tot_panel[(yr, g, sev)]["valid"] == 1
                  and (tot_panel[(yr, g, sev)]["completeness"] or 0) >= 0.90]
        check(f"s1a_thr090_recalc_{yr}_{sev}", set(thr090) == set(sf["threshold090_countries"]))
        main_re = []
        for g in GEOS:
            r = tot_panel[(yr, g, sev)]
            if r["valid"] == 1 and r["completeness"] >= 0.90 and (r["country_flag_cells"] or 0) == 0:
                if sev == "FAT" and (r["national_fat_total"] or 0) < 20:
                    continue
                main_re.append(g)
        check(f"s1a_main_recalc_{yr}_{sev}", set(main_re) == set(sf["main_countries"]),
              len(main_re))

L.append("")
L.append("注：2024年英国原表缺失。2024年FAT有TOTAL数据30国，其中爱尔兰为全零值行，valid为29国。2024年国家层FAT总数不低于20起的国家为24国，2014年为26国。2014年带旗标国家为 BE、EL、FR、NL、NO 五国，2024年无状态旗标。")
L.append("")
check("s1a_2014_dg_main_25", DATA["sample_flow"]["2014"]["D_GE4"]["TOTAL"]["n_main"] == 25)
check("s1a_2014_fat_main_12", DATA["sample_flow"]["2014"]["FAT"]["TOTAL"]["n_main"] == 12)
check("s1a_2024_dg_main_27", DATA["sample_flow"]["2024"]["D_GE4"]["TOTAL"]["n_main"] == 27)
check("s1a_2024_fat_main_14", DATA["sample_flow"]["2024"]["FAT"]["TOTAL"]["n_main"] == 14)
check("s1a_2014_dg_med", f"{DATA['sample_flow']['2014']['D_GE4']['TOTAL']['completeness_median']:.4f}" == "0.9945")
check("s1a_2014_fat_med", f"{DATA['sample_flow']['2014']['FAT']['TOTAL']['completeness_median']:.4f}" == "0.9362")
check("s1a_2024_dg_med", f"{DATA['sample_flow']['2024']['D_GE4']['TOTAL']['completeness_median']:.4f}" == "0.9937")
check("s1a_2024_fat_med", f"{DATA['sample_flow']['2024']['FAT']['TOTAL']['completeness_median']:.4f}" == "0.9755")
check("s1a_natfat20_2024", DATA["sample_flow"]["2024"]["FAT"]["TOTAL"]["n_national_fat_ge20"] == 24)
check("s1a_natfat20_2014", DATA["sample_flow"]["2014"]["FAT"]["TOTAL"]["n_national_fat_ge20"] == 26)

L.append("")
L.append("## S1B 国家名单（按年份与严重度）")
L.append("")
L.append("| 年份 | 严重度 | 组别 | 国家数 | 国家名单 |")
L.append("|---|---|---|---:|---|")
for yr in ("2014", "2024"):
    flags_geos = DATA["flags"][yr]["geos"]
    for sev in ("D_GE4", "FAT"):
        sf = DATA["sample_flow"][yr][sev]["TOTAL"]
        thr = sf["threshold090_countries"]
        L.append(f"| {yr} | {sev} | 完整度不低于0.90（阈值筛选） | {len(thr)} | {join_list(thr)} |")
        mc = sf["main_countries"]
        L.append(f"| {yr} | {sev} | 主样本 | {len(mc)} | {join_list(mc)} |")
        zc = sf["zero_countries"]
        L.append(f"| {yr} | {sev} | 零值上报 | {len(zc)} | {join_list(zc)} |")
        msc = sf["missing_countries"]
        L.append(f"| {yr} | {sev} | 原表缺失 | {len(msc)} | {join_list(msc)} |")
    L.append(f"| {yr} | 两严重度 | 全表带旗标国家 | {len(flags_geos)} | {join_list(flags_geos)} |")
    pm = DATA["paired_fat_minus_ge4"][yr]["main"]["TOTAL"]
    check(f"s1b_pair_n_{yr}", pm["n_pairs"] == len(pm["countries"]))
    L.append(f"| {yr} | 两严重度 | 同国同年主配对（FAT减D_GE4） | {pm['n_pairs']} | {join_list(pm['countries'])} |")

L.append("")
L.append("## S1C 各国完整度明细（全国层 TOTAL，31国×2年×2严重度）")
L.append("")
L.append("| 年份 | 国家代码 | 国家 | 严重度 | TOTAL | sum_cls | 完整度/% | valid | 零值上报 | 主样本 | 国家层FAT总数 | 状态说明 |")
L.append("|---|---|---|---|---:|---:|---:|---|---|---|---:|---|")
detail_rows = 0
main_counters = {("2014", "D_GE4"): 0, ("2014", "FAT"): 0, ("2024", "D_GE4"): 0, ("2024", "FAT"): 0}
status_counters = {("2014", "D_GE4"): {}, ("2014", "FAT"): {}, ("2024", "D_GE4"): {}, ("2024", "FAT"): {}}
for yr in ("2014", "2024"):
    flag_geos = set(DATA["flags"][yr]["geos"])
    for sev in ("D_GE4", "FAT"):
        sf = DATA["sample_flow"][yr][sev]["TOTAL"]
        main_set = set(sf["main_countries"])
        zero_set = set(sf["zero_countries"])
        miss_set = set(sf["missing_countries"])
        for geo in GEOS:
            r = tot_panel[(yr, geo, sev)]
            if geo in miss_set:
                total = scl = comp = "—"
                valid = "否"
                zero = "—"
                in_main = "否"
                natfat = "—"
                status = "原表缺失"
                check(f"s1c_miss_{yr}_{sev}_{geo}", r["total"] is None and r["valid"] == 0)
            else:
                total = num(r["total"])
                scl = num(r["sum_cls"])
                comp = pct(r["completeness"])
                valid = "是" if r["valid"] == 1 else "否"
                zero = "是" if r["zero_report"] == 1 else "否"
                in_main = "是" if geo in main_set else "否"
                natfat = num(r["national_fat_total"])
                if geo in zero_set:
                    status = "零值上报"
                    check(f"s1c_zero_{yr}_{sev}_{geo}",
                          r["zero_report"] == 1 and (r["sum_cls"] or 0) == 0)
                elif geo in main_set:
                    status = "主样本"
                    check(f"s1c_main_valid_{yr}_{sev}_{geo}",
                          r["valid"] == 1 and r["completeness"] >= 0.90
                          and (r["country_flag_cells"] or 0) == 0)
                    if sev == "FAT":
                        check(f"s1c_main_fat20_{yr}_{sev}_{geo}",
                              (r["national_fat_total"] or 0) >= 20)
                else:
                    reasons = []
                    if r["valid"] != 1:
                        reasons.append("不满足valid")
                    if r["completeness"] is not None and r["completeness"] < 0.90:
                        reasons.append("完整度不足0.90")
                    if sev == "FAT" and (r["national_fat_total"] or 0) < 20:
                        reasons.append("国家层FAT总数不足20起")
                    if geo in flag_geos:
                        reasons.append("国家年带b旗标")
                    status = ("未入主样本（" + "，".join(reasons) + "）") if reasons else "未入主样本"
            L.append(f"| {yr} | {geo} | {CN[geo]} | {sev} | {total} | {scl} | {comp} | {valid} | {zero} | {in_main} | {natfat} | {status} |")
            detail_rows += 1
            if in_main == "是":
                main_counters[(yr, sev)] += 1
            key_status = status.split("（")[0]
            status_counters[(yr, sev)][key_status] = status_counters[(yr, sev)].get(key_status, 0) + 1
            if geo in miss_set:
                check(f"s1c_row_miss_{yr}_{sev}_{geo}", r["total"] is None and r["valid"] == 0)

check("s1c_rows_124", detail_rows == 124, detail_rows)
for key, n in main_counters.items():
    check(f"s1c_main_cnt_{key[0]}_{key[1]}",
          n == DATA["sample_flow"][key[0]][key[1]]["TOTAL"]["n_main"], (n, key))
L.append("")
L.append("注：状态说明栏按不满足条件的组合并列列出，先后为不满足valid、完整度不足0.90、国家层FAT总数不足20起与国家年带b旗标。零值上报行与主样本行的 valid 与零值标记按 `injury_industry_panel.csv` 原值填写。")
L.append("")
s1_path = SUPP / "补充表S1_样本流_国家名单与各国完整度_2014_2024.md"
s1_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ================= S2 =================
L = []
L.append("# 补充表S2 2024年21个行业样本覆盖与FAT计数中位")
L.append("")
L.append("**Supplementary Table S2** Industry sample coverage and median fatal counts across 21 NACE sections, 2024")
L.append("")
L.append("> 数据源：阶段2 `results_stage2.json` 的 `sample_flow.2024`、`fat_section_count_dist.2024` 与 `paired_fat_minus_ge4.2024.main`。主样本要求完整度不低于 0.90 且国家年无旗标，FAT 另要求国家层 FAT 总数不低于 20 起。同国同年主配对要求同国同年两严重度同时进入主样本。可报告行业指同国同年主配对数不低于 10 的行业。计数充足行业指 FAT 主样本国家数不低于 10 且行业 FAT 中位计数不低于 5 起的行业。表格含 TOTAL 全国层参照行。")
L.append("")
L.append("## S2A 2024年21个行业与全国层样本覆盖与FAT计数中位")
L.append("")
L.append("| NACE | 行业 | D_GE4主样本国家数 | FAT主样本国家数 | FAT中位计数 | FAT Q1 | FAT Q3 | FAT最小值 | FAT最大值 | FAT计数不低于10国家数 | FAT计数不低于20国家数 | FAT计数不低于50国家数 | 同国同年主配对数 | 行业类别 |")
L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")

for nace in NACE_ORDER:
    sf_dg = DATA["sample_flow"]["2024"]["D_GE4"][nace]
    sf_fat = DATA["sample_flow"]["2024"]["FAT"][nace]
    dist = DATA["fat_section_count_dist"]["2024"].get(nace, {})
    pair = DATA["paired_fat_minus_ge4"]["2024"]["main"][nace]
    check(f"s2_dg_len_{nace}", sf_dg["n_main"] == len(sf_dg["main_countries"]))
    check(f"s2_fat_len_{nace}", sf_fat["n_main"] == len(sf_fat["main_countries"]))
    check(f"s2_dist_n_{nace}", (dist.get("n") or 0) == sf_fat["n_main"], (dist.get("n"), sf_fat["n_main"]))
    check(f"s2_pair_len_{nace}", pair["n_pairs"] == len(pair["countries"]))
    if nace == "TOTAL":
        cat = "全国层参照"
    elif nace in ADEQ[1:]:
        cat = "计数充足行业"
    elif pair["n_pairs"] >= 10:
        cat = "FAT计数未达标（探索性参考）"
    else:
        cat = "配对数不足10（不进入结论）"
    L.append("| " + " | ".join([
        nace, NACE_ZH[nace], str(sf_dg["n_main"]), str(sf_fat["n_main"]),
        f2(dist.get("median")), f2(dist.get("q1")), f2(dist.get("q3")),
        f2(dist.get("min")), f2(dist.get("max")),
        str(dist.get("n_ge10", 0)), str(dist.get("n_ge20", 0)), str(dist.get("n_ge50", 0)),
        str(pair["n_pairs"]), cat,
    ]) + " |")

L.append("")
L.append("注：D_GE4主样本国家数在21个行业中为12至28国，其中17个行业为27至28国，J信息与通信为25国，K金融与保险为26国，T家庭活动为12国，U境外组织为14国。2024年FAT行业层主样本国家数最高为A与O各16国，TOTAL、C、H与N各14国，E、F与I各13国，G与M各11国，B、P与Q各10国，D与S各9国，L为7国，J与R各6国，K与T各4国，U为0国。行业层FAT计数中位在A、C、F、G、H五行业为7至17起，其余有FAT数据的15个行业为1至4起。")
L.append("")

# 断言与稿件口径一致
dg_re = [n for n in NACE_ORDER if n != "TOTAL"]
n2728 = [n for n in dg_re if DATA["sample_flow"]["2024"]["D_GE4"][n]["n_main"] in (27, 28)]
check("s2_17_sections_27_28", len(n2728) == 17, len(n2728))
check("s2_J_25", DATA["sample_flow"]["2024"]["D_GE4"]["J"]["n_main"] == 25)
check("s2_K_26", DATA["sample_flow"]["2024"]["D_GE4"]["K"]["n_main"] == 26)
check("s2_T_12", DATA["sample_flow"]["2024"]["D_GE4"]["T"]["n_main"] == 12)
check("s2_U_14", DATA["sample_flow"]["2024"]["D_GE4"]["U"]["n_main"] == 14)
fat_expected = {"A": 16, "O": 16, "TOTAL": 14, "C": 14, "H": 14, "N": 14, "E": 13, "F": 13,
                "I": 13, "G": 11, "M": 11, "B": 10, "P": 10, "Q": 10, "D": 9, "S": 9,
                "L": 7, "J": 6, "R": 6, "K": 4, "T": 4, "U": 0}
for k, v in fat_expected.items():
    check(f"s2_fat_n_{k}", DATA["sample_flow"]["2024"]["FAT"][k]["n_main"] == v,
          DATA["sample_flow"]["2024"]["FAT"][k]["n_main"])
adq_re = [n for n in dg_re if DATA["sample_flow"]["2024"]["FAT"][n]["n_main"] >= 10
          and (DATA["fat_section_count_dist"]["2024"][n].get("median") or 0) >= 5]
check("s2_adequate_ACFGH", adq_re == ["A", "C", "F", "G", "H"], adq_re)
check("s2_reportable_pairs_11",
      sorted([n for n in dg_re if DATA["paired_fat_minus_ge4"]["2024"]["main"][n]["n_pairs"] >= 10])
      == sorted(["A", "C", "E", "F", "G", "H", "I", "M", "N", "O", "P"]))
check("s2_under10_10",
      sorted([n for n in dg_re if DATA["paired_fat_minus_ge4"]["2024"]["main"][n]["n_pairs"] < 10])
      == sorted(["B", "D", "J", "K", "L", "Q", "R", "S", "T", "U"]))
adq_meds = [DATA["fat_section_count_dist"]["2024"][n]["median"] for n in ["A", "C", "F", "G", "H"]]
check("s2_adq_med_7_17", min(adq_meds) == 7.0 and max(adq_meds) == 17.0, adq_meds)
other_meds = [DATA["fat_section_count_dist"]["2024"][n]["median"] for n in dg_re
              if n not in ["A", "C", "F", "G", "H", "U"]]
check("s2_other15_med_1_4", len(other_meds) == 15 and min(other_meds) == 1.0
      and max(other_meds) <= 4.0, (len(other_meds), min(other_meds), max(other_meds)))
for n in ("E", "I", "M", "N", "O", "P"):
    n_p = DATA["paired_fat_minus_ge4"]["2024"]["main"][n]["n_pairs"]
    med = DATA["fat_section_count_dist"]["2024"][n]["median"]
    check(f"s2_six_exploratory_{n}", n_p >= 10 and med < 5, (n_p, med))

s2_path = SUPP / "补充表S2_2024年21个行业样本覆盖与FAT计数中位.md"
s2_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ================= S3 =================
L = []
L.append("# 补充表S3 2014年与2024年全国层及计数充足行业FAT构成")
L.append("")
L.append("**Supplementary Table S3** Fatal (FAT) body-part composition at national level and in count-adequate industries, 2014 and 2024")
L.append("")
L.append("> 数据源：阶段2 `results_stage2.json` 的 `composition.2014.FAT`、`composition.2024.FAT` 与 `fat_section_count_dist`。中位份额分母为 BP1 至 BP7 与 OTH 八类合计 sum_cls，单位为百分数。计数充足行业按 2024 年口径为 A、C、F、G、H 五行业，2014 年同为这五个行业。其余行业不在此单列构成。")
L.append("")
for year, tag in (("2024", "S3A"), ("2014", "S3B")):
    L.append(f"## {tag} {year}年全国层与5个计数充足行业FAT构成（中位份额，%）")
    L.append("")
    L.append("| NACE | 行业 | n | FAT中位计数 | BP1头部 | BP2颈部 | BP3背部 | BP4躯干内脏 | BP5上肢 | BP6下肢 | BP7全身多处 | OTH其他部位 | 首位类别 |")
    L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for nace in ADEQ:
        blk = DATA["composition"][year]["FAT"][nace]["main"]
        dist = DATA["fat_section_count_dist"][year].get(nace, {})
        check(f"s3_{year}_{nace}_n", blk["n"] == DATA["sample_flow"][year]["FAT"][nace]["n_main"],
              (blk["n"], DATA["sample_flow"][year]["FAT"][nace]["n_main"]))
        check(f"s3_{year}_{nace}_distn", (dist.get("n") or 0) == blk["n"])
        cats = blk["categories"]
        vals = {bp: cats[bp]["median_pp"] for bp in BP_ORDER}
        top_val = max(vals.values())
        tops = [BP_COLS[bp] for bp in BP_ORDER if abs(vals[bp] - top_val) < 1e-9]
        L.append("| " + " | ".join([
            nace, NACE_ZH[nace], str(blk["n"]), f2(dist.get("median")),
        ] + [f2(vals[bp]) for bp in BP_ORDER] + ["与".join(tops)]) + " |")
    L.append("")
    if year == "2024":
        L.append("注：2024年FAT主样本14国。五个计数充足行业的BP7中位为48.32%至65.52%，BP1中位为15.38%至25.71%，BP5与BP6中位均为0.00%。TOTAL行BP7、BP1与BP4中位分别为53.16%、23.32%与12.08%。")
        L.append("")
    else:
        L.append("注：2014年FAT主样本12国。按同一规则2014年计数充足行业同为A、C、F、G、H五行业，五行业FAT中位计数为8至30起。")
        L.append("")

L.append("## S3C 全国层TOTAL的FAT中位份额与四分位（2014年与2024年）")
L.append("")
L.append("| 类别 | 2014中位/% | 2014 Q1/% | 2014 Q3/% | 2024中位/% | 2024 Q1/% | 2024 Q3/% | 2024减2014/百分点 |")
L.append("|---|---:|---:|---:|---:|---:|---:|---:|")
for bp in BP_ORDER:
    a = DATA["composition"]["2014"]["FAT"]["TOTAL"]["main"]["categories"][bp]
    b = DATA["composition"]["2024"]["FAT"]["TOTAL"]["main"]["categories"][bp]
    L.append(f"| {BP_COLS[bp]} | {f2(a['median_pp'])} | {f2(a['q1_pp'])} | {f2(a['q3_pp'])} | {f2(b['median_pp'])} | {f2(b['q1_pp'])} | {f2(b['q3_pp'])} | {f2(b['median_pp'] - a['median_pp'])} |")
L.append("")
L.append("注：中位与四分位为跨国家中位数，四分位按inclusive法计算。2014年n=12，2024年n=14。末列为两个横断面中位数之差，只作描述。")

# 校验稿件中的构成数字
adq_bp7 = [DATA["composition"]["2024"]["FAT"][n]["main"]["categories"]["BP7"]["median_pp"] for n in ["A", "C", "F", "G", "H"]]
adq_bp1 = [DATA["composition"]["2024"]["FAT"][n]["main"]["categories"]["BP1"]["median_pp"] for n in ["A", "C", "F", "G", "H"]]
check("s3_2024_bp7_range", f2(min(adq_bp7)) == "48.32" and f2(max(adq_bp7)) == "65.52", (min(adq_bp7), max(adq_bp7)))
check("s3_2024_bp1_range", f2(min(adq_bp1)) == "15.38" and f2(max(adq_bp1)) == "25.71", (min(adq_bp1), max(adq_bp1)))
for n in ["A", "C", "F", "G", "H"]:
    for bp in ("BP5", "BP6"):
        check(f"s3_2024_{n}_{bp}_0", DATA["composition"]["2024"]["FAT"][n]["main"]["categories"][bp]["median_pp"] == 0.0)
t24 = DATA["composition"]["2024"]["FAT"]["TOTAL"]["main"]["categories"]
t14 = DATA["composition"]["2014"]["FAT"]["TOTAL"]["main"]["categories"]
check("s3_2024_tot_bp7", f2(t24["BP7"]["median_pp"]) == "53.16")
check("s3_2024_tot_bp1", f2(t24["BP1"]["median_pp"]) == "23.32")
check("s3_2024_tot_bp4", f2(t24["BP4"]["median_pp"]) == "12.08")
check("s3_2014_tot_bp7", f2(t14["BP7"]["median_pp"]) == "42.65")
check("s3_2014_tot_bp1", f2(t14["BP1"]["median_pp"]) == "29.95")
adq14 = [DATA["fat_section_count_dist"]["2014"][n]["median"] for n in ["A", "C", "F", "G", "H"]]
check("s3_2014_adq_med_8_30", f2(min(adq14)) == "8.00" and f2(max(adq14)) == "30.00", adq14)
check("s3_2014_adq_set", sorted(DATA["reportable"]["FAT_count_adequate_2014"]) == sorted(["A", "C", "F", "G", "H", "TOTAL"]))

s3_path = SUPP / "补充表S3_2014年与2024年全国层及计数充足行业FAT构成.md"
s3_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ================= S4 =================
L = []
L.append("# 补充表S4 全部行业配对差（含配对数不足10的行业）与2014年对照")
L.append("")
L.append("**Supplementary Table S4** Paired fatal minus non-fatal differences for all NACE sections, including sections with fewer than 10 pairs, and the 2014 comparison")
L.append("")
L.append("> 数据源：阶段2 `results_stage2.json` 的 `paired_fat_minus_ge4`。配对差＝同国同年 FAT 份额减 D_GE4 份额，正值为致死端份额更高。主配对要求同国同年两严重度均满足主样本规则。bootstrap 区间为 2,000 次国家重采样（种子 20261226），p 为双侧 Wilcoxon 符号秩检验，BH q 为 8 类伤害部位内 Benjamini-Hochberg 校正。表格列出全部 22 个 NACE 结果，主配对数不足 10 的行业只列不作结论。")
L.append("")

for year, tag in (("2024", "S4A"), ("2014", "S4B")):
    L.append(f"## {tag} {year}年主配对全部NACE与8类伤害部位配对差")
    L.append("")
    L.append("| NACE | 行业 | n对 | 类别 | 中位差/pp | Q1/pp | Q3/pp | 正/负/零 | Wilcoxon p | BH q |")
    L.append("|---|---|---:|---|---:|---:|---:|---|---:|---:|")
    n_rows = 0
    for nace in NACE_ORDER:
        blk = DATA["paired_fat_minus_ge4"][year]["main"][nace]
        for bp in BP_ORDER:
            c = blk["categories"][bp]
            if c is None:
                L.append(f"| {nace} | {NACE_ZH[nace]} | {blk['n_pairs']} | {BP_COLS[bp]} | — | — | — | — | — | — |")
                n_rows += 1
                continue
            check(f"s4_{year}_{nace}_{bp}_n", c["n_pairs"] == blk["n_pairs"])
            check(f"s4_{year}_{nace}_{bp}_sum",
                  c["n_positive"] + c["n_negative"] + c["n_zero"] == blk["n_pairs"])
            L.append(f"| {nace} | {NACE_ZH[nace]} | {blk['n_pairs']} | {BP_COLS[bp]} | {f2(c['median_pp'])} | {f2(c['q1_pp'])} | {f2(c['q3_pp'])} | {c['n_positive']}/{c['n_negative']}/{c['n_zero']} | {fp(c['wilcoxon_p'])} | {fp(c['bh_q_wilcoxon'])} |")
            n_rows += 1
    check(f"s4_{year}_rows_176", n_rows == 176, n_rows)
    L.append("")

L.append("## S4C 全国层不同配对样本口径对照（FAT减D_GE4）")
L.append("")
L.append("| 年份 | 口径 | n对 | BP7全身多处 | BP1头部 | BP4躯干内脏 | BP5上肢 | BP6下肢 | BP3背部 | BP2颈部 | OTH其他部位 |")
L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for year in ("2024", "2014"):
    for sample, nm in (("main", "主配对（完整度≥0.90且无旗标，FAT另国家层总数≥20起）"),
                       ("comp90", "完整度≥0.90配对（无旗标，不设FAT计数门槛）"),
                       ("all_valid", "全部valid配对（无旗标，不设完整度与FAT计数门槛）")):
        blk = DATA["paired_fat_minus_ge4"][year][sample]["TOTAL"]
        vals = [f2(blk["categories"][bp]["median_pp"]) for bp in ("BP7", "BP1", "BP4", "BP5", "BP6", "BP3", "BP2", "OTH")]
        L.append(f"| {year} | {nm} | {blk['n_pairs']} | " + " | ".join(vals) + " |")
        for bp in ("BP7", "BP1", "BP4", "BP5", "BP6", "BP3", "BP2", "OTH"):
            c = blk["categories"][bp]
            check(f"s4c_{year}_{sample}_{bp}_n", c["n_pairs"] == blk["n_pairs"])

L.append("")
L.append("## S4D 全国层主配对符号检验与置换检验")
L.append("")
L.append("| 类别 | 2024中位差/pp | 2024符号检验 p | 2024置换均值 p | 2024 BH q | 2014中位差/pp | 2014符号检验 p | 2014置换均值 p | 2014 BH q |")
L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
for bp in BP_ORDER:
    a = DATA["paired_fat_minus_ge4"]["2024"]["main"]["TOTAL"]["categories"][bp]
    b = DATA["paired_fat_minus_ge4"]["2014"]["main"]["TOTAL"]["categories"][bp]
    L.append(f"| {BP_COLS[bp]} | {f2(a['median_pp'])} | {fp(a['sign_test_p'])} | {fp(a['perm_mean_p'])} | {fp(a['bh_q_wilcoxon'])} | {f2(b['median_pp'])} | {fp(b['sign_test_p'])} | {fp(b['perm_mean_p'])} | {fp(b['bh_q_wilcoxon'])} |")

L.append("")
L.append("注：2024年主配对12国为 AT、BG、DE、EL、ES、FI、HU、LT、PL、PT、RO 与 SK，2014年主配对11国为 AT、BG、DE、ES、FI、IE、LT、PL、PT、RO 与 SI。2024年主配对数不低于10的行业为 A、C、E、F、G、H、I、M、N、O 与 P 共11个行业，B、D、J、K、L、Q、R、S、T 与 U 共10个行业主配对数不足10。2014年主配对数不低于10的行业为 A、B、C、F、G、I、M、N、O、Q 与 S 共11个行业。")
L.append("")
L.append("注：配对差与 q 值的符号约定为正值表示致死端份额高于非致死端。bootstrap 95%区间见阶段2 `results_stage2.json` 的 `paired_fat_minus_ge4`。")
L.append("")

# S4 断言
p24 = DATA["paired_fat_minus_ge4"]["2024"]["main"]["TOTAL"]
p14 = DATA["paired_fat_minus_ge4"]["2014"]["main"]["TOTAL"]
check("s4_2024_main_12", p24["n_pairs"] == 12)
check("s4_2014_main_11", p14["n_pairs"] == 11)
exp24 = {"BP7": ("50.62", "0.0040"), "BP5": ("-40.14", "0.0040"), "BP1": ("16.02", "0.0040"),
         "BP4": ("8.68", "0.0040"), "BP6": ("-31.99", "0.0040"), "BP3": ("-2.94", "0.0180"),
         "BP2": ("-0.08", "0.4101"), "OTH": ("0.00", "0.1773")}
for bp, (med, q) in exp24.items():
    check(f"s4_2024_{bp}_med", f2(p24["categories"][bp]["median_pp"]) == med,
          f2(p24["categories"][bp]["median_pp"]))
    check(f"s4_2024_{bp}_q", fp(p24["categories"][bp]["bh_q_wilcoxon"]) == q,
          fp(p24["categories"][bp]["bh_q_wilcoxon"]))
exp14 = {"BP7": "39.69", "BP5": "-40.03", "BP1": "17.51", "BP4": "14.80"}
for bp, med in exp14.items():
    check(f"s4_2014_{bp}_med", f2(p14["categories"][bp]["median_pp"]) == med)
for sample, exp in (("comp90", {"BP7": "50.77", "BP5": "-40.06", "BP1": "14.11", "BP4": "9.00"}),
                    ("all_valid", {"BP7": "46.31", "BP5": "-39.72", "BP1": "14.91", "BP4": "8.36"})):
    blk = DATA["paired_fat_minus_ge4"]["2024"][sample]["TOTAL"]
    for bp, med in exp.items():
        check(f"s4_2024_{sample}_{bp}", f2(blk["categories"][bp]["median_pp"]) == med,
              f2(blk["categories"][bp]["median_pp"]))
check("s4_2024_comp90_n17", DATA["paired_fat_minus_ge4"]["2024"]["comp90"]["TOTAL"]["n_pairs"] == 17)
check("s4_2024_allvalid_n29", DATA["paired_fat_minus_ge4"]["2024"]["all_valid"]["TOTAL"]["n_pairs"] == 29)
rep_pairs_24 = sorted([n for n in NACE_ORDER[1:]
                       if DATA["paired_fat_minus_ge4"]["2024"]["main"][n]["n_pairs"] >= 10])
check("s4_rep_pairs_24", rep_pairs_24 == sorted(["A", "C", "E", "F", "G", "H", "I", "M", "N", "O", "P"]), rep_pairs_24)
rep_pairs_14 = sorted([n for n in NACE_ORDER[1:]
                       if DATA["paired_fat_minus_ge4"]["2014"]["main"][n]["n_pairs"] >= 10])
check("s4_rep_pairs_14", rep_pairs_14 == sorted(["A", "B", "C", "F", "G", "I", "M", "N", "O", "Q", "S"]), rep_pairs_14)

s4_path = SUPP / "补充表S4_全部行业配对差与2014年对照.md"
s4_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ================= S5 =================
L = []
L.append("# 补充表S5 敏感性分析（完整度门槛、FAT计数门槛、分母口径、EU27_2020、旗标国纳入与合并大类）")
L.append("")
L.append("**Supplementary Table S5** Sensitivity analysis for completeness threshold, fatal count threshold, denominator, EU27_2020 aggregate, flag inclusion and broad industry groups")
L.append("")
L.append("> 数据源：阶段2 `results_stage2.json` 的 `sensitivity` 与 `paired_fat_minus_ge4`。完整度门槛、FAT 计数门槛与分母口径敏感性针对 2024 年。EU27_2020 为 Eurostat 官方汇总代码的报告国聚合，只作参照。旗标国纳入敏感性针对 2014 年。合并大类将 A 至 F 合并为货物生产组，将 G 至 S 合并为服务组。")
L.append("")

S5_LABEL = {
    "all_valid": "全部valid（不设完整度门槛）",
    "0.8": "0.80",
    "0.85": "0.85",
    "0.9": "0.90（主样本）",
    "0.95": "0.95",
}
SEV_ORDER = ("D_GE4", "FAT")

L.append("## S5A 2024年完整度门槛敏感性（全国层 TOTAL）")
L.append("")
for sev, tag in (("D_GE4", "S5A1"), ("FAT", "S5A2")):
    L.append(f"### {tag} 完整度门槛下{sev}全国层国家数、完整度中位与中位份额（%）")
    L.append("")
    L.append("| 门槛 | n | 完整度中位 | BP1头部 | BP2颈部 | BP3背部 | BP4躯干内脏 | BP5上肢 | BP6下肢 | BP7全身多处 | OTH其他部位 |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for thr in ("all_valid", "0.8", "0.85", "0.9", "0.95"):
        b = DATA["sensitivity"]["completeness_thresholds"][thr][sev]["TOTAL"]
        check(f"s5a_{sev}_{thr}_n", b["n"] == len(b["countries"]))
        L.append("| " + " | ".join([
            S5_LABEL[thr] if sev == "D_GE4" or thr != "all_valid" else "全部valid且FAT总数≥20起（不设完整度门槛）",
            str(b["n"]), f"{b['completeness_median']:.4f}",
        ] + [f2(b["medians_pp"][bp]) for bp in BP_ORDER]) + " |")
    L.append("")

L.append("### S5A3 完整度门槛国家名单（2024年）")
L.append("")
L.append("| 门槛 | 严重度 | 国家数 | 国家名单 |")
L.append("|---|---|---:|---|")
for thr in ("all_valid", "0.8", "0.85", "0.9", "0.95"):
    for sev in SEV_ORDER:
        b = DATA["sensitivity"]["completeness_thresholds"][thr][sev]["TOTAL"]
        L.append(f"| {S5_LABEL[thr]} | {sev} | {b['n']} | {join_list(b['countries'])} |")

L.append("")
L.append("### S5A4 完整度门槛下关键行业（TOTAL、A、C、F、G、H）的国家数与中位份额")
L.append("")
L.append("| 门槛 | 严重度 | 行业 | n | BP1头部 | BP2颈部 | BP3背部 | BP4躯干内脏 | BP5上肢 | BP6下肢 | BP7全身多处 | OTH其他部位 |")
L.append("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for thr in ("all_valid", "0.8", "0.85", "0.9", "0.95"):
    for sev in SEV_ORDER:
        for nace in ADEQ:
            b = DATA["sensitivity"]["completeness_thresholds"][thr][sev][nace]
            check(f"s5a4_{sev}_{thr}_{nace}_n", b["n"] == len(b["countries"]))
            L.append("| " + " | ".join([
                S5_LABEL[thr], sev, nace, str(b["n"]),
            ] + [f2(b["medians_pp"][bp]) for bp in BP_ORDER]) + " |")

L.append("")
L.append("## S5B 2024年FAT计数门槛敏感性（全国层 TOTAL）")
L.append("")
L.append("### S5B1 全国层FAT中位份额与配对中位差")
L.append("")
L.append("| FAT计数门槛 | FAT国家数 | 配对数 | FAT BP1 | FAT BP2 | FAT BP3 | FAT BP4 | FAT BP5 | FAT BP6 | FAT BP7 | FAT OTH | 配对 BP1 | 配对 BP2 | 配对 BP3 | 配对 BP4 | 配对 BP5 | 配对 BP6 | 配对 BP7 | 配对 OTH |")
L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for thr in ("0", "10", "20", "30", "50"):
    b = DATA["sensitivity"]["fat_count_thresholds"][thr]["TOTAL"]
    check(f"s5b1_{thr}_n", b["n_fat"] == len(b["fat_countries"]))
    check(f"s5b1_{thr}_pairs", b["n_pairs"] == len(b["pairs"]))
    L.append("| " + " | ".join([
        thr, str(b["n_fat"]), str(b["n_pairs"]),
    ] + [f2(b["fat_medians_pp"][bp]) for bp in BP_ORDER]
        + [f2(b["paired_medians_pp"][bp]) for bp in BP_ORDER]) + " |")

L.append("")
L.append("### S5B2 FAT计数门槛下的国家与配对名单（全国层）")
L.append("")
L.append("| FAT计数门槛 | FAT国家名单 | 配对名单 |")
L.append("|---|---|---|")
for thr in ("0", "10", "20", "30", "50"):
    b = DATA["sensitivity"]["fat_count_thresholds"][thr]["TOTAL"]
    pairs = ["-".join(p) if isinstance(p, list) else str(p) for p in b["pairs"]]
    L.append(f"| {thr} | {join_list(b['fat_countries'])} | {join_list(pairs)} |")

L.append("")
L.append("### S5B3 FAT计数门槛下关键行业（TOTAL、A、C、F、G、H）的样本与中位")
L.append("")
L.append("| 门槛 | 行业 | n_fat | n_pairs | FAT BP7 | FAT BP1 | 配对 BP7 | 配对 BP5 | 配对 BP1 | 配对 BP4 |")
L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
for thr in ("0", "10", "20", "30", "50"):
    for nace in ADEQ:
        b = DATA["sensitivity"]["fat_count_thresholds"][thr][nace]
        check(f"s5b3_{thr}_{nace}_n", b["n_fat"] == len(b["fat_countries"]))
        check(f"s5b3_{thr}_{nace}_p", b["n_pairs"] == len(b["pairs"]))
        L.append(f"| {thr} | {nace} | {b['n_fat']} | {b['n_pairs']} | {f2(b['fat_medians_pp']['BP7'])} | {f2(b['fat_medians_pp']['BP1'])} | {f2(b['paired_medians_pp']['BP7'])} | {f2(b['paired_medians_pp']['BP5'])} | {f2(b['paired_medians_pp']['BP1'])} | {f2(b['paired_medians_pp']['BP4'])} |")

# 完整性门槛断言
ct = DATA["sensitivity"]["completeness_thresholds"]
for thr in ("0.8", "0.85", "0.9"):
    check(f"s5a_dg_n27_{thr}", ct[thr]["D_GE4"]["TOTAL"]["n"] == 27)
    check(f"s5a_dg_bp5_{thr}", f2(ct[thr]["D_GE4"]["TOTAL"]["medians_pp"]["BP5"]) == "41.15")
check("s5a_dg_n25_095", ct["0.95"]["D_GE4"]["TOTAL"]["n"] == 25)
check("s5a_dg_bp6_095", f2(ct["0.95"]["D_GE4"]["TOTAL"]["medians_pp"]["BP6"]) == "32.45")
check("s5a_dg_allvalid_n30", ct["all_valid"]["D_GE4"]["TOTAL"]["n"] == 30)
check("s5a_dg_allvalid_bp5", f2(ct["all_valid"]["D_GE4"]["TOTAL"]["medians_pp"]["BP5"]) == "40.63")
check("s5a_fat_n15_08", ct["0.8"]["FAT"]["TOTAL"]["n"] == 15)
check("s5a_fat_n15_085", ct["0.85"]["FAT"]["TOTAL"]["n"] == 15)
check("s5a_fat_bp7_08", f2(ct["0.8"]["FAT"]["TOTAL"]["medians_pp"]["BP7"]) == "52.73")
check("s5a_fat_bp7_085", f2(ct["0.85"]["FAT"]["TOTAL"]["medians_pp"]["BP7"]) == "52.73")
check("s5a_fat_n14_09", ct["0.9"]["FAT"]["TOTAL"]["n"] == 14)
check("s5a_fat_bp7_09", f2(ct["0.9"]["FAT"]["TOTAL"]["medians_pp"]["BP7"]) == "53.16")
check("s5a_fat_n12_095", ct["0.95"]["FAT"]["TOTAL"]["n"] == 12)
check("s5a_fat_bp7_095", f2(ct["0.95"]["FAT"]["TOTAL"]["medians_pp"]["BP7"]) == "54.30")
# FAT 计数门槛断言
fct = DATA["sensitivity"]["fat_count_thresholds"]
check("s5b_pairs_seq", [fct[t]["TOTAL"]["n_pairs"] for t in ("0", "10", "20", "30", "50")] == [17, 13, 12, 11, 9])
bp7s = [fct[t]["TOTAL"]["paired_medians_pp"]["BP7"] for t in ("0", "10", "20", "30", "50")]
bp5s = [fct[t]["TOTAL"]["paired_medians_pp"]["BP5"] for t in ("0", "10", "20", "30", "50")]
check("s5b_bp7_range", f2(min(bp7s)) == "50.47" and f2(max(bp7s)) == "50.77", (min(bp7s), max(bp7s)))
check("s5b_bp5_range", f2(min(bp5s)) == "-40.74" and f2(max(bp5s)) == "-39.54", (min(bp5s), max(bp5s)))

L.append("")
L.append("## S5C 2024年分母口径敏感性（sum_cls 对官方 TOTAL）")
L.append("")
L.append("### S5C1 全国层TOTAL逐类对照")
L.append("")
L.append("| 类别 | D_GE4 sum_cls分母/% | D_GE4 TOTAL分母/% | D_GE4 差/百分点 | FAT sum_cls分母/% | FAT TOTAL分母/% | FAT 差/百分点 |")
L.append("|---|---:|---:|---:|---:|---:|---:|")
den = DATA["sensitivity"]["denominator"]
for bp in BP_ORDER:
    a = den["D_GE4"]["TOTAL"]["sum_cls_medians_pp"][bp]
    b = den["D_GE4"]["TOTAL"]["total_medians_pp"][bp]
    c = den["FAT"]["TOTAL"]["sum_cls_medians_pp"][bp]
    d = den["FAT"]["TOTAL"]["total_medians_pp"][bp]
    L.append(f"| {BP_COLS[bp]} | {f2(a)} | {f2(b)} | {f2(a - b)} | {f2(c)} | {f2(d)} | {f2(c - d)} |")
L.append("")
L.append("### S5C2 各域最大绝对差（D_GE4与FAT，TOTAL、A、C、F、G、H）")
L.append("")
L.append("| 严重度 | 行业 | n | 样本完整度中位/% | 8类最大绝对差/百分点 | BP5 sum_cls/% | BP5 TOTAL/% |")
L.append("|---|---|---:|---:|---:|---:|---:|")
max_diff_all = 0.0
for sev in SEV_ORDER:
    for nace in ADEQ:
        blk = den[sev][nace]
        md = max(abs(blk["sum_cls_medians_pp"][bp] - blk["total_medians_pp"][bp]) for bp in BP_ORDER)
        max_diff_all = max(max_diff_all, md)
        L.append(f"| {sev} | {nace} | {blk['n']} | {pct(blk['completeness_of_sample_median'])} | {f2(md)} | {f2(blk['sum_cls_medians_pp']['BP5'])} | {f2(blk['total_medians_pp']['BP5'])} |")
L.append("")
L.append("注：差值为 sum_cls 分母中位份额减 TOTAL 分母中位份额。2024年主样本 D_GE4 为27国，FAT 为14国。")

check("s5c_maxdiff_2_27", f2(max_diff_all) == "2.27", max_diff_all)
check("s5c_dg_bp5_total_40_17", f2(den["D_GE4"]["TOTAL"]["total_medians_pp"]["BP5"]) == "40.17")

L.append("")
L.append("## S5D EU27_2020 官方汇总参照")
L.append("")
L.append("### S5D1 全国层TOTAL")
L.append("")
L.append("| 年份 | 严重度 | TOTAL | sum_cls | 完整度/% | 旗标格数 | BP1头部 | BP2颈部 | BP3背部 | BP4躯干内脏 | BP5上肢 | BP6下肢 | BP7全身多处 | OTH其他部位 |")
L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
eu = DATA["sensitivity"]["eu27_reference"]
for yr in ("2014", "2024"):
    for sev in SEV_ORDER:
        e = eu[yr][sev]["TOTAL"]
        L.append("| " + " | ".join([
            yr, sev, num(e["total"]), num(e["sum_cls"]), pct(e["completeness"]), str(e["flag_cells"]),
        ] + [f2(e["shares_pp"][bp]) for bp in BP_ORDER]) + " |")
L.append("")
L.append("### S5D2 EU27_2020 各行业")
L.append("")
L.append("| 年份 | 严重度 | NACE | TOTAL | sum_cls | 完整度/% | 旗标格数 | BP1 | BP2 | BP3 | BP4 | BP5 | BP6 | BP7 | OTH |")
L.append("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for yr in ("2014", "2024"):
    for sev in SEV_ORDER:
        for nace in NACE_ORDER:
            e = eu[yr][sev].get(nace)
            if e is None:
                continue
            if e.get("shares_pp") is None:
                L.append("| " + " | ".join([
                    yr, sev, nace, num(e["total"]), num(e["sum_cls"]), pct(e.get("completeness")),
                    str(e["flag_cells"]),
                ] + ["—"] * len(BP_ORDER)) + " |")
                continue
            L.append("| " + " | ".join([
                yr, sev, nace, num(e["total"]), num(e["sum_cls"]), pct(e["completeness"]),
                str(e["flag_cells"]),
            ] + [f2(e["shares_pp"][bp]) for bp in BP_ORDER]) + " |")
L.append("")
L.append("注：EU27_2020 为 Eurostat 官方汇总代码的报告国聚合，并非本文主样本国家中位数，且2024年FAT完整度仅0.7336，只作参照，不当作欧盟整体构成。")

check("s5d_eu27_dg_comp", f"{eu['2024']['D_GE4']['TOTAL']['completeness']:.4f}" == "0.9728")
check("s5d_eu27_dg_bp5", f2(eu['2024']['D_GE4']['TOTAL']['shares_pp']['BP5']) == "40.75")
check("s5d_eu27_dg_bp6", f2(eu['2024']['D_GE4']['TOTAL']['shares_pp']['BP6']) == "30.80")
check("s5d_eu27_fat_comp", f"{eu['2024']['FAT']['TOTAL']['completeness']:.4f}" == "0.7336")
check("s5d_eu27_fat_bp7", f2(eu['2024']['FAT']['TOTAL']['shares_pp']['BP7']) == "43.97")

L.append("")
L.append("## S5E 2014年旗标国纳入敏感性")
L.append("")
L.append("| 严重度 | 行业 | 口径 | n | 新增国家 | BP1头部 | BP2颈部 | BP3背部 | BP4躯干内脏 | BP5上肢 | BP6下肢 | BP7全身多处 | OTH其他部位 |")
L.append("|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|")
fi = DATA["sensitivity"]["flag_inclusion_2014"]
for sev in SEV_ORDER:
    for nace in ADEQ:
        b = fi[sev][nace]
        for mode, n_nm, key in (("剔除旗标国", "n_excl", "excl_medians_pp"),
                                ("纳入旗标国", "n_incl", "incl_medians_pp")):
            added = join_list(b["added_countries"]) if mode == "纳入旗标国" else "无"
            L.append("| " + " | ".join([
                sev, nace, mode, str(b[n_nm]), added,
            ] + [f2(b[key][bp]) for bp in BP_ORDER]) + " |")
L.append("")
L.append("注：2014年旗标国为 BE、EL、FR、NL、NO 五国，其中进入完整度不低于0.90口径并纳入分析的国家见新增国家栏。")
check("s5e_2014_dg_bp5", f2(fi["D_GE4"]["TOTAL"]["excl_medians_pp"]["BP5"]) == "42.75"
      and f2(fi["D_GE4"]["TOTAL"]["incl_medians_pp"]["BP5"]) == "42.71")
check("s5e_2014_fat_bp7", f2(fi["FAT"]["TOTAL"]["excl_medians_pp"]["BP7"]) == "42.65"
      and f2(fi["FAT"]["TOTAL"]["incl_medians_pp"]["BP7"]) == "41.67")

L.append("")
L.append("## S5F 行业FAT计数门槛与按计数直接筛选")
L.append("")
L.append("### S5F1 各行业在不同FAT计数门槛下的可算国家数、配对数与计数分布")
L.append("")
L.append("| NACE | 行业 | 门槛0起n_fat | 门槛0起n_pairs | 门槛10起n_fat | 门槛10起n_pairs | 门槛20起n_fat | 门槛20起n_pairs | 门槛0起计数≥10国家数 | 门槛0起计数≥20国家数 |")
L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
sft = DATA["sensitivity"]["section_fat_count_thresholds"]
for nace in NACE_ORDER:
    b0 = sft["0"][nace]
    b10 = sft["10"][nace]
    b20 = sft["20"][nace]
    L.append(f"| {nace} | {NACE_ZH[nace]} | {b0['n_fat']} | {b0['n_pairs']} | {b10['n_fat']} | {b10['n_pairs']} | {b20['n_fat']} | {b20['n_pairs']} | {b0['n_sec_fat_ge10']} | {b0['n_sec_fat_ge20']} |")

L.append("")
L.append("### S5F2 全国层与计数充足行业在FAT计数门槛0、10、20起下的FAT中位与配对中位")
L.append("")
L.append("| 门槛 | 行业 | n_fat | n_pairs | FAT中位计数 | FAT BP7 | FAT BP1 | 配对 BP7 | 配对 BP5 | 配对 BP1 | 配对 BP4 |")
L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for thr in ("0", "10", "20"):
    for nace in ADEQ:
        b = sft[thr][nace]
        L.append(f"| {thr} | {nace} | {b['n_fat']} | {b['n_pairs']} | {f2(b['section_fat_median'])} | {f2(b['fat_medians_pp']['BP7'])} | {f2(b['fat_medians_pp']['BP1'])} | {f2(b['paired_medians_pp']['BP7'])} | {f2(b['paired_medians_pp']['BP5'])} | {f2(b['paired_medians_pp']['BP1'])} | {f2(b['paired_medians_pp']['BP4'])} |")
L.append("")
L.append("注：按行业FAT计数不低于10起直接筛选后，A剩7国、C剩7国、F剩9国、G剩6国、H剩8国，I与P为0国，与门槛10起下的n_fat与门槛0起下的n_sec_fat_ge10一致。")
for n, v in (("A", 7), ("C", 7), ("F", 9), ("G", 6), ("H", 8), ("I", 0), ("P", 0)):
    check(f"s5f_ge10_{n}", sft["10"][n]["n_fat"] == v, sft["10"][n]["n_fat"])
    check(f"s5f_ge10_b_{n}", sft["0"][n]["n_sec_fat_ge10"] == v, sft["0"][n]["n_sec_fat_ge10"])
for n in NACE_ORDER:
    check(f"s5f_npair_le_nfat_{n}", sft["0"][n]["n_pairs"] <= sft["0"][n]["n_fat"])

L.append("")
L.append("## S5G 合并大类敏感性（A至F货物生产组与G至S服务组）")
L.append("")
L.append("| 年份 | 严重度 | 合并组 | 包含行业 | n | 可报告 | BP1头部 | BP2颈部 | BP3背部 | BP4躯干内脏 | BP5上肢 | BP6下肢 | BP7全身多处 | OTH其他部位 |")
L.append("|---|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|")
bg = DATA["sensitivity"]["broad_groups"]
for yr in ("2014", "2024"):
    for sev in SEV_ORDER:
        for gk, gl in (("goods_A_F", "货物生产组（A至F）"), ("services_G_S", "服务组（G至S）")):
            b = bg[yr][sev][gk]
            L.append("| " + " | ".join([
                yr, sev, gl, "、".join(b["sections"]), str(b["n"]),
                "是" if b["reportable"] else "否",
            ] + [f2(b["medians_pp"][bp]) for bp in BP_ORDER]) + " |")
L.append("")
L.append("注：合并组中位数按国家计算，单位为百分数。2024年FAT合并组的国家数不足以报告，只列数值供参考。")
b24g = bg["2024"]["D_GE4"]["goods_A_F"]
b24s = bg["2024"]["D_GE4"]["services_G_S"]
check("s5g_24_goods", b24g["n"] == 27 and f2(b24g["medians_pp"]["BP5"]) == "46.93"
      and f2(b24g["medians_pp"]["BP6"]) == "29.20")
check("s5g_24_services", b24s["n"] == 25 and f2(b24s["medians_pp"]["BP5"]) == "35.96"
      and f2(b24s["medians_pp"]["BP6"]) == "34.45")
check("s5g_24_fat_unreportable", bg["2024"]["FAT"]["goods_A_F"]["n"] == 5
      and bg["2024"]["FAT"]["services_G_S"]["n"] == 1
      and not bg["2024"]["FAT"]["goods_A_F"]["reportable"]
      and not bg["2024"]["FAT"]["services_G_S"]["reportable"])

s5_path = SUPP / "补充表S5_敏感性_完整度门槛_FAT计数门槛_分母_EU27_旗标国_合并大类.md"
s5_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ================= S6 =================
L = []
L.append("# 补充表S6 年度描述序列与旗标（2014年至2024年）")
L.append("")
L.append("**Supplementary Table S6** Annual descriptive series and status flags, 2014 to 2024")
L.append("")
L.append("> 数据源：阶段2 `results_stage2.json` 的 `annual_series` 与 `flags`。年度样本按完整度不低于 0.90 且无旗标筛选，FAT 另加国家层 FAT 总数不低于 20 起。年度国家集合逐年变化，且 2020 年出现大面积 b 旗标，年度间数值只作描述，不作趋势解释。")
L.append("")
L.append("## S6A 年度样本数与旗标")
L.append("")
L.append("| 年份 | D_GE4主样本国家数 | FAT主样本国家数 | 当年带旗标国家数 | 全表旗标格数 | 全表旗标类型 |")
L.append("|---|---:|---:|---:|---:|---|")
tot_flags = 0
for yr in YEARS:
    a = DATA["annual_series"][yr]
    fl = DATA["flags"][yr]
    types = "、".join(f"{k}={v}" for k, v in fl["by_type"].items()) or "无"
    L.append(f"| {yr} | {a['D_GE4']['n']} | {a['FAT']['n']} | {fl['n_geos']} | {fl['total']} | {types} |")
    check(f"s6a_n_{yr}", a["D_GE4"]["n"] == len(a["D_GE4"]["countries"]))
    check(f"s6a_nfat_{yr}", a["FAT"]["n"] == len(a["FAT"]["countries"]))
    check(f"s6a_flagcons_{yr}", a["D_GE4"]["n_flagged_countries"] == fl["n_geos"]
          and a["FAT"]["n_flagged_countries"] == fl["n_geos"])
    tot_flags += fl["total"]
check("s6a_total_flags_15958", tot_flags == 15958, tot_flags)
L.append("")
L.append("注：2014至2024年全表旗标格数合计 15,958 格，均为 b 型，分布于 2014、2017、2019、2020、2022 与 2023 年，其中 2020 年 28 国 12,320 格。")
L.append("")
L.append("## S6B 年度全表旗标汇总与带旗标国家名单")
L.append("")
L.append("| 年份 | 旗标格数 | 旗标类型 | 带旗标国家数 | 带旗标国家名单 |")
L.append("|---|---:|---|---:|---|")
for yr in YEARS:
    fl = DATA["flags"][yr]
    types = "、".join(f"{k}={v}" for k, v in fl["by_type"].items()) or "无"
    L.append(f"| {yr} | {fl['total']} | {types} | {fl['n_geos']} | {join_list(fl['geos'])} |")

for sev, tag in (("D_GE4", "S6C"), ("FAT", "S6D")):
    L.append("")
    L.append(f"## {tag} 年度主样本8类伤害部位中位份额（{sev}，%）")
    L.append("")
    L.append("| 类别 | " + " | ".join(YEARS) + " |")
    L.append("|---|" + "---:|" * len(YEARS))
    for bp in BP_ORDER:
        vals = []
        for yr in YEARS:
            v = DATA["annual_series"][yr][sev]["medians_pp"].get(bp)
            check(f"s6_{sev}_{yr}_{bp}", v is not None)
            vals.append(f2(v))
        L.append(f"| {BP_COLS[bp]} | " + " | ".join(vals) + " |")

L.append("")
L.append("注：年度主样本国家数见S6A，各年国家集合不同。2020年主样本仅1国，该年中位份额只作记录，不与其它年份比较。")
check("s6_2024_dg_bp5", f2(DATA["annual_series"]["2024"]["D_GE4"]["medians_pp"]["BP5"]) == "41.15")
check("s6_2024_fat_bp7", f2(DATA["annual_series"]["2024"]["FAT"]["medians_pp"]["BP7"]) == "53.16")
check("s6_2014_dg_bp5", f2(DATA["annual_series"]["2014"]["D_GE4"]["medians_pp"]["BP5"]) == "42.75")
check("s6_2014_fat_bp7", f2(DATA["annual_series"]["2014"]["FAT"]["medians_pp"]["BP7"]) == "42.65")

s6_path = SUPP / "补充表S6_年度描述序列与旗标_2014_2024.md"
s6_path.write_text("\n".join(L) + "\n", encoding="utf-8")

# ================= S7 STROBE 副本 =================
s7_path = SUPP / "补充表S7_STROBE报告清单.md"
shutil.copyfile(STROBE2, s7_path)
check("s7_strobe_identical", sha256(STROBE2) == sha256(s7_path))
check("s7_strobe_exists", STROBE2.exists())

# ================= 补充图 S1 =================
for src_name, dst_name in (
    ("FigureS1_sensitivity.png", "补充图S1_完整度与FAT计数门槛敏感性.png"),
    ("FigureS1_sensitivity.tif", "补充图S1_完整度与FAT计数门槛敏感性.tif"),
    ("FigureS1_source.csv", "补充图S1_source.csv"),
):
    sp = FIG / src_name
    dp = SUPP / dst_name
    check(f"supp_fig_src_exists_{src_name}", sp.exists())
    shutil.copyfile(sp, dp)
    check(f"supp_fig_copy_{dst_name}", sha256(sp) == sha256(dp))

fig_note = """# 补充图S1 图注

**补充图S1** 完整度与FAT计数门槛敏感性。Panel A 为2024年完整度门槛0.80至0.95与全部valid下D_GE4上肢与下肢、FAT全身多处的全国层中位份额。Panel B 为2024年FAT计数门槛0至50起下全国层配对中位差（全身多处、上肢与头部）与配对数。

**Supplementary Figure S1** Sensitivity to completeness threshold and FAT count threshold in 2024. Panel A shows national-level median shares of upper limbs and lower limbs in D_GE4 and whole body and multiple sites in FAT under completeness thresholds 0.80 to 0.95 and all valid. Panel B shows national-level paired median differences (whole body and multiple sites, upper limbs and head) and the number of pairs under FAT count thresholds 0 to 50.

数据来源：`results_stage2.json` 的 `sensitivity.completeness_thresholds` 与 `sensitivity.fat_count_thresholds`。源数据文件：`补充图S1_source.csv`（与 `figures/FigureS1_source.csv` 逐字节一致）。PNG 与 TIF 均为 600 dpi，宽 15.82 cm，高 8.35 cm，图内文字 7.5 pt 宋体。
"""
(SUPP / "补充图注.md").write_text(fig_note, encoding="utf-8")

# ================= 补充材料清单 =================
manifest = """# 补充材料清单 · round-013 候选 3 中文投稿稿 v2（拟投《安全与环境工程》）

> 生成日期：2026-12-26 ｜ 对应正文稿：`Manuscript_zh_v2_安全与环境工程.md` 的补充材料列表 ｜ 生成脚本：`_src/round013_injury_industry/stage3/build_supplementary_zh_v1.py` ｜ 数据来源：阶段2 `results_stage2.json` 与 `injury_industry_panel.csv`

| 编号 | 文件 | 内容 | 数据来源 |
|---|---|---|---|
| 补充表S1 | `补充表S1_样本流_国家名单与各国完整度_2014_2024.md` | 2014与2024年全国层样本流、完整度门槛与主样本与配对与旗标国家名单、31国×2年×2严重度完整度明细 | `injury_industry_panel.csv`、`results_stage2.json` 的 `sample_flow`、`paired_fat_minus_ge4`、`flags` |
| 补充表S2 | `补充表S2_2024年21个行业样本覆盖与FAT计数中位.md` | 2024年21个行业与全国层的D_GE4与FAT主样本国家数、FAT计数中位与分位、配对数与行业类别 | `sample_flow`、`fat_section_count_dist`、`paired_fat_minus_ge4` |
| 补充表S3 | `补充表S3_2014年与2024年全国层及计数充足行业FAT构成.md` | 2014与2024年全国层与A、C、F、G、H五行业FAT构成中位份额、FAT中位计数与全国层四分位 | `composition`、`fat_section_count_dist` |
| 补充表S4 | `补充表S4_全部行业配对差与2014年对照.md` | 2024与2014年全部22个NACE×8类配对差与检验、全国层不同配对口径对照、符号检验与置换检验 | `paired_fat_minus_ge4` |
| 补充表S5 | `补充表S5_敏感性_完整度门槛_FAT计数门槛_分母_EU27_旗标国_合并大类.md` | 2024年完整度门槛与FAT计数门槛敏感性、分母口径对照、EU27_2020参照、2014年旗标国纳入、行业FAT计数门槛与合并大类 | `sensitivity` |
| 补充表S6 | `补充表S6_年度描述序列与旗标_2014_2024.md` | 2014至2024年年度样本数与旗标、带旗标国家名单、两严重度8类年度中位份额 | `annual_series`、`flags` |
| 补充表S7 | `补充表S7_STROBE报告清单.md` | STROBE报告清单中文版全文，与 `STROBE_checklist_zh_v2.md` 逐字节一致 | 阶段3 `STROBE_checklist_zh_v2.md` |
| 补充图S1 | `补充图S1_完整度与FAT计数门槛敏感性.png` 与 `补充图S1_完整度与FAT计数门槛敏感性.tif` | 2024年完整度门槛与FAT计数门槛敏感性两面板图，600 dpi | `figures/FigureS1_source.csv` |
| 图注 | `补充图注.md` | 补充图S1的中英文对照图注 | `figures/figure_sources.json` |
| 源数据 | `补充图S1_source.csv` | 补充图S1源数据，与 `figures/FigureS1_source.csv` 逐字节一致 | `figures/FigureS1_source.csv` |

说明：

1. 补充表S1至S6为Markdown文件，补充表S7为STROBE清单副本，源数据为CSV文件，供排版与投稿系统提交使用。
2. 补充图S1按《安全与环境工程》投稿版式与 600 dpi 归档，图件内容与源数据未改。
3. 生成与校验未改 `Manuscript_zh_v2_安全与环境工程.md`、`STROBE_checklist_zh_v2.md`、`figures/` 目录、阶段1与阶段2任何文件、公开仓库、在投稿件、投稿台账与投稿锁。
"""
(SUPP / "补充材料清单.md").write_text(manifest, encoding="utf-8")

# 文件哈希记录
hashes = {}
for p in sorted(SUPP.iterdir()):
    if p.is_file():
        hashes[p.name] = {"bytes": p.stat().st_size, "sha256": sha256(p)}

expected_files = {
    "补充表S1_样本流_国家名单与各国完整度_2014_2024.md",
    "补充表S2_2024年21个行业样本覆盖与FAT计数中位.md",
    "补充表S3_2014年与2024年全国层及计数充足行业FAT构成.md",
    "补充表S4_全部行业配对差与2014年对照.md",
    "补充表S5_敏感性_完整度门槛_FAT计数门槛_分母_EU27_旗标国_合并大类.md",
    "补充表S6_年度描述序列与旗标_2014_2024.md",
    "补充表S7_STROBE报告清单.md",
    "补充图S1_完整度与FAT计数门槛敏感性.png",
    "补充图S1_完整度与FAT计数门槛敏感性.tif",
    "补充图S1_source.csv",
    "补充图注.md",
    "补充材料清单.md",
}
check("supp_files_12", set(hashes.keys()) == expected_files,
      sorted(set(hashes.keys()) ^ expected_files))

res = {
    "checks": checks,
    "fails": fails,
    "n_checks": len(checks),
    "n_fails": len(fails),
    "files": hashes,
}
(SRC / "build_supplementary_zh_v1_check.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"checks={len(checks)} fails={len(fails)}")
for f in fails:
    print("FAIL:", f)
for name, meta in hashes.items():
    print(f"{name}\t{meta['bytes']}\t{meta['sha256'][:16]}")
sys.exit(1 if fails else 0)
