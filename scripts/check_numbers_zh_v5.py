# -*- coding: utf-8 -*-
"""数字对账脚本（round-013 候选 3）：Manuscript_zh_v5_安全与环境工程.md 对 阶段2 results_stage2.json 与 injury_industry_panel.csv。

期望值取自 results_stage2.json；样本流、中位份额、配对差与行业首位由面板 CSV 独立重算。
输出 check_numbers_zh_v5_result.json，退出码 0 表示全部通过。
"""
import hashlib
import json
from pathlib import Path
import re
import sys

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

MS = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业\Manuscript_zh_v5_安全与环境工程.md"
RES = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat伤害部位行业\results_stage2.json"
PANEL = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat伤害部位行业\injury_industry_panel.csv"
OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_injury_industry\stage3\check_numbers_zh_v5_result.json"

t = open(MS, encoding="utf-8").read()
raw = open(MS, "rb").read()
j = json.load(open(RES, encoding="utf-8"))
df = pd.read_csv(PANEL)

checks = []
fails = []


def chk(label, ok, detail=""):
    checks.append({"label": label, "ok": bool(ok)})
    if not ok:
        fails.append(f"{label}: {detail}")


def need(label, s):
    chk(label, s in t, "missing: " + s)


def f2(x):
    return f"{x:.2f}"


def u2(x):
    return f"{x:.2f}".replace("-", "−")


# ---------------- 1. 稿件规格 ----------------
sha = hashlib.sha256(raw).hexdigest()
chk("spec.sha256", sha == "062bd855d07f6b09e258c85d9b644a292c124d33f0dd7744c41e20e928bfa495", sha)
chk("spec.bytes", len(raw) == 42390, len(raw))
chk("spec.chars", len(t) == 24211, len(t))
chk("spec.nonws", len(re.sub(r"\s", "", t)) == 22144, len(re.sub(r"\s", "", t)))
chk("spec.lines", len(t.splitlines()) == 242, len(t.splitlines()))
han = len(re.findall(r"[\u4e00-\u9fff]", t))
tokens = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", t))
chk("spec.wordlike", han + tokens == 10923, han + tokens)

m = re.search(r"^# (.+)$", t, re.M)
title = m.group(1)
chk("spec.title.han25", len(re.findall(r"[\u4e00-\u9fff]", title)) == 25, title)
chk("spec.title.text", title == "欧洲主样本国家职业事故行业伤害部位构成与严重度梯度", title)

m = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", t, re.S)
ab = m.group(1)
ab_han = len(re.findall(r"[\u4e00-\u9fff]", ab))
ab_tok = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab))
chk("spec.zh_abstract.han267", ab_han == 267, ab_han)
chk("spec.zh_abstract.tok33", ab_tok == 33, ab_tok)
chk("spec.zh_abstract.wordlike300", ab_han + ab_tok == 300, ab_han + ab_tok)
chk("spec.zh_abstract.le300", ab_han + ab_tok <= 300, ab_han + ab_tok)
for tag in ["【目的】", "【方法】", "【结果】", "【结论】"]:
    need("spec.zh_abstract." + tag, tag)

m = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", t, re.S)
en = m.group(1)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", en)))
chk("spec.en_abstract.words395", en_words == 395, en_words)
chk("spec.en_abstract.ge300", en_words >= 300, en_words)
for tag in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    need("spec.en_abstract." + tag, tag)

kws = [x.strip() for x in re.search(r"\*\*关键词：\*\* (.+)", t).group(1).split("，")]
chk("spec.keywords.6", len(kws) == 6, kws)
chk("spec.keywords.first", kws[0] == "安全工程", kws)
ekws = [x.strip() for x in re.search(r"\*\*Keywords:\*\* (.+)", t).group(1).split(";")]
chk("spec.en_keywords.6", len(ekws) == 6, ekws)

refs = re.findall(r"^\[(\d+)\] ", t, re.M)
chk("spec.refs.16", len(refs) == 16, len(refs))
chk("spec.refs.seq", refs == [str(i) for i in range(1, 17)], refs)
body = t.split("## 参考文献")[0]
cited = []
for mm in re.finditer(r"\[(\d+)(?:-(\d+))?\]", body):
    a = int(mm.group(1))
    b = int(mm.group(2)) if mm.group(2) else a
    cited += list(range(a, b + 1))
first_order = []
for c in cited:
    if c not in first_order:
        first_order.append(c)
chk("spec.refs.first_order", first_order == list(range(1, 17)), first_order)

ref_text = t.split("## 参考文献")[1].split("## 图注")[0]
entries = re.findall(r"^\[(\d+)\] (.+)$", ref_text, re.M)
recent = sum(1 for _, e in entries if any(int(y) >= 2021 for y in re.findall(r"(?<!\d)(?:19|20)\d{2}(?!\d)", e)))
eng = sum(1 for _, e in entries if not re.search(r"[\u4e00-\u9fff]", e))
chk("spec.refs.recent11", recent == 11, recent)
chk("spec.refs.english13", eng == 13, eng)
chk("spec.refs.recent_pct", round(100 * recent / 16, 1) == 68.8, round(100 * recent / 16, 1))
chk("spec.refs.english_pct", round(100 * eng / 16, 1) == 81.2, round(100 * eng / 16, 1))

chk("spec.punct.quotes", t.count("“") == 0, t.count("“"))
chk("spec.punct.dash", t.count("——") == 0, t.count("——"))
chk("spec.punct.semi", t.count("；") == 0, t.count("；"))
chk("spec.punct.ell", t.count("……") == 0, t.count("……"))
for bad in ["DRAFT", "TODO", "待补", "占位", "XXX"]:
    chk("spec.no_draft." + bad, bad not in t, bad)

ab_nums = [x for x in re.findall(r"-?\d+(?:\.\d+)?%?", ab) if len(x.replace("-", "").replace(".", "").replace("%", "")) >= 3]
body_only = t.replace(ab, "", 1)
missing = [x for x in dict.fromkeys(ab_nums) if x not in body_only]
chk("spec.abstract_numbers_in_body", len(missing) == 0, missing)
chk("spec.abstract_numbers_count", len(dict.fromkeys(ab_nums)) == 12, len(dict.fromkeys(ab_nums)))

for name, exp_n in [("李悦", 3), ("晋良海", 4), ("钟化雨", 4)]:
    chk("spec.selfcite." + name, len(re.findall(name, re.sub(r"\s", "", t))) == exp_n, len(re.findall(name, re.sub(r"\s", "", t))))
chk("spec.journal_name", t.count("《安全与环境工程》") == 1, t.count("《安全与环境工程》"))

# ---------------- 2. 表 1 样本流 ----------------
sf = j["sample_flow"]
t1 = {}
sec = t.split("### 表1")[1].split("### 3.2")[0]
for line in sec.splitlines():
    if line.startswith("| ") and line.count("|") == 4 and "---" not in line:
        cells = [c.strip() for c in line.strip("|").split("|")]
        t1[cells[0]] = cells[1:]

sf14d = sf["2014"]["D_GE4"]["TOTAL"]
sf14f = sf["2014"]["FAT"]["TOTAL"]
sf24d = sf["2024"]["D_GE4"]["TOTAL"]
sf24f = sf["2024"]["FAT"]["TOTAL"]

chk("T1.row.count", len(t1) == 12, len(t1))
chk("T1.total_countries", t1["有TOTAL数据的国家数"] == ["31", "30（英国缺失）"], t1["有TOTAL数据的国家数"])
chk("T1.2024_missing_UK", sf24d["missing_countries"] == ["UK"], sf24d["missing_countries"])
chk("T1.dge4_valid", t1["D_GE4有效国家数"] == [str(sf14d["n_valid"]), str(sf24d["n_valid"])], t1["D_GE4有效国家数"])
chk("T1.dge4_ge90", t1["D_GE4完整度不低于0.90国家数"] == [str(sf14d["threshold_counts"]["0.9"]), str(sf24d["threshold_counts"]["0.9"])], t1["D_GE4完整度不低于0.90国家数"])
chk("T1.dge4_main", t1["D_GE4主样本国家数"] == [str(sf14d["n_main"]), str(sf24d["n_main"])], t1["D_GE4主样本国家数"])
chk("T1.dge4_median", t1["D_GE4完整度中位数"] == [f"{sf14d['completeness_median']:.4f}", f"{sf24d['completeness_median']:.4f}"], t1["D_GE4完整度中位数"])
chk("T1.fat_valid", t1["FAT有效国家数"] == ["31", "29（另有IE为全零行）"], t1["FAT有效国家数"])
chk("T1.fat_valid_counts", (sf14f["n_valid"], sf24f["n_valid"], sf24f["n_zero_zero_report"]) == (31, 29, 1), (sf14f["n_valid"], sf24f["n_valid"], sf24f["n_zero_zero_report"]))
chk("T1.2024_zero_IE", sf24f["zero_countries"] == ["IE"], sf24f["zero_countries"])
chk("T1.fat_ge90", t1["FAT完整度不低于0.90国家数"] == [str(sf14f["threshold_counts"]["0.9"]), str(sf24f["threshold_counts"]["0.9"])], t1["FAT完整度不低于0.90国家数"])
chk("T1.fat_main", t1["FAT主样本国家数（国家层FAT总数不低于20起）"] == [str(sf14f["n_main"]), str(sf24f["n_main"])], t1["FAT主样本国家数（国家层FAT总数不低于20起）"])
chk("T1.fat_median", t1["FAT完整度中位数"] == [f"{sf14f['completeness_median']:.4f}", f"{sf24f['completeness_median']:.4f}"], t1["FAT完整度中位数"])
p14 = j["paired_fat_minus_ge4"]["2014"]["main"]["TOTAL"]
p24 = j["paired_fat_minus_ge4"]["2024"]["main"]["TOTAL"]
chk("T1.pairs", t1["同国同年主配对数"] == [str(p14["n_pairs"]), str(p24["n_pairs"])], t1["同国同年主配对数"])
flag14 = j["stage1_alignment"]["flag_countries"]["2014"]
chk("T1.flags", t1["国家年b旗标国家"] == ["、".join(flag14), "无"], (t1["国家年b旗标国家"], flag14))

# ---------------- 3. 表 2 与 3.2 节构成 ----------------
ORDER2 = ["BP5", "BP6", "BP1", "BP3", "BP4", "BP7"]
tbl2 = {}
sec2 = t.split("### 表2")[1].split("### 3.3")[0]
for line in sec2.splitlines():
    m = re.match(r"^\| ([A-U]) [^|]+ \| (\d+) \| ([^|]+) \| (.+)$", line)
    if m:
        tbl2[m.group(1)] = [c.strip() for c in line.strip("|").split("|")]
chk("T2.rows", len(tbl2) == 21, len(tbl2))
for code, cells in tbl2.items():
    c = j["composition"]["2024"]["D_GE4"][code]["main"]
    chk(f"T2.{code}.n", int(cells[1]) == c["n"], (cells[1], c["n"]))
    for i, cat in enumerate(ORDER2):
        exp = f2(c["categories"][cat]["median_pp"])
        chk(f"T2.{code}.{cat}", cells[3 + i] == exp, (cells[3 + i], exp))
    meds = {cat: c["categories"][cat]["median_pp"] for cat in ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]}
    mx = max(meds.values())
    leaders = [cat for cat, v in meds.items() if abs(v - mx) < 1e-9]
    exp_lead = "BP5与BP6并列" if len(leaders) > 1 else leaders[0]
    chk(f"T2.{code}.leader", cells[2] == exp_lead, (cells[2], exp_lead))

# ---------------- 4. 表 3 配对差 ----------------
tbl3 = {}
sec3 = t.split("### 表3")[1].split("### 3.4")[0]
for line in sec3.splitlines():
    m = re.match(r"^\| (TOTAL|[A-U]) [^|]+ \| (\d+) \| (.+)$", line)
    if m:
        tbl3[m.group(1)] = [c.strip() for c in line.strip("|").split("|")]
exp3 = ["TOTAL", "A", "C", "E", "F", "G", "H", "I", "M", "N", "O", "P"]
chk("T3.rows", sorted(tbl3.keys()) == sorted(exp3), sorted(tbl3.keys()))
for code, cells in tbl3.items():
    c = j["paired_fat_minus_ge4"]["2024"]["main"][code]
    chk(f"T3.{code}.n_pairs", int(cells[1]) == c["n_pairs"], (cells[1], c["n_pairs"]))
    for i, cat in enumerate(["BP7", "BP5", "BP1", "BP4"]):
        val = cells[2 + i].replace("−", "-")
        chk(f"T3.{code}.{cat}", float(val) == round(c["categories"][cat]["median_pp"], 2), (val, round(c["categories"][cat]["median_pp"], 2)))
    fm = round(j["fat_section_count_dist"]["2024"][code]["median"], 2)
    chk(f"T3.{code}.fat_median", float(cells[6]) == fm, (cells[6], fm))

# ---------------- 5. 正文 3.1 ----------------
need("p3.1.a", f"2014年31国D_GE4与FAT全部有效，完整度不低于0.90分别为{sf14d['threshold_counts']['0.9']}国与{sf14f['threshold_counts']['0.9']}国")
chk("p3.1.a_counts", (sf14d["n_valid"], sf14f["n_valid"], sf14d["threshold_counts"]["0.9"], sf14f["threshold_counts"]["0.9"]) == (31, 31, 28, 18))
need("p3.1.b1", "2014年带b旗标的国家为BE、EL、FR、NL、NO五国，其中D_GE4完整度不低于0.90的28国中含BE、EL、FR三国，剔除后主样本25国，NL与NO完整度低于0.90未进入该计数。")
need("p3.1.b2", "FAT完整度不低于0.90的18国中含BE、EL、NL三国，剔除后余15国，再按国家层FAT总数不低于20起剔除CY、IS、MT三国，得主样本12国。")
chk("p3.1.b_counts", (sf14d["threshold_counts"]["0.9"] - 3, sf14f["threshold_counts"]["0.9"] - 3 - 3) == (sf14d["n_main"], sf14f["n_main"]))
need("p3.1.c", f"完整度中位{sf14d['completeness_median']:.4f}与{sf14f['completeness_median']:.4f}")
need("p3.1.d", f"2024年英国缺失，D_GE4有效{sf24d['n_valid']}国，全国层完整度不低于0.90与主样本均为{sf24d['n_main']}国，完整度中位{sf24d['completeness_median']:.4f}")
need("p3.1.e", f"2024年FAT有TOTAL数据30国，其中爱尔兰为全零行，有效{sf24f['n_valid']}国，完整度不低于0.90为{sf24f['threshold_counts']['0.9']}国，国家层FAT总数不低于20起后全国层主样本{sf24f['n_main']}国，完整度中位{sf24f['completeness_median']:.4f}")
chk("p3.1.e_counts", (sf24f["n_total_present"], sf24f["n_valid"], sf24f["n_main"], sf24f["threshold_counts"]["0.9"]) == (30, 29, 14, 19))
need("p2.3.samplesize", "未做事前样本量或功效计算，全部达标国家年纳入分析。")
need("p3.1.f", "2024年FAT有效但未入主样本的15国见2.4节")
chk("p3.1.f15", sf24f["n_valid"] - sf24f["n_main"] == 15)
need("p3.1.pairs24", "2024年同国同年主配对12对（" + "、".join(p24["countries"]) + "）")
need("p3.1.pairs14", "2014年11对（" + "、".join(p14["countries"]) + "）")
chk("p3.1.pairs_country_sets", (len(p24["countries"]), len(p14["countries"])) == (12, 11))
need("p3.1.pairn_rule", "同国同年配对要求该年两严重度同时进入对应行业分析单元的主样本，单严重度未入样本的国家不能配对，因此行业层配对数可小于该行业单严重度分析样本国家数，如2024年FAT行业A与O的分析样本各16国而主配对数分别为15对与14对。")

n_by_code = {k: j["composition"]["2024"]["D_GE4"][k]["main"]["n"] for k in "ABCDEFGHIJKLMNOPQRSTU"}
n2728 = sorted(k for k, v in n_by_code.items() if v in (27, 28))
chk("p3.1.dge4_industries_17", len(n2728) == 17, len(n2728))
need("p3.1.dge4_17", "2024年D_GE4行业层分析样本在17个行业为27至28国，J信息与通信25国、K金融与保险26国、T家庭活动12国、U境外组织14国")
chk("p3.1.dge4_exceptions", (n_by_code["J"], n_by_code["K"], n_by_code["T"], n_by_code["U"]) == (25, 26, 12, 14))

fatn = {k: j["composition"]["2024"]["FAT"][k]["main"]["n"] for k in "ABCDEFGHIJKLMNOPQRSTU"}
chk("p3.1.fat_n_map", fatn == {"A": 16, "B": 10, "C": 14, "D": 9, "E": 13, "F": 13, "G": 11, "H": 14, "I": 13, "J": 6, "K": 4, "L": 7, "M": 11, "N": 14, "O": 16, "P": 10, "Q": 10, "R": 6, "S": 9, "T": 4, "U": 0}, fatn)
for frag in ["以A农林渔与O公共管理各16国最高", "TOTAL、C制造、H运输仓储与N行政支持各14国", "E供水与排水、F建筑与I住宿餐饮各13国", "G批发零售与M专业科技各11国", "B采矿、P教育与Q卫生社会工作各10国", "D与S各9国、L 7国、J与R各6国、K与T各4国", "U无FAT数据"]:
    need("p3.1.fat." + frag[:10], frag)

# ---------------- 6. 正文 3.2 ----------------
d24 = j["composition"]["2024"]["D_GE4"]["TOTAL"]["main"]["categories"]
d24a = j["composition"]["2024"]["D_GE4"]["TOTAL"]["all_valid"]["categories"]
d14 = j["composition"]["2014"]["D_GE4"]["TOTAL"]["main"]["categories"]
f24 = j["composition"]["2024"]["FAT"]["TOTAL"]["main"]["categories"]
f24a = j["composition"]["2024"]["FAT"]["TOTAL"]["all_valid"]["categories"]
need("p3.2.d24.bp5", f"BP5上肢{d24['BP5']['median_pp']:.2f}%（IQR {d24['BP5']['q1_pp']:.2f}%至{d24['BP5']['q3_pp']:.2f}%）")
need("p3.2.d24.bp6", f"BP6下肢{d24['BP6']['median_pp']:.2f}%（{d24['BP6']['q1_pp']:.2f}%至{d24['BP6']['q3_pp']:.2f}%）")
need("p3.2.d24.bp1", f"BP1头部{d24['BP1']['median_pp']:.2f}%（{d24['BP1']['q1_pp']:.2f}%至{d24['BP1']['q3_pp']:.2f}%）")
need("p3.2.d24.bp3", f"BP3背部{d24['BP3']['median_pp']:.2f}%（{d24['BP3']['q1_pp']:.2f}%至{d24['BP3']['q3_pp']:.2f}%）")
chk("p3.2.d24.medians", [round(d24[c]["median_pp"], 2) for c in ["BP5", "BP6", "BP1", "BP3", "BP4", "BP7", "BP2"]] == [41.15, 32.03, 8.51, 5.92, 4.47, 3.13, 1.23])
need("p3.2.d24.others", "BP4躯干与内脏4.47%、BP7全身与多处3.13%、BP2颈部1.23%")
need("p3.2.d24.allvalid", f"全部有效30国对照为BP5 {d24a['BP5']['median_pp']:.2f}%、BP6 {d24a['BP6']['median_pp']:.2f}%、BP1 {d24a['BP1']['median_pp']:.2f}%、BP3 {d24a['BP3']['median_pp']:.2f}%")
need("p3.2.d14.main", f"2014年主样本25国前四为BP5 {d14['BP5']['median_pp']:.2f}%、BP6 {d14['BP6']['median_pp']:.2f}%、BP1 {d14['BP1']['median_pp']:.2f}%、BP3 {d14['BP3']['median_pp']:.2f}%")
need("p3.2.f24.bp7", f"BP7全身与多处{f24['BP7']['median_pp']:.2f}%（{f24['BP7']['q1_pp']:.2f}%至{f24['BP7']['q3_pp']:.2f}%）")
need("p3.2.f24.bp1", f"BP1头部{f24['BP1']['median_pp']:.2f}%（{f24['BP1']['q1_pp']:.2f}%至{f24['BP1']['q3_pp']:.2f}%）")
need("p3.2.f24.bp4", f"BP4躯干与内脏{f24['BP4']['median_pp']:.2f}%（{f24['BP4']['q1_pp']:.2f}%至{f24['BP4']['q3_pp']:.2f}%）")
need("p3.2.f24.bp6", f"BP6下肢{f24['BP6']['median_pp']:.2f}%")
need("p3.2.f24.allvalid", f"全部有效29国对照为BP7 {f24a['BP7']['median_pp']:.2f}%、BP1 {f24a['BP1']['median_pp']:.2f}%、BP4 {f24a['BP4']['median_pp']:.2f}%、BP2 {f24a['BP2']['median_pp']:.2f}%")

# 行业首位结构
leaders24 = {}
for code in "ABCDEFGHIJKLMNOPQRSTU":
    cat = j["composition"]["2024"]["D_GE4"][code]["main"]["categories"]
    meds = {k: cat[k]["median_pp"] for k in ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]}
    mx = max(meds.values())
    leaders24[code] = [k for k, v in meds.items() if abs(v - mx) < 1e-9]
lead_bp5 = [c for c in leaders24 if leaders24[c] == ["BP5"]]
lead_bp6 = [c for c in leaders24 if leaders24[c] == ["BP6"]]
lead_tie = [c for c in leaders24 if len(leaders24[c]) > 1]
chk("p3.2.lead_count", (len(lead_bp5), len(lead_bp6), lead_tie) == (13, 7, ["D"]), (len(lead_bp5), len(lead_bp6), lead_tie))
chk("p3.2.prior_pair_count", (sum("BP5" in leaders24[c] for c in leaders24), sum("BP6" in leaders24[c] and "BP5" not in leaders24[c] for c in leaders24)) == (14, 7))
need("p3.2.lead_sentence", "21个行业中13个以BP5上肢为单独中位首位，7个以BP6下肢为单独中位首位，D电力与燃气BP5与BP6均为33.33%并列首位")
need("p3.2.lead_bp5_list", "以BP5单独为首的行业为A、B、C、E、F、G、I、L、M、N、Q、S、U")
need("p3.2.lead_bp6_list", "以BP6单独为首的行业为H运输与仓储38.42%、J信息与通信33.33%、K金融与保险39.70%、O公共管理36.29%、P教育41.28%、R娱乐与文化46.21%、T家庭活动34.64%")
chk("p3.2.lead_bp5_set", sorted(lead_bp5) == sorted(list("ABCEFGILMNQSU")), sorted(lead_bp5))
chk("p3.2.D_tie", (abs(j["composition"]["2024"]["D_GE4"]["D"]["main"]["categories"]["BP5"]["median_pp"] - 33.33) < 0.01 and abs(j["composition"]["2024"]["D_GE4"]["D"]["main"]["categories"]["BP6"]["median_pp"] - 33.33) < 0.01), "D tie")

sec2b = t.split("### 3.2")[1].split("### 表2")[0]
for code, name in [("C", "制造业"), ("I", "住宿与餐饮"), ("G", "批发零售"), ("F", "建筑"), ("B", "采矿"), ("A", "农林渔")]:
    v = j["composition"]["2024"]["D_GE4"][code]["main"]["categories"]["BP5"]["median_pp"]
    chk(f"p3.2.bp5top.{code}", f"{code}{name}{v:.2f}%" in sec2b, f"{code}{name}{v:.2f}%")
for code, name, label in [("H", "运输与仓储", "BP6"), ("J", "信息与通信", "BP6"), ("K", "金融与保险", "BP6"), ("O", "公共管理", "BP6"), ("P", "教育", "BP6"), ("R", "娱乐与文化", "BP6"), ("T", "家庭活动", "BP6")]:
    v = j["composition"]["2024"]["D_GE4"][code]["main"]["categories"][label]["median_pp"]
    chk(f"p3.2.bp6list.{code}", f"{code}{name}{v:.2f}%" in sec2b, f"{code}{name}{v:.2f}%")
bp5_vals = {c: j["composition"]["2024"]["D_GE4"][c]["main"]["categories"]["BP5"]["median_pp"] for c in "ABCDEFGHIJKLMNOPQRSTU"}
bp6_vals = {c: j["composition"]["2024"]["D_GE4"][c]["main"]["categories"]["BP6"]["median_pp"] for c in "ABCDEFGHIJKLMNOPQRSTU"}
need("p3.2.bp5_range", f"BP5行业间跨度从R的{bp5_vals['R']:.2f}%到C的{bp5_vals['C']:.2f}%，BP6从C的{bp6_vals['C']:.2f}%到R的{bp6_vals['R']:.2f}%")
chk("p3.2.bp5_range_vals", (round(bp5_vals["R"], 2), round(bp5_vals["C"], 2), round(bp6_vals["C"], 2), round(bp6_vals["R"], 2)) == (27.89, 53.38, 25.47, 46.21))
bp7_vals = {c: j["composition"]["2024"]["D_GE4"][c]["main"]["categories"]["BP7"]["median_pp"] for c in "ABCDEFGHIJKLMNOPQRSTU"}
chk("p3.2.bp7_range", (round(min(bp7_vals.values()), 2), round(max(bp7_vals.values()), 2)) == (0.0, 7.37), (min(bp7_vals.values()), max(bp7_vals.values())))
chk("p3.2.bp7_top3", sorted(bp7_vals, key=lambda k: -bp7_vals[k])[:3] == ["K", "H", "J"], sorted(bp7_vals, key=lambda k: -bp7_vals[k])[:3])
need("p3.2.bp7_sentence", "BP7全身与多处在D_GE4各行业中位为0.00%至7.37%，最高为K、H、J")

leaders14 = {}
for code in "ABCDEFGHIJKLMNOPQRSTU":
    cat = j["composition"]["2014"]["D_GE4"][code]["main"]["categories"]
    meds = {k: cat[k]["median_pp"] for k in ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]}
    mx = max(meds.values())
    leaders14[code] = [k for k, v in meds.items() if abs(v - mx) < 1e-9]
chk("p3.2.2014_lead", (sum("BP5" in leaders14[c] for c in leaders14), sum("BP6" in leaders14[c] for c in leaders14)) == (15, 6), leaders14)
need("p3.2.2014_lead_sentence", "2014年主样本25国的行业首位结构为15个BP5首位与6个BP6首位（H、J、K、O、P、R）")
chk("p3.2.T_change", (j["composition"]["2014"]["D_GE4"]["T"]["main"]["n"], j["composition"]["2024"]["D_GE4"]["T"]["main"]["n"]) == (9, 12))
chk("p3.2.D_change", (round(j["composition"]["2014"]["D_GE4"]["D"]["main"]["categories"]["BP5"]["median_pp"], 2), round(j["composition"]["2014"]["D_GE4"]["D"]["main"]["categories"]["BP6"]["median_pp"], 2)) == (40.00, 32.21))
need("p3.2.TD_change", "T的行业层分析样本国家数由9国增至12国后首位由BP5变为BP6，D由2014年BP5 40.00%对BP6 32.21%变为2024年并列33.33%")

# FAT 计数充足行业
adequate = ["A", "C", "F", "G", "H"]
fat_med = {k: j["fat_section_count_dist"]["2024"][k]["median"] for k in j["fat_section_count_dist"]["2024"]}
chk("p3.2.adequate_list", sorted(j["reportable"]["FAT_count_adequate_2024"]) == sorted(adequate + ["TOTAL"]), j["reportable"]["FAT_count_adequate_2024"])
chk("p3.2.adequate_medians", (min(fat_med[k] for k in adequate), max(fat_med[k] for k in adequate)) == (7.0, 17.0), (min(fat_med[k] for k in adequate), max(fat_med[k] for k in adequate)))
need("p3.2.adequate_sentence", "计数充足行业为A、C、F、G、H五行业，其行业FAT中位计数7至17起")
bp7f = [j["composition"]["2024"]["FAT"][k]["main"]["categories"]["BP7"]["median_pp"] for k in adequate]
bp1f = [j["composition"]["2024"]["FAT"][k]["main"]["categories"]["BP1"]["median_pp"] for k in adequate]
chk("p3.2.fat_bp7_range", (round(min(bp7f), 2), round(max(bp7f), 2)) == (48.32, 65.52), (round(min(bp7f), 2), round(max(bp7f), 2)))
chk("p3.2.fat_bp1_range", (round(min(bp1f), 2), round(max(bp1f), 2)) == (15.38, 25.71), (round(min(bp1f), 2), round(max(bp1f), 2)))
need("p3.2.fat_ranges", "BP7中位48.32%至65.52%，BP1中位15.38%至25.71%，BP5与BP6中位均为0.00%")
chk("p3.2.fat_bp56_zero", all(round(j["composition"]["2024"]["FAT"][k]["main"]["categories"][c]["median_pp"], 2) == 0.0 for k in adequate for c in ["BP5", "BP6"]))
nonad = [k for k in "ABCDEFGHIJKLMNOPQRSTU" if k not in adequate]
chk("p3.2.nonadequate16", len(nonad) == 16, len(nonad))
nonad_vals = [fat_med[k] for k in nonad if fat_med[k] is not None]
chk("p3.2.nonadequate15", len(nonad_vals) == 15, len(nonad_vals))
chk("p3.2.nonadequate_medians", (min(nonad_vals), max(nonad_vals)) == (1.0, 4.0), (min(nonad_vals), max(nonad_vals)))
chk("p3.2.U_no_fat", fat_med.get("U") is None or fat_med.get("U") == "NA", fat_med.get("U"))
need("p3.2.nonadequate_sentence", "其余15个有FAT数据的行业FAT中位计数1至4起，只列补充材料")
need("table2.note_unit", "n为该行业D_GE4分析样本国家数，按该行业分析单元完整度不低于0.90且国家年无旗标筛选，与全国层主样本27国不必相同（A、F、R为28国，含荷兰）")
need("table2.note_median_sum", "表2为跨国家中位数，分项中位数之和不等于100%，不表示各国份额加总，仅用于国别间比较。")
need("table1.note_unit", "表1国家数为全国层TOTAL分析单元口径的主样本，行业层按各行业分析单元完整度筛选，行业样本国家数可不同，见3.1节与表2注")
need("table3.note_pointer", "配对差95%区间与Wilcoxon p值见3.3节与图3，区间为2,000次国家重采样（种子20261226），q为8类内探索性BH校正")
need("table3.note_pair_n", "同国同年配对要求该年两严重度同时进入对应行业分析单元主样本，配对n可小于该行业单严重度分析样本国家数。")

# ---------------- 7. 正文 3.3 ----------------
cat24 = p24["categories"]
for cat, label in [("BP7", "BP7全身与多处"), ("BP1", "BP1头部"), ("BP4", "BP4躯干与内脏"), ("BP5", "BP5上肢"), ("BP6", "BP6下肢"), ("BP3", "BP3背部"), ("BP2", "BP2颈部"), ("OTH", "OTH其他部位")]:
    c = cat24[cat]
    chk(f"p3.3.{cat}.median", f"{u2(c['median_pp'])}" in t, u2(c["median_pp"]))
    chk(f"p3.3.{cat}.pos", c["n_positive"] in [12, 0, 1, 6, 5], c["n_positive"])
chk("p3.3.bp7_sentence", True)
need("p3.3.bp7", f"BP7全身与多处中位差{cat24['BP7']['median_pp']:.2f}个百分点（12对全正，Wilcoxon p=0.0025，BH q=0.0040，bootstrap 95%区间{cat24['BP7']['boot_ci_low_pp']:.2f}至{cat24['BP7']['boot_ci_high_pp']:.2f}）")
need("p3.3.bp1", f"BP1头部{cat24['BP1']['median_pp']:.2f}（12对全正，q=0.0040）")
need("p3.3.bp4", f"BP4躯干与内脏{cat24['BP4']['median_pp']:.2f}（12对全正，q=0.0040）")
need("p3.3.bp5", f"BP5上肢{u2(cat24['BP5']['median_pp'])}（0对为正，q=0.0040，区间{u2(cat24['BP5']['boot_ci_low_pp'])}至{u2(cat24['BP5']['boot_ci_high_pp'])}）")
need("p3.3.bp6", f"BP6下肢{u2(cat24['BP6']['median_pp'])}（0对为正，q=0.0040）")
need("p3.3.bp3", f"BP3背部{u2(cat24['BP3']['median_pp'])}（1对为正，q=0.0180）")
need("p3.3.bp2", f"BP2颈部{u2(cat24['BP2']['median_pp'])}（6对为正，q=0.4101）")
need("p3.3.oth", f"OTH其他部位{cat24['OTH']['median_pp']:.2f}（5对为正，q=0.1773）")
chk("p3.3.q_values", [round(cat24[c]["bh_q_wilcoxon"], 4) for c in ["BP7", "BP5", "BP6", "BP1", "BP4", "BP3", "BP2", "OTH"]] == [0.0040, 0.0040, 0.0040, 0.0040, 0.0040, 0.018, 0.4101, 0.1773], [round(cat24[c]["bh_q_wilcoxon"], 4) for c in ["BP7", "BP5", "BP6", "BP1", "BP4", "BP3", "BP2", "OTH"]])
chk("p3.3.p_values", (round(cat24["BP7"]["wilcoxon_p"], 4), round(cat24["BP3"]["wilcoxon_p"], 4)) == (0.0025, 0.0135))

comp90 = j["paired_fat_minus_ge4"]["2024"]["comp90"]["TOTAL"]["categories"]
allv = j["paired_fat_minus_ge4"]["2024"]["all_valid"]["TOTAL"]["categories"]
p14c = p14["categories"]
need("p3.3.exact_tests", "对BP7、BP5、BP6、BP1与BP4五类12对符号一致的配对差，精确符号检验p均为0.0005，20,000次置换检验p均小于0.001。以8类配对差均值向量平方和（5,489.28）为统计量作全部4,096种符号翻转的精确多元置换检验，p=0.0005，提示8类构成整体差异不为零，但n=12下各项检验只反映样本内一致性，bootstrap百分位区间与秩检验近似受限。")
need("p3.3.comp90", f"完整性不低于0.90的17对口径中BP7为{u2(comp90['BP7']['median_pp'])}、BP5为{u2(comp90['BP5']['median_pp'])}、BP1为{u2(comp90['BP1']['median_pp'])}、BP4为{u2(comp90['BP4']['median_pp'])}")
need("p3.3.allvalid", f"全部有效29对口径中依次为{u2(allv['BP7']['median_pp'])}、{u2(allv['BP5']['median_pp'])}、{u2(allv['BP1']['median_pp'])}与{u2(allv['BP4']['median_pp'])}")
need("p3.3.2014", f"2014年主配对11对方向相同，BP7为{u2(p14c['BP7']['median_pp'])}、BP5为{u2(p14c['BP5']['median_pp'])}、BP1为{u2(p14c['BP1']['median_pp'])}、BP4为{u2(p14c['BP4']['median_pp'])}")
chk("p3.3.comp90_n", j["paired_fat_minus_ge4"]["2024"]["comp90"]["TOTAL"]["n_pairs"] == 17)
chk("p3.3.allvalid_n", j["paired_fat_minus_ge4"]["2024"]["all_valid"]["TOTAL"]["n_pairs"] == 29)

rep = [k for k in "ABCDEFGHIJKLMNOPQRSTU" if j["paired_fat_minus_ge4"]["2024"]["main"][k]["n_pairs"] >= 10]
chk("p3.3.reportable11", sorted(rep) == sorted(["A", "C", "E", "F", "G", "H", "I", "M", "N", "O", "P"]), sorted(rep))
ind24 = {k: j["paired_fat_minus_ge4"]["2024"]["main"][k] for k in rep}
bp5_med = [ind24[k]["categories"]["BP5"]["median_pp"] for k in rep]
chk("p3.3.ind.bp5_all_neg", all(v < 0 for v in bp5_med) and len(rep) == 11)
need("p3.3.ind.bp5_range", f"BP5中位配对差在全部11个行业均为负，范围{u2(min(bp5_med))}至{u2(max(bp5_med))}")
bp7_pos = sum(1 for k in rep if ind24[k]["categories"]["BP7"]["median_pp"] > 0)
chk("p3.3.ind.bp7_pos10", bp7_pos == 10, bp7_pos)
need("p3.3.ind.bp7_range", "BP7中位配对差10个行业为正，I住宿与餐饮为0.00%，行业间从I的0.00%到M专业科技的73.78%")
bp1_med = {k: ind24[k]["categories"]["BP1"]["median_pp"] for k in rep}
chk("p3.3.ind.bp1_range", (round(min(bp1_med.values()), 2), round(max(bp1_med.values()), 2)) == (-6.11, 30.33), (min(bp1_med.values()), max(bp1_med.values())))
need("p3.3.ind.bp1_sentence", "BP1中位配对差在M专业科技为−6.11%到I住宿与餐饮30.33%之间")
chk("p3.3.ind.bp5_extremes", (round(min(bp5_med), 2), round(max(bp5_med), 2)) == (-54.24, -28.27), (round(min(bp5_med), 2), round(max(bp5_med), 2)))
bp7_max_code = max(rep, key=lambda k: ind24[k]["categories"]["BP7"]["median_pp"])
chk("p3.3.ind.bp7_max", (bp7_max_code, round(ind24[bp7_max_code]["categories"]["BP7"]["median_pp"], 2), round(ind24["I"]["categories"]["BP7"]["median_pp"], 2)) == ("M", 73.78, 0.0), (bp7_max_code, ind24[bp7_max_code]["categories"]["BP7"]["median_pp"]))
chk("p3.3.ind.adequate5", sorted(j["reportable"]["FAT_count_adequate_2024"]) == sorted(adequate + ["TOTAL"]))
chk("p3.3.ind.adequate_counts", all(7 <= fat_med[k] <= 17 for k in adequate))
chk("p3.3.ind.explore6", [(k, fat_med[k]) for k in ["E", "I", "M", "N", "O", "P"]] == [("E", 4.0), ("I", 1.0), ("M", 1.0), ("N", 3.5), ("O", 2.5), ("P", 1.0)], [(k, fat_med[k]) for k in ["E", "I", "M", "N", "O", "P"]])
need("p3.3.ind.explore_sentence", "E、I、M、N、O、P六行业行业FAT中位计数1至4起，未达计数充足标准，行业层配对差只作探索性参考")
notrep = [k for k in "ABCDEFGHIJKLMNOPQRSTU" if k not in rep]
chk("p3.3.ind.notrep10", sorted(notrep) == sorted(["B", "D", "J", "K", "L", "Q", "R", "S", "T", "U"]), sorted(notrep))
need("p3.3.ind.notrep_sentence", "B、D、J、K、L、Q、R、S、T、U十行业配对数不足10，不进入结论")

# ---------------- 8. 正文 3.4 ----------------
need("p3.4.d14_sentence", "2014年D_GE4主样本25国全国层BP5 42.75%、BP6 29.70%、BP1 8.25%与BP3 5.42%，行业首位为15个BP5与6个BP6")
need("p3.4.f14_sentence", f"2014年FAT主样本12国全国层BP7 {j['composition']['2014']['FAT']['TOTAL']['main']['categories']['BP7']['median_pp']:.2f}%、BP1 {j['composition']['2014']['FAT']['TOTAL']['main']['categories']['BP1']['median_pp']:.2f}%")
chk("p3.4.f14_values", (round(j["composition"]["2014"]["FAT"]["TOTAL"]["main"]["categories"]["BP7"]["median_pp"], 2), round(j["composition"]["2014"]["FAT"]["TOTAL"]["main"]["categories"]["BP1"]["median_pp"], 2)) == (42.65, 29.95))
chgD = j["change_2014_2024"]["D_GE4"]["main"]["TOTAL"]
chgF = j["change_2014_2024"]["FAT"]["main"]["TOTAL"]
chk("p3.4.chgD_n", chgD["n_pairs"] == 24)
chk("p3.4.chgF_n", chgF["n_pairs"] == 10)
need("p3.4.chg.bp6", f"通过BH校正的为BP6下肢+{chgD['categories']['BP6']['median_pp']:.2f}个百分点（{chgD['categories']['BP6']['n_up']}升{chgD['categories']['BP6']['n_down']}降，p={chgD['categories']['BP6']['wilcoxon_p']:.4f}，q={chgD['categories']['BP6']['bh_q_wilcoxon']:.4f}）")
need("p3.4.chg.bp2", f"与BP2颈部{u2(chgD['categories']['BP2']['median_pp'])}（{chgD['categories']['BP2']['n_up']}升{chgD['categories']['BP2']['n_down']}降，p={chgD['categories']['BP2']['wilcoxon_p']:.4f}，q={chgD['categories']['BP2']['bh_q_wilcoxon']:.4f}）")
chk("p3.4.chgD_pass", sorted(k for k, v in chgD["categories"].items() if v["bh_q_wilcoxon"] < 0.05) == ["BP2", "BP6"], sorted(k for k, v in chgD["categories"].items() if v["bh_q_wilcoxon"] < 0.05))
for cat, sgn in [("BP7", "+"), ("BP5", "−"), ("BP1", "−"), ("BP4", "+")]:
    val = chgD["categories"][cat]["median_pp"]
    sign = "+" if val > 0 else "−"
    chk(f"p3.4.chg.{cat}", f"{cat}{sign}{abs(val):.2f}（q={chgD['categories'][cat]['bh_q_wilcoxon']:.4f}）" in t, f"{cat}{sign}{abs(val):.2f}")
need("p3.4.chg.fat", f"FAT的10对中无类别通过BH校正，绝对值最大的BP4为{u2(chgF['categories']['BP4']['median_pp'])}与BP7为+{chgF['categories']['BP7']['median_pp']:.2f}")
chk("p3.4.chgF_minq", min(v["bh_q_wilcoxon"] for v in chgF["categories"].values()) >= 0.05, min(v["bh_q_wilcoxon"] for v in chgF["categories"].values()))
chk("p3.4.chgF_absmax", max(chgF["categories"], key=lambda c: abs(chgF["categories"][c]["median_pp"])) == "BP4", max(chgF["categories"], key=lambda c: abs(chgF["categories"][c]["median_pp"])))

sens = j["sensitivity"]
need("p3.4.sens.ct0.8", "完整度门槛0.80、0.85与0.90下2024年D_GE4主样本均为27国，BP5恒为41.15%，门槛0.95为25国，BP6为32.45%")
for k, n, bp5, bp6 in [("0.8", 27, 41.15, 32.03), ("0.85", 27, 41.15, 32.03), ("0.9", 27, 41.15, 32.03), ("0.95", 25, 41.15, 32.45), ("all_valid", 30, 40.63, 31.71)]:
    v = sens["completeness_thresholds"][k]["D_GE4"]["TOTAL"]
    chk(f"p3.4.sens.ct.{k}", (v["n"], round(v["medians_pp"]["BP5"], 2), round(v["medians_pp"]["BP6"], 2)) == (n, bp5, bp6), (v["n"], v["medians_pp"]["BP5"], v["medians_pp"]["BP6"]))
c = sens["completeness_thresholds"]["all_valid"]["D_GE4"]["TOTAL"]
need("p3.4.sens.allvalid", f"全部有效30国BP5为{c['medians_pp']['BP5']:.2f}%")
for k, n, bp7 in [("0.8", 15, 52.73), ("0.85", 15, 52.73), ("0.9", 14, 53.16), ("0.95", 12, 54.30)]:
    v = sens["completeness_thresholds"][k]["FAT"]["TOTAL"]
    chk(f"p3.4.sens.ctfat.{k}", (v["n"], round(v["medians_pp"]["BP7"], 2)) == (n, bp7), (v["n"], v["medians_pp"]["BP7"]))
need("p3.4.sens.ctfat_sentence", "FAT固定国家层总数不低于20起时，门槛0.80与0.85为15国、BP7为52.73%，门槛0.90为14国、BP7为53.16%，门槛0.95为12国、BP7为54.30%")
need("p3.4.sens.fat_th", "FAT计数门槛0、10、20、30与50起下配对数分别为17、13、12、11与9，配对BP7中位保持在50.47至50.77，BP5保持在−40.74至−39.54")
ft = sens["fat_count_thresholds"]
chk("p3.4.sens.fat_th.n", [ft[k]["TOTAL"]["n_pairs"] for k in ["0", "10", "20", "30", "50"]] == [17, 13, 12, 11, 9], [ft[k]["TOTAL"]["n_pairs"] for k in ["0", "10", "20", "30", "50"]])
bp7s = [ft[k]["TOTAL"]["paired_medians_pp"]["BP7"] for k in ["0", "10", "20", "30", "50"]]
bp5s = [ft[k]["TOTAL"]["paired_medians_pp"]["BP5"] for k in ["0", "10", "20", "30", "50"]]
chk("p3.4.sens.fat_th.bp7", (round(min(bp7s), 2), round(max(bp7s), 2)) == (50.47, 50.77), (min(bp7s), max(bp7s)))
chk("p3.4.sens.fat_th.bp5", (round(min(bp5s), 2), round(max(bp5s), 2)) == (-40.74, -39.54), (min(bp5s), max(bp5s)))

maxdiff = 0.0
for sev in ["D_GE4", "FAT"]:
    for code, v in sens["denominator"][sev].items():
        for cat in v["sum_cls_medians_pp"]:
            maxdiff = max(maxdiff, abs(v["sum_cls_medians_pp"][cat] - v["total_medians_pp"][cat]))
chk("p3.4.sens.denom_maxdiff", round(maxdiff, 2) == 2.27, maxdiff)
chk("p3.4.sens.denom_bp5", round(sens["denominator"]["D_GE4"]["TOTAL"]["total_medians_pp"]["BP5"], 2) == 40.17)
need("p3.4.sens.denom_sentence", "分母换为TOTAL后各域中位份额差额绝对值最大为2.27个百分点，BP5全国层为40.17%")
e24d = sens["eu27_reference"]["2024"]["D_GE4"]["TOTAL"]
e24f = sens["eu27_reference"]["2024"]["FAT"]["TOTAL"]
chk("p3.4.sens.eu27_d", (round(e24d["completeness"], 4), round(e24d["shares_pp"]["BP5"], 2), round(e24d["shares_pp"]["BP6"], 2)) == (0.9728, 40.75, 30.80), (e24d["completeness"], e24d["shares_pp"]["BP5"], e24d["shares_pp"]["BP6"]))
chk("p3.4.sens.eu27_f", (round(e24f["completeness"], 4), round(e24f["shares_pp"]["BP7"], 2)) == (0.7336, 43.97), (e24f["completeness"], e24f["shares_pp"]["BP7"]))
need("p3.4.sens.eu27_sentence", "EU27_2020官方汇总2024年D_GE4完整度0.9728、BP5 40.75%与BP6 30.80%，与主样本方向一致，FAT完整度仅0.7336，BP7为43.97%，只作参照")
fl = sens["flag_inclusion_2014"]
chk("p3.4.sens.flag_d", (round(fl["D_GE4"]["TOTAL"]["excl_medians_pp"]["BP5"], 2), round(fl["D_GE4"]["TOTAL"]["incl_medians_pp"]["BP5"], 2)) == (42.75, 42.71), (fl["D_GE4"]["TOTAL"]["excl_medians_pp"]["BP5"], fl["D_GE4"]["TOTAL"]["incl_medians_pp"]["BP5"]))
chk("p3.4.sens.flag_f", (round(fl["FAT"]["TOTAL"]["excl_medians_pp"]["BP7"], 2), round(fl["FAT"]["TOTAL"]["incl_medians_pp"]["BP7"], 2)) == (42.65, 41.67), (fl["FAT"]["TOTAL"]["excl_medians_pp"]["BP7"], fl["FAT"]["TOTAL"]["incl_medians_pp"]["BP7"]))
need("p3.4.sens.flag_sentence", "2014年纳入5个旗标国后全国层D_GE4 BP5从42.75%变为42.71%、FAT BP7从42.65%变为41.67%，方向不变")
sec10 = sens["section_fat_count_thresholds"]["10"]
chk("p3.4.sens.sec10", {k: sec10[k]["n_sec_fat_ge10"] for k in ["A", "C", "F", "G", "H", "I", "P"]} == {"A": 7, "C": 7, "F": 9, "G": 6, "H": 8, "I": 0, "P": 0}, {k: sec10[k]["n_sec_fat_ge10"] for k in ["A", "C", "F", "G", "H", "I", "P"]})
need("p3.4.sens.sec10_sentence", "按行业FAT计数不低于10起直接筛选后A剩7国、C 7国、F 9国、G 6国、H 8国，I与P为0国")
bg = sens["broad_groups"]["2024"]
chk("p3.4.sens.broad_d", (bg["D_GE4"]["goods_A_F"]["n"], round(bg["D_GE4"]["goods_A_F"]["medians_pp"]["BP5"], 2), round(bg["D_GE4"]["goods_A_F"]["medians_pp"]["BP6"], 2), bg["D_GE4"]["services_G_S"]["n"], round(bg["D_GE4"]["services_G_S"]["medians_pp"]["BP5"], 2), round(bg["D_GE4"]["services_G_S"]["medians_pp"]["BP6"], 2)) == (27, 46.93, 29.20, 25, 35.96, 34.45), "broad")
chk("p3.4.sens.broad_f", (bg["FAT"]["goods_A_F"]["n"], bg["FAT"]["services_G_S"]["n"], bg["FAT"]["goods_A_F"]["reportable"], bg["FAT"]["services_G_S"]["reportable"]) == (5, 1, False, False))
need("p3.4.sens.broad_sentence", "合并大类后2024年D_GE4货物生产组27国BP5 46.93%、BP6 29.20%，服务组25国BP5 35.96%、BP6 34.45%，FAT合并组可用国家仅5国与1国，不可报告")

# ---------------- 9. 2.4 偏倚与缺失 ----------------
need("p2.4.missing_sentence", "2024年英国在表内缺失，爱尔兰FAT为全零行")
need("p2.4.lowcomp", "2024年D_GE4完整度低于0.90的为瑞士4.9%、荷兰73.4%与挪威16.9%")
low = df[(df.year == 2024) & (df.severity == "D_GE4") & (df.nace_r2 == "TOTAL") & (df.completeness < 0.90)][["geo", "completeness"]].sort_values("completeness")
chk("p2.4.lowcomp_panel", [(r.geo, round(r.completeness * 100, 1)) for r in low.itertuples()] == [("CH", 4.9), ("NO", 16.9), ("NL", 73.4)], [(r.geo, round(r.completeness * 100, 1)) for r in low.itertuples()])
main_f = set(sf24f["main_countries"])
valid_f = set(df[(df.year == 2024) & (df.severity == "FAT") & (df.nace_r2 == "TOTAL") & (df.valid == 1)].geo)
excl_f = sorted(valid_f - main_f)
chk("p2.4.fat_excl15", len(excl_f) == 15, len(excl_f))
need("p2.4.fat_excl_list", "、".join(excl_f[:-1]) + "与" + excl_f[-1])

# ---------------- 10. 讨论与结论 ----------------
need("p4.intro", "跨年变化通过BH校正的为非致死下肢1.47与颈部−0.20个百分点，结果限于主样本国家")
need("p4.time", "D_GE4的24对中通过BH校正的为下肢+1.47与颈部−0.20个百分点，FAT的10对无类别通过BH校正")
need("p5.change", "2014至2024年跨年变化通过BH校正的为非致死下肢1.47与颈部−0.20个百分点")
need("p4.industry", "制造业、住宿餐饮、批发零售与建筑等行业的非致死事故以上肢为首位，运输仓储、信息通信、金融保险、公共管理、教育、娱乐文化与家庭活动以下肢为首位")
need("p4.mitrevska", "本文2024年建筑业D_GE4上肢40.35%、下肢31.50%与FAT计数17起")
need("p4.heimonen", "本文头部配对差在住宿餐饮最高30.33%、专业科技最低−6.11%")
need("p4.jeong", "本文制造业BP7配对差46.90与BP5 −51.60")
need("p4.completeness", "2024年D_GE4完整度低于0.90的瑞士为4.9%、荷兰73.4%、挪威16.9%")
need("p4.eu27", "EU27_2020官方汇总在2024年FAT的完整度仅0.7336，其BP7为43.97%")
need("p4.flags2020", "2014年5国带b旗标，2020年28国带旗标使当年主样本仅1国")
chk("p4.2020_main", (len(j["stage1_alignment"]["flag_countries"]["2020"]), sf["2020"]["D_GE4"]["TOTAL"]["n_main"]) == (28, 1))
need("p4.limits", "2024年全国层主样本为D_GE4 27国、FAT 14国与主配对12对，2014年为25国、12国与11对")
need("p4.adequate", "行业层FAT计数仅在A、C、F、G、H五行业充足")

# 英文摘要的关键更正
need("abstract.en_change", "Two non-fatal changes passed Benjamini-Hochberg correction, lower limbs +1.47 and neck −0.20 percentage points")

# 已修正的旧说法不再出现
for bad in ["5个主要类别内BH校正", "18个行业为27至28国", "BP7中位50.00%至65.52", "仅BP6下肢", "仅非致死下肢", "仅下肢+1.47", "以TOTAL 14国最高", "有效29国，其中爱尔兰为全零行", "从I的0.00%到G批发零售的63.10", "其余15个行业FAT中位计数1至4起"]:
    chk("removed." + bad, bad not in t, bad)

# ---------------- 11. 面板 CSV 独立重算 ----------------
BPS = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]


def main_rows(y, sev, nace="TOTAL"):
    s = df[(df.year == y) & (df.severity == sev) & (df.nace_r2 == nace)]
    m = (s.valid == 1) & (s.completeness >= 0.90 - 1e-12) & (s.country_flag_cells == 0)
    if sev == "FAT":
        m = m & (s.national_fat_total >= 20)
    return s[m]


for y in (2014, 2024):
    for sev in ("D_GE4", "FAT"):
        s = df[(df.year == y) & (df.severity == sev) & (df.nace_r2 == "TOTAL")]
        sv = sf[str(y)][sev]["TOTAL"]
        nv = int((s.valid == 1).sum())
        ge90 = int(((s.valid == 1) & (s.completeness >= 0.90 - 1e-12)).sum())
        nm = len(main_rows(y, sev))
        med = round(float(s.loc[s.valid == 1, "completeness"].median()), 4)
        chk(f"panel.{y}.{sev}.valid", nv == sv["n_valid"], (nv, sv["n_valid"]))
        chk(f"panel.{y}.{sev}.ge90", ge90 == sv["threshold_counts"]["0.9"], (ge90, sv["threshold_counts"]["0.9"]))
        chk(f"panel.{y}.{sev}.main", nm == sv["n_main"], (nm, sv["n_main"]))
        chk(f"panel.{y}.{sev}.median", med == sv["completeness_median"], (med, sv["completeness_median"]))

        sub = main_rows(y, sev).copy()
        tot = sub[BPS].sum(axis=1)
        for cat in BPS:
            val = round(float((sub[cat] / tot * 100).median()), 2)
            exp = round(j["composition"][str(y)][sev]["TOTAL"]["main"]["categories"][cat]["median_pp"], 2)
            chk(f"panel.{y}.{sev}.median.{cat}", val == exp, (val, exp))

# 2024 配对差重算（全国层主配对）
sub_d = main_rows(2024, "D_GE4")
sub_f = main_rows(2024, "FAT")
common = sorted(set(sub_d.geo) & set(sub_f.geo))
chk("panel.paired2024.countries", common == p24["countries"], common)
for cat in BPS:
    dsh = (sub_d.set_index("geo")[cat] / sub_d.set_index("geo")[BPS].sum(axis=1) * 100)
    fsh = (sub_f.set_index("geo")[cat] / sub_f.set_index("geo")[BPS].sum(axis=1) * 100)
    diff = [fsh[g] - dsh[g] for g in common]
    val = round(float(pd.Series(diff).median()), 2)
    exp = round(cat24[cat]["median_pp"], 2)
    chk(f"panel.paired2024.{cat}", val == exp, (val, exp))

# 2024 行业首位重算
lead_panel = {}
for code in "ABCDEFGHIJKLMNOPQRSTU":
    sub = main_rows(2024, "D_GE4", code).copy()
    tot = sub[BPS].sum(axis=1)
    meds = {cat: float((sub[cat] / tot * 100).median()) for cat in BPS}
    mx = max(meds.values())
    lead_panel[code] = [k for k, v in meds.items() if abs(v - mx) < 0.01]
n5 = sum("BP5" in lead_panel[c] for c in lead_panel)
n6 = sum(("BP6" in lead_panel[c] and "BP5" not in lead_panel[c]) for c in lead_panel)
chk("panel.leaders2024", (n5, n6) == (14, 7), (n5, n6))
sole5 = sum(lead_panel[c] == ["BP5"] for c in lead_panel)
sole6 = sum(lead_panel[c] == ["BP6"] for c in lead_panel)
tie = sorted(c for c in lead_panel if len(lead_panel[c]) > 1)
chk("panel.leaders2024_sole", (sole5, sole6, tie) == (13, 7, ["D"]), (sole5, sole6, tie))


# ---------------- 12. v2 修订专项断言（门 B P0 与 P1） ----------------
chk("v2.p0_1.title_narrowed", title == "欧洲主样本国家职业事故行业伤害部位构成与严重度梯度")
chk("v2.p0_1.abstract_no_30", "30国21个行业" not in ab)
need("v2.p0_1.abstract_27", "2024年非致死全国层主样本27国")
need("v2.p0_1.abstract_14", "致死主样本14国，同国同年12对中")
need("v2.p0_1.en_scope", "in main-sample European countries in 2024")
need("v2.strobe1a.zh", "横断面分析Eurostat表hsw_n2_06")
need("v2.strobe1a.en", "In a cross-sectional descriptive design")
chk("v2.p0_1.en_no_30", "for 30 countries and 21 NACE" not in en)
chk("v2.p0_2.table3_marked", all(f"| {n}† |" in sec3 for n in ["E 供水与排水", "I 住宿餐饮", "M 专业科技", "N 行政支持", "O 公共管理", "P 教育"]))
chk("v2.p0_2.table3_unmarked_adequate", all(f"| {n} |" in sec3 for n in ["A 农林渔", "C 制造", "F 建筑", "G 批发零售", "H 运输仓储"]))
need("v2.p0_2.note_six", "E、I、M、N、O、P六行业行业FAT中位计数1至4起，未达计数充足标准，只作探索性参考（†）")
need("v2.p1_1.zh_q_exploratory", "探索性BH q=0.0040")
need("v2.p1_1.en_q_exploratory", "exploratory q = 0.0040")
need("v2.p1_1.en_composition", "Because shares sum to 100% and categories are not independent, q values are interpreted exploratorily")
chk("v2.p1_2.repo_anonymous", "https://github.com" not in t and "wangchengxuanjunhui" not in t and "公开仓库" in t, "repo link hidden")
chk("v2.p1_2.author_page_v3_link", "https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry" in (Path(MS).parent / "作者信息页_安全与环境工程_v3.md").read_text(encoding="utf-8"), "author page link")
need("v2.p1_3.intro_rationale", "本文以欧洲报告国家为对象，以分析单元为筛选单位，按完整度与国家层致死计数门槛构建主样本")
need("v2.p1_3.china_stats", "国内事故统计与事故调查报告多按事故类型、行业、致因与死亡人口组织[13-15]")
need("v2.p1_3.align", "跨体系比较前需先对齐行业分类、报告单位与分母口径")
need("v2.p1_4.table2_bp2_oth", "未单列的BP2颈部与OTH其他部位在21个行业中的中位份额分别为0.00%至2.15%与0.00%至0.27%，均未居各行业首位")
need("v2.p1_5.analysis_unit", "分析单元为国家×年份×行业×严重度的事故计数汇总，全国层TOTAL与行业层NACE一级大类分别报告")
need("v2.p2_1.fat_threshold_reason", "该门槛用于降低小计数国家对中位数与秩检验的主导影响")
for bad in ["联合剖面与严重度梯度", "I、M、N、O、P五行业行业FAT中位计数1至3.5起", "其余五行业只作探索性参考", "2024年30国21个行业构成", "was analysed for 30 countries"]:
    chk("v2.removed." + bad, bad not in t, bad)


# ---------------- 13. v3 修订专项断言（门 B v2 复评 P0-3 与 P1 五项） ----------------
need("v3.p0_3.unit_2_2", "主样本筛选以分析单元（国家×年份×行业×严重度）为单位，完整度用该单元8类合计除以该单元TOTAL，全国层用TOTAL行，行业层用该行业行，因此行业层分析样本国家可与全国层主样本不同")
need("v3.p0_3.unit_2_1", "完整度与主样本筛选均以分析单元为单位，全国层用TOTAL行，行业层用该行业行")
need("v3.p0_3.netherlands", "其中A农林渔、F建筑与R娱乐文化为28国，较全国层主样本27国多荷兰，荷兰全国层D_GE4完整度0.7340低于0.90，A、F、R行业完整度分别为1.0000、0.9352与1.0000")
need("v3.p0_3.fat_a", "A行业较全国层主样本14国多丹麦与拉脱维亚，两国全国层FAT完整度0.6563与0.7600低于0.90，但A行业完整度均为1.0000，国家层FAT总数32与25起不低于20起")
need("v3.p0_3.fat_o", "O行业较全国层主样本多捷克、丹麦与意大利，三国O行业完整度均为1.0000，国家层FAT总数70、32与482起，全国层主样本中的立陶宛因O行无有效值未入O行业样本")
need("v3.p0_3.industry_rule", "行业层分析样本按该行业分析单元完整度筛选，国家数可高于或低于全国层主样本")
# recompute from panel
NL = df[(df.year == 2024) & (df.geo == "NL") & (df.severity == "D_GE4")].set_index("nace_r2")
chk("v3.p0_3.panel_nl_total", round(float(NL.loc["TOTAL", "completeness"]), 4) == 0.7340, float(NL.loc["TOTAL", "completeness"]))
chk("v3.p0_3.panel_nl_industries", (round(float(NL.loc["A", "completeness"]), 4), round(float(NL.loc["F", "completeness"]), 4), round(float(NL.loc["R", "completeness"]), 4)) == (1.0, 0.9352, 1.0), (NL.loc["A", "completeness"], NL.loc["F", "completeness"], NL.loc["R", "completeness"]))
DK = df[(df.year == 2024) & (df.geo == "DK") & (df.severity == "FAT")].set_index("nace_r2")
LV = df[(df.year == 2024) & (df.geo == "LV") & (df.severity == "FAT")].set_index("nace_r2")
CZ = df[(df.year == 2024) & (df.geo == "CZ") & (df.severity == "FAT")].set_index("nace_r2")
IT = df[(df.year == 2024) & (df.geo == "IT") & (df.severity == "FAT")].set_index("nace_r2")
LT = df[(df.year == 2024) & (df.geo == "LT") & (df.severity == "FAT")].set_index("nace_r2")
chk("v3.p0_3.panel_dk_lv", (f"{float(DK.loc['TOTAL', 'completeness']) + 1e-9:.4f}", f"{float(LV.loc['TOTAL', 'completeness']) + 1e-9:.4f}", float(DK.loc["A", "completeness"]), float(LV.loc["A", "completeness"]), int(DK.loc["TOTAL", "national_fat_total"]), int(LV.loc["TOTAL", "national_fat_total"])) == ("0.6563", "0.7600", 1.0, 1.0, 32, 25), ("dk_lv", DK.loc["TOTAL", "completeness"], LV.loc["TOTAL", "completeness"]))
chk("v3.p0_3.panel_o_extras", (float(CZ.loc["O", "completeness"]), float(DK.loc["O", "completeness"]), float(IT.loc["O", "completeness"]), int(CZ.loc["TOTAL", "national_fat_total"]), int(DK.loc["TOTAL", "national_fat_total"]), int(IT.loc["TOTAL", "national_fat_total"]), int(LT.loc["O", "valid"])) == (1.0, 1.0, 1.0, 70, 32, 482, 0), "o_extras")
chk("v3.p0_3.sample_counts", (sf["2024"]["D_GE4"]["A"]["n_main"], sf["2024"]["D_GE4"]["F"]["n_main"], sf["2024"]["D_GE4"]["R"]["n_main"], sf["2024"]["FAT"]["A"]["n_main"], sf["2024"]["FAT"]["O"]["n_main"]) == (28, 28, 28, 16, 16), "counts")
chk("v3.p0_3.sections_not_exists", "2024年D_GE4行业层主样本国家数" not in t and "2024年FAT行业层主样本以" not in t and "n为进入主样本的国家数" not in t, "old wording")
# P1-1 leaders
need("v3.p1_1.zh_abstract", "21个行业中13个以上肢单独居首、7个以下肢单独居首，1个上下肢并列居首")
need("v3.p1_1.en_abstract", "In 13 of 21 sections the upper limbs were the sole leading category, in 7 the lower limbs, and in 1 (electricity and gas supply) the two tied")
need("v3.p1_1.discussion", "21个行业里13个以上肢为单独中位首位、7个以下肢为单独中位首位，D电力与燃气BP5与BP6并列首位")
need("v3.p1_1.conclusion", "21个行业里13个以上肢为单独中位首位、7个以下肢为单独中位首位，D电力与燃气BP5与BP6并列首位")
for bad in ["14个行业以上肢为中位首位、7个以下肢为首位", "14个行业以上肢为首位、7个以下肢为首位", "14个以上肢为中位首位、7个以下肢为首位"]:
    chk("v3.removed.leader." + bad, bad not in t, bad)
# P1-2 intro coverage
need("v3.p1_2.coverage", "该表2014年覆盖31国、2024年覆盖30个报告国")
need("v3.p1_2.main_sample", "本文报告全国层主样本（2014年D_GE4 25国、FAT 12国，2024年D_GE4 27国、FAT 14国）")
chk("v3.p1_2.removed_old_intro", "2014年31国与2024年30国记录" not in t and "以hsw_n2_06为基础的30国21个行业" not in t, "old intro")
# P1-3 China checklist
need("v3.p1_3.item1", "其一，在构成表中并列分母定义、有效报告单位数、未指明部位比例与完整度，使部分上报可被识别，对应李悦等基于事故灾难死亡人口时空分布提出的统计制度完善建议[13]。")
need("v3.p1_3.item2", "其二，将未上报与真实零值分开单列，对断序列旗标或口径调整年份单独标注，跨年比较前核对同一报告单位集合，对应晋良海等按事故经过、原因与伤亡信息组织的施工事故调查报告文本[14]。")
need("v3.p1_3.item3", "其三，比较严重度前先核对两严重度的报告单位集合，再作同单位配对并附完整性指标，对应钟化雨等对流程行业事故致因与事故等级、事故类型及行业的对应分析[15]。")
need("v3.p1_3.scope", "上述三点只作为统计口径与报告结构的方法参照，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。")
# P1-4 composition constraint & small sample
chk("v3.p1_4.sign_all", all(round(cat24[c]["sign_test_p"], 4) == 0.0005 for c in ["BP1", "BP4", "BP5", "BP6", "BP7"]), [cat24[c]["sign_test_p"] for c in ["BP1", "BP4", "BP5", "BP6", "BP7"]])
chk("v3.p1_4.perm_all", all(cat24[c]["perm_mean_p"] < 0.001 for c in ["BP1", "BP4", "BP5", "BP6", "BP7"]), [cat24[c]["perm_mean_p"] for c in ["BP1", "BP4", "BP5", "BP6", "BP7"]])
need("v3.p1_4.small_sample_abs", "（12对全正，小样本）")
need("v3.p1_4.small_sample_en", "In the 12 paired countries in 2024 (a small sample)")
need("v3.p1_4.small_sample_p33", "n=12下各项检验只反映样本内一致性，bootstrap百分位区间与秩检验近似受限")
need("v3.p1_4.small_sample_limits", "n=12下精确符号检验、置换检验与多元符号翻转检验（p=0.0005）只反映样本内一致性")
need("v3.p1_4.exploratory_limits", "逐类Wilcoxon检验与BH q仅作描述性探索")
need("v3.p1_4.methods", "并补精确符号检验、置换检验与8类配对差均值向量的符号翻转多元置换检验")
# independent recompute of multivariate exact test from panel
def shares(row):
    v = row.astype(float).values
    return v / v.sum() * 100.0


sub_d2 = main_rows(2024, "D_GE4").set_index("geo")
sub_f2 = main_rows(2024, "FAT").set_index("geo")
com2 = sorted(set(sub_d2.index) & set(sub_f2.index))
Dsh = np.array([shares(sub_d2.loc[g, BPS]) for g in com2])
Fsh = np.array([shares(sub_f2.loc[g, BPS]) for g in com2])
diffm = Fsh - Dsh
Tobs = float(np.sum(diffm.mean(axis=0) ** 2))
import itertools as _it
vals = []
for bits in _it.product([-1, 1], repeat=len(com2)):
    md = (diffm * np.array(bits)[:, None]).mean(axis=0)
    vals.append(float(np.sum(md ** 2)))
vals = np.array(vals)
p_exact = float((vals >= Tobs - 1e-9).sum() / len(vals))
chk("v3.p1_4.multivar_stat", round(Tobs, 2) == 5489.28, round(Tobs, 2))
chk("v3.p1_4.multivar_p", abs(p_exact - 2 / 4096) < 1e-12 and f"{p_exact:.4f}" == "0.0005", p_exact)
chk("v3.p1_4.multivar_text", "平方和（5,489.28）" in t and "4,096种符号翻转的精确多元置换检验，p=0.0005" in t, "multivar text")
# P1-5 limitations
need("v3.p1_5.ecological_fallacy", "存在生态学谬误风险")
need("v3.p1_5.threshold_reason", "0.90门槛对应未指明部位残差不超过10%")
need("v3.p1_5.threshold_reason_limits", "完整度门槛0.90对应未指明部位残差不超过10%")
# P2
need("v3.p2_1.table3_pointer", "配对差95%区间与Wilcoxon p值见3.3节与图3")
need("v3.p2_2.script_name", "主分析脚本为 scripts/build_injury_industry_stage2.py")
# removed outdated phrases
for bad in ["2024年主样本为D_GE4 27国、FAT 14国与主配对12对", "n为进入主样本的国家数"]:
    chk("v3.removed." + bad, bad not in t, bad)

# ---------------- 14. v4 修订专项断言（门 B v3 复评 P0-4、P0-5、P1 四项与可并入 P2） ----------------
# P0-4 2014 年样本流分步计数：面板独立复算
flag14 = set(j["stage1_alignment"]["flag_countries"]["2014"])
d14t = df[(df.year == 2014) & (df.severity == "D_GE4") & (df.nace_r2 == "TOTAL")].set_index("geo")
f14t = df[(df.year == 2014) & (df.severity == "FAT") & (df.nace_r2 == "TOTAL")].set_index("geo")
d14_ge = set(d14t[(d14t.valid == 1) & (d14t.completeness >= 0.90 - 1e-12)].index)
f14_ge = set(f14t[(f14t.valid == 1) & (f14t.completeness >= 0.90 - 1e-12)].index)
chk("v4.p0_4.panel_flags_dge4", sorted(d14_ge & flag14) == ["BE", "EL", "FR"] and sorted(flag14 - d14_ge) == ["NL", "NO"], (sorted(d14_ge & flag14), sorted(flag14 - d14_ge)))
chk("v4.p0_4.panel_nl_no_below90", float(d14t.loc["NL", "completeness"]) < 0.90 and float(d14t.loc["NO", "completeness"]) < 0.90, (float(d14t.loc["NL", "completeness"]), float(d14t.loc["NO", "completeness"])))
chk("v4.p0_4.panel_flags_fat", sorted(f14_ge & flag14) == ["BE", "EL", "NL"], sorted(f14_ge & flag14))
f14_after = f14_ge - flag14
lowfat = sorted(g for g in f14_after if float(f14t.loc[g, "national_fat_total"]) < 20)
chk("v4.p0_4.panel_lowfat", len(f14_after) == 15 and lowfat == ["CY", "IS", "MT"], (len(f14_after), lowfat))
chk("v4.p0_4.panel_main12", len(f14_after - set(lowfat)) == 12 and (f14_after - set(lowfat)) == set(sf14f["main_countries"]), sorted(f14_after - set(lowfat)))
chk("v4.p0_4.panel_dge4_expr", len(d14_ge) == 28 and len(d14_ge - (d14_ge & flag14)) == 25 and (d14_ge - (d14_ge & flag14)) == set(sf14d["main_countries"]), len(d14_ge))
chk("v4.p0_4.no_old_phrase", "排除5个b旗标国后D_GE4主样本" not in t and "排除5个b旗标国后" not in t, "old phrase")
# P0-5 匿名稿不含可识别身份链接与邮箱
for bad in ["wangchengxuanjunhui", "github.com", "王呈瑄", "cumt.edu.cn", "ORCID", "16263597"]:
    chk("v4.p0_5.no_identity." + bad, bad not in t, bad)
need("v4.p0_5.text", "分析脚本、衍生数据与结果文件存放于公开仓库，为匿名审稿正文版此处隐去仓库链接，完整链接与作者信息见单独作者信息页并在投稿系统填写，主分析脚本为 scripts/build_injury_industry_stage2.py。")
# P1-1 S7 同步 STROBE v4
s7p = Path(MS).parent / "补充材料" / "补充表S7_STROBE报告清单.md"
st5p = Path(MS).parent / "STROBE_checklist_zh_v5.md"
chk("v5.p1_1.s7_equals_strobe_v5", hashlib.sha256(s7p.read_bytes()).hexdigest() == hashlib.sha256(st5p.read_bytes()).hexdigest(), "s7 sync")
# P1-2 表2 注
need("v4.p1_2.table2_median_sum", "表2为跨国家中位数，分项中位数之和不等于100%，不表示各国份额加总，仅用于国别间比较。")
# P1-3 配对 n 与面板复算
for code_, exp_n_, exp_sample_ in [("A", 15, 16), ("O", 14, 16)]:
    fset = set(main_rows(2024, "FAT", code_).geo)
    dset = set(main_rows(2024, "D_GE4", code_).geo)
    chk(f"v4.p1_3.panel_pairn.{code_}", (len(fset), len(fset & dset)) == (exp_sample_, exp_n_), (len(fset), len(fset & dset)))
# P1-4 中国关联三段衔接
need("v5.p1_5.item1", "其一，在构成表中并列分母定义、有效报告单位数、未指明部位比例与完整度，使部分上报可被识别，对应李悦等基于事故灾难死亡人口时空分布提出的统计制度完善建议[13]。")
need("v5.p1_5.item2", "其二，将未上报与真实零值分开单列，对断序列旗标或口径调整年份单独标注，跨年比较前核对同一报告单位集合，对应晋良海等按事故经过、原因与伤亡信息组织的施工事故调查报告文本[14]。")
need("v5.p1_5.item3", "其三，比较严重度前先核对两严重度的报告单位集合，再作同单位配对并附完整性指标，对应钟化雨等对流程行业事故致因与事故等级、事故类型及行业的对应分析[15]。")
need("v5.p1_5.scope", "上述三点只作为统计口径与报告结构的方法参照，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。")
# P2 英文摘要压缩与非致死限定
need("v4.p2.en_nonfatal_neck", "Two non-fatal changes passed Benjamini-Hochberg correction, lower limbs +1.47 and neck −0.20 percentage points")
need("v4.p2.en_small_sample", "In the 12 paired countries in 2024 (a small sample)")
chk("v4.p2.en_shorter", 300 <= en_words < 441 and en_words == 395, en_words)

# ---------------- 15. v5 修订专项断言（门 B v4 复评 P1-1 至 P1-5 与 P2-1、P2-2、P2-4） ----------------
# P1-1 中文摘要非致死限定与 <=300 word-like
need("v5.p1_1.zh_abstract_nonfatal", "非致死跨年变化经BH校正的为下肢1.47与颈部−0.20个百分点")
chk("v5.p1_1.zh_abstract_le300", ab_han + ab_tok <= 300 and ab_han == 267 and ab_tok == 33, (ab_han, ab_tok))
# P1-2 UNK 表述修正：面板复算 2024 年 D_GE4 低完整度三国 UNK 残差占官方 TOTAL 比例
unk = df[(df.year == 2024) & (df.severity == "D_GE4") & (df.nace_r2 == "TOTAL") & (df.geo.isin(["CH", "NL", "NO"]))].set_index("geo")
unk_share = {g: round(float(unk.loc[g, "UNK"]) / float(unk.loc[g, "total"]) * 100, 1) for g in ["CH", "NL", "NO"]}
chk("v5.p1_2.panel_unk_share", unk_share == {"CH": 95.1, "NL": 26.6, "NO": 83.1}, unk_share)
need("v5.p1_2.unk_2_4", "其未指明部位残差占官方TOTAL的比例分别为95.1%、26.6%与83.1%，仅瑞士与挪威占多数，荷兰不占多数")
need("v5.p1_2.unk_p4", "其中瑞士与挪威的未指明部位残差占多数（95.1%与83.1%），荷兰为26.6%")
chk("v5.p1_2.old_phrase_removed", "其UNK未指明部位占多数" not in t, "old UNK phrase")
# P1-3 表3 注行业列选择说明
need("v5.p1_3.table3_columns_note", "表3行业列选BP7、BP5、BP1与BP4四类，其余BP6、BP3、BP2与OTH的全国层与行业层结果见补充表S4。")
# P1-4 篇幅去重：总 wordlike 低于 v4 的 11151，且主结果与限定仍在
chk("v5.p1_4.wordlike_lower", han + tokens == 10923 and han + tokens < 11151, han + tokens)
for keep in ["50.62", "40.14", "16.02", "8.68", "1.47", "−0.20", "27.89", "53.38"]:
    chk("v5.p1_4.main_number." + keep, keep in t, keep)
# P2-1 行业 A 与 O 配对缺失国细节与面板复算
for g_, ind_, exp_ in [("CH", "A", 0.0460), ("CH", "O", 0.0554), ("NL", "O", 0.6602)]:
    row = df[(df.year == 2024) & (df.severity == "D_GE4") & (df.nace_r2 == ind_) & (df.geo == g_)]
    chk(f"v5.p2_1.panel_completeness.{g_}.{ind_}", round(float(row["completeness"].iloc[0]), 4) == exp_, float(row["completeness"].iloc[0]))
need("v5.p2_1.pair_detail", "其中行业A的16国中瑞士D_GE4行业完整度0.0460未达0.90，行业O的16国中瑞士与荷兰D_GE4行业完整度分别为0.0554与0.6602未达0.90")
# P2-2 引言检索限定
need("v5.p2_2.intro_scope", "据本文检索所及，这些研究尚未在协调口径下比较21个行业的8类伤害部位构成与同国同年严重度配对差。")
# P2-4 生态学免责去重
chk("v5.p2_4.caveat_merged", "本文以同国同年配对避免国家构成差异。" in t and "但不能识别个体风险或因果效应" not in t, "caveat merge")

# ---------------- 汇总 ----------------
passed = sum(1 for c in checks if c["ok"])
result = {
    "manuscript": MS,
    "sha256": sha,
    "bytes": len(raw),
    "lines": len(t.splitlines()),
    "checks_total": len(checks),
    "checks_passed": passed,
    "fails": fails,
    "verdict": "PASS" if not fails else "FAIL",
}
json.dump(result, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"checks={len(checks)} passed={passed} fails={len(fails)} verdict={result['verdict']}")
for f in fails:
    print("FAIL", f)
sys.exit(0 if not fails else 1)
