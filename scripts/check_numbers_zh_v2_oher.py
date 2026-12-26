# -*- coding: utf-8 -*-
"""数字对账脚本（round-013 候选 3 改投 OHER）：Manuscript_zh_v2_职业卫生与应急救援.md 对 阶段2 results_stage2.json、injury_industry_panel.csv 与 multivariate_sensitivity_v3.json。

约定：期望值从 results_stage2.json / 面板 CSV / 多元敏感性 JSON 读取，与稿件文本逐项比对。
输出 check_numbers_zh_v2_oher_result.json，退出码 0 表示全部通过。
"""
import hashlib
import json
import re
import sys

import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

MS = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业\Manuscript_zh_v2_职业卫生与应急救援.md"
RES = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat伤害部位行业\results_stage2.json"
PANEL = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat伤害部位行业\injury_industry_panel.csv"
MULTI = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业\multivariate_sensitivity_v3.json"
OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_injury_industry\stage3\check_numbers_zh_v2_oher_result.json"

t = open(MS, encoding="utf-8").read()
raw = open(MS, "rb").read()
j = json.load(open(RES, encoding="utf-8"))
mj = json.load(open(MULTI, encoding="utf-8"))
df = pd.read_csv(PANEL)

checks = []
fails = []


def chk(label, ok, detail=""):
    checks.append({"label": label, "ok": bool(ok), "detail": str(detail)[:120]})
    if not ok:
        fails.append(f"{label}: {detail}")


def must(label, s):
    chk(label, s in t, "missing: " + s)


def f2(x):
    return f"{x:.2f}"


def u2(x):
    return f"{x:.2f}".replace("-", "−")


def pct_label(x):
    return f"{x:.2f}%"


# ---------------- 1. 稿件规格 ----------------
sha = hashlib.sha256(raw).hexdigest()
han = len(re.findall(r"[\u4e00-\u9fff]", t))
tokens = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", t))
wordlike = han + tokens
chk("spec.sha256_nonempty", len(sha) == 64, sha)
chk("spec.wordlike_le7000", wordlike <= 7000, wordlike)
chk("spec.wordlike_recorded6983", wordlike == 6983, wordlike)
chk("spec.han_recorded4726", han == 4726, han)
chk("spec.tokens_recorded2257", tokens == 2257, tokens)

m = re.search(r"^# (.+)$", t, re.M)
title = m.group(1)
title_han = len(re.findall(r"[\u4e00-\u9fff]", title))
chk("spec.title_han_le25", title_han <= 25, title)
chk("spec.title_han25", title_han == 25, title_han)
chk("spec.title_text", title == "欧洲主样本国家职业事故行业伤害部位构成与严重度梯度", title)

m = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", t, re.S)
ab = m.group(1)
ab_han = len(re.findall(r"[\u4e00-\u9fff]", ab))
ab_tok = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab))
ab_wl = ab_han + ab_tok
ab_chars = len(ab)
chk("spec.zh_abstract_wordlike_300_500", 300 <= ab_wl <= 500, ab_wl)
chk("spec.zh_abstract_chars_300_500", 300 <= ab_chars <= 500, ab_chars)
chk("spec.zh_abstract_recorded", (ab_han, ab_tok, ab_wl, ab_chars) == (281, 34, 315, 429), (ab_han, ab_tok, ab_wl, ab_chars))
for tag in ["【目的】", "【方法】", "【结果】", "【结论】"]:
    must("spec.zh_abstract." + tag, tag)

m = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", t, re.S)
en = m.group(1)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Objective|Methods|Results|Conclusions):\*\*", " ", en)))
chk("spec.en_abstract_words_recorded211", en_words == 211, en_words)
chk("spec.en_abstract_150_300", 150 <= en_words <= 300, en_words)
for tag in ["**Objective:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    must("spec.en_abstract." + tag, tag)

kws = [x.strip() for x in re.search(r"\*\*关键词：\*\* (.+)", t).group(1).split("，") if x.strip()]
chk("spec.keywords_4_7", 4 <= len(kws) <= 7, kws)
chk("spec.keywords_6", len(kws) == 6, len(kws))
ekws = [x.strip() for x in re.search(r"\*\*Keywords:\*\* (.+)", t).group(1).split(";") if x.strip()]
chk("spec.en_keywords_6", len(ekws) == 6, len(ekws))

refs = re.findall(r"^\[(\d+)\] ", t, re.M)
chk("spec.refs_ge10", len(refs) >= 10, len(refs))
chk("spec.refs_15", len(refs) == 15, len(refs))
chk("spec.refs_seq", refs == [str(i) for i in range(1, 16)], refs)
body = t.split("## 参考文献")[0]
cited = []
for mm in re.finditer(r"\[(\d+)(?:-(\d+))?\]", body):
    a = int(mm.group(1)); b = int(mm.group(2)) if mm.group(2) else a
    cited += list(range(a, b + 1))
first_order = []
for c in cited:
    if c not in first_order:
        first_order.append(c)
chk("spec.refs_first_order", first_order == list(range(1, 16)), first_order)

ref_text = t.split("## 参考文献")[1].split("## 图注")[0]
entries = re.findall(r"^\[(\d+)\] (.+)$", ref_text, re.M)
chk("spec.refs_entries_15", len(entries) == 15, len(entries))
oher_refs = [n for n, e in entries if "职业卫生与应急救援" in e]
chk("spec.selfcite_oher_3", oher_refs == ["12", "13", "14"], oher_refs)
chk("spec.selfcite_yuanyuan", "2004—2021年我国急性职业中毒报告事件特征分析" in ref_text and "10.16369/j.oher.issn.1007-1326.2023.01.009" in ref_text)
chk("spec.selfcite_mai", "一起盲目施救致伤亡扩大的有限空间缺氧窒息事故调查" in ref_text and "10.16369/j.oher.issn.1007-1326.2023.03.023" in ref_text)
chk("spec.selfcite_yang", "企业有限空间作业事故应急救援现状及应急能力影响因素研究" in ref_text and "10.16369/j.oher.issn.1007-1326.2025.250134" in ref_text)
recent = sum(1 for _, e in entries if any(int(y) >= 2021 for y in re.findall(r"(?<!\d)(?:19|20)\d{2}(?!\d)", e)))
eng = sum(1 for _, e in entries if not re.search(r"[\u4e00-\u9fff]", e))
chk("spec.refs_recent11", recent == 11, recent)
chk("spec.refs_english9", eng == 9, eng)

# 正文中三条本刊自引均被实质引用（首现顺序 12/13/14 且各出现 >=2 次）
for nm in ["袁媛", "麦秋苑", "杨春丽"]:
    chk("spec.selfcite_text_" + nm, len(re.findall(nm, re.sub(r"\s", "", t))) >= 2,
        len(re.findall(nm, re.sub(r"\s", "", t))))

chk("spec.punct.quotes", t.count("“") == 0, t.count("“"))
chk("spec.punct.dash", t.count("——") == 0, t.count("——"))
chk("spec.punct.semi", t.count("；") == 0, t.count("；"))
chk("spec.punct.ell", t.count("……") <= 5, t.count("……"))
for bad in ["DRAFT", "TODO", "待补", "占位", "XXX"]:
    chk("spec.no_draft." + bad, bad not in t, bad)
for bad in ["王呈瑄", "杨卫华", "cumt.edu.cn", "orcid", "github.com", "16263597", "wcx15905213607", "学号"]:
    chk("spec.anonymity." + bad, bad.lower() not in t.lower(), bad)

for tag in ["表1", "表2", "表3", "图1", "图2", "图3"]:
    chk("spec.block." + tag, tag in t, t.count(tag))

ab_nums = [x for x in re.findall(r"-?\d+(?:\.\d+)?%?", ab) if len(x.replace("-", "").replace(".", "").replace("%", "")) >= 3]
body_only = t.replace(ab, "", 1)
missing = [x for x in dict.fromkeys(ab_nums) if x not in body_only]
chk("spec.abstract_numbers_in_body", not missing, missing)

# ---------------- 2. 表1 样本流 ----------------
sf14 = j["sample_flow"]["2014"]
sf24 = j["sample_flow"]["2024"]
chk("flow.2014.D_GE4.n_valid", sf14["D_GE4"]["TOTAL"]["n_valid"] == 31)
chk("flow.2014.D_GE4.ge90", sf14["D_GE4"]["TOTAL"]["threshold_counts"]["0.9"] == 28)
chk("flow.2014.D_GE4.main", sf14["D_GE4"]["TOTAL"]["n_main"] == 25)
chk("flow.2014.FAT.n_valid", sf14["FAT"]["TOTAL"]["n_valid"] == 31)
chk("flow.2014.FAT.ge90", sf14["FAT"]["TOTAL"]["threshold_counts"]["0.9"] == 18)
chk("flow.2014.FAT.main", sf14["FAT"]["TOTAL"]["n_main"] == 12)
chk("flow.2024.D_GE4.present", sf24["D_GE4"]["TOTAL"]["n_total_present"] == 30)
chk("flow.2024.D_GE4.n_valid", sf24["D_GE4"]["TOTAL"]["n_valid"] == 30)
chk("flow.2024.D_GE4.ge90", sf24["D_GE4"]["TOTAL"]["threshold_counts"]["0.9"] == 27)
chk("flow.2024.D_GE4.main", sf24["D_GE4"]["TOTAL"]["n_main"] == 27)
chk("flow.2024.FAT.present", sf24["FAT"]["TOTAL"]["n_total_present"] == 30)
chk("flow.2024.FAT.zero", sf24["FAT"]["TOTAL"]["n_zero_zero_report"] == 1)
chk("flow.2024.FAT.valid", sf24["FAT"]["TOTAL"]["n_valid"] == 29)
chk("flow.2024.FAT.ge90", sf24["FAT"]["TOTAL"]["threshold_counts"]["0.9"] == 19)
chk("flow.2024.FAT.main", sf24["FAT"]["TOTAL"]["n_main"] == 14)
chk("flow.med.2014.D", sf14["D_GE4"]["TOTAL"]["completeness_median"] == 0.9945)
chk("flow.med.2014.F", sf14["FAT"]["TOTAL"]["completeness_median"] == 0.9362)
chk("flow.med.2024.D", sf24["D_GE4"]["TOTAL"]["completeness_median"] == 0.9937)
chk("flow.med.2024.F", sf24["FAT"]["TOTAL"]["completeness_median"] == 0.9755)

T1 = t.split("### 表1")[1].split("### 3.2")[0]
for s in ["| 有TOTAL数据的国家数 | 31 | 30（英国缺失） |",
          "| D_GE4有效国家数 | 31 | 30 |",
          "| D_GE4完整度不低于0.90国家数 | 28 | 27 |",
          "| D_GE4主样本国家数 | 25 | 27 |",
          "| D_GE4完整度中位数 | 0.9945 | 0.9937 |",
          "| FAT有效国家数 | 31 | 29（另有IE为全零行） |",
          "| FAT完整度不低于0.90国家数 | 18 | 19 |",
          "| FAT主样本国家数（国家层FAT总数不低于20起） | 12 | 14 |",
          "| FAT完整度中位数 | 0.9362 | 0.9755 |",
          "| 同国同年主配对数 | 11 | 12 |",
          "| 国家年b旗标国家 | BE、EL、FR、NL、NO | 无 |"]:
    chk("table1.row:" + s[:20], s in T1, s)

flags14 = j["stage1_alignment"]["flag_countries"]["2014"]
chk("flags.2014", flags14 == ["BE", "EL", "FR", "NL", "NO"], flags14)
chk("flags.2024", j["stage1_alignment"]["flag_countries"]["2024"] == [])
p24 = j["paired_fat_minus_ge4"]["2024"]["main"]["TOTAL"]
p14 = j["paired_fat_minus_ge4"]["2014"]["main"]["TOTAL"]
chk("pairs.2024", p24["n_pairs"] == 12)
chk("pairs.2014", p14["n_pairs"] == 11)

# ---------------- 3. 全国层构成 ----------------
c24d = j["composition"]["2024"]["D_GE4"]["TOTAL"]["main"]
c24d_all = j["composition"]["2024"]["D_GE4"]["TOTAL"]["all_valid"]
c24f = j["composition"]["2024"]["FAT"]["TOTAL"]["main"]
c24f_all = j["composition"]["2024"]["FAT"]["TOTAL"]["all_valid"]
c14d = j["composition"]["2014"]["D_GE4"]["TOTAL"]["main"]
c14f = j["composition"]["2014"]["FAT"]["TOTAL"]["main"]

for cat, med, q1, q3 in [("BP5", 41.15, 37.48, 43.92), ("BP6", 32.03, 29.70, 34.03),
                         ("BP1", 8.51, 6.96, 10.05), ("BP3", 5.92, 3.85, 11.48)]:
    c = c24d["categories"][cat]
    chk("nat2024D." + cat + ".med", f2(c["median_pp"]) == f2(med), c["median_pp"])
    chk("nat2024D." + cat + ".q1", f2(c["q1_pp"]) == f2(q1), c["q1_pp"])
    chk("nat2024D." + cat + ".q3", f2(c["q3_pp"]) == f2(q3), c["q3_pp"])
must("nat2024D.bp5_ci", "BP5上肢41.15%（IQR 37.48%至43.92%）")
must("nat2024D.bp6_ci", "BP6下肢32.03%（29.70%至34.03%）")
must("nat2024D.bp1_ci", "BP1头部8.51%（6.96%至10.05%）")
must("nat2024D.bp3_ci", "BP3背部5.92%（3.85%至11.48%）")
must("nat2024D.others", "BP4 4.47%、BP7 3.13%与BP2 1.23%")
for cat, v in [("BP5", 40.63), ("BP6", 31.71), ("BP1", 8.71), ("BP3", 6.14)]:
    chk("nat2024D_all." + cat, f2(c24d_all["categories"][cat]["median_pp"]) == f2(v), c24d_all["categories"][cat]["median_pp"])
must("nat2024D_all.line", "全部有效30国前四为BP5 40.63%、BP6 31.71%、BP1 8.71%、BP3 6.14%")
for cat, v in [("BP5", 42.75), ("BP6", 29.70), ("BP1", 8.25), ("BP3", 5.42)]:
    chk("nat2014D." + cat, f2(c14d["categories"][cat]["median_pp"]) == f2(v), c14d["categories"][cat]["median_pp"])
must("nat2014D.line", "2014年主样本25国为BP5 42.75%、BP6 29.70%、BP1 8.25%、BP3 5.42%")

for cat, med, q1, q3 in [("BP7", 53.16, 42.65, 59.96), ("BP1", 23.32, 20.93, 28.78), ("BP4", 12.08, 7.94, 16.84)]:
    c = c24f["categories"][cat]
    chk("nat2024F." + cat + ".med", f2(c["median_pp"]) == f2(med), c["median_pp"])
    chk("nat2024F." + cat + ".q1", f2(c["q1_pp"]) == f2(q1), c["q1_pp"])
    chk("nat2024F." + cat + ".q3", f2(c["q3_pp"]) == f2(q3), c["q3_pp"])
chk("nat2024F.BP6", f2(c24f["categories"]["BP6"]["median_pp"]) == "1.76", c24f["categories"]["BP6"]["median_pp"])
must("nat2024F.line", "BP7 53.16%（42.65%至59.96%）、BP1 23.32%（20.93%至28.78%）、BP4 12.08%（7.94%至16.84%）与BP6 1.76%")
chk("nat2024F_all.BP7", f2(c24f_all["categories"]["BP7"]["median_pp"]) == "50.00", c24f_all["categories"]["BP7"]["median_pp"])
chk("nat2024F_all.BP1", f2(c24f_all["categories"]["BP1"]["median_pp"]) == "22.86")
chk("nat2024F_all.BP4", f2(c24f_all["categories"]["BP4"]["median_pp"]) == "12.50")
for cat, v in [("BP7", 42.65), ("BP1", 29.95)]:
    chk("nat2014F." + cat, f2(c14f["categories"][cat]["median_pp"]) == f2(v), c14f["categories"][cat]["median_pp"])
must("nat2014F.line", "2014年FAT主样本12国全国层BP7 42.65%、BP1 29.95%")

# ---------------- 4. 表2 行业构成 ----------------
T2 = t.split("### 表2")[1].split("### 3.3")[0]
rows = [r for r in re.findall(r"^\| (.+) \|$", T2, re.M) if re.match(r"^[A-U] ", r)]
chk("table2.rows_21", len(rows) == 21, len(rows))
lead_bp5 = lead_bp6 = lead_tie = 0
for r in rows:
    cells = [c.strip() for c in r.split("|")]
    code = cells[0].split()[0]
    n = int(cells[1]); lead = cells[2]
    meds = [float(x) for x in cells[3:9]]
    comp = j["composition"]["2024"]["D_GE4"][code]["main"]
    chk(f"t2.{code}.n", comp["n"] == n, (comp["n"], n))
    cats = comp["categories"]
    for col, cat in zip(range(6), ["BP5", "BP6", "BP1", "BP3", "BP4", "BP7"]):
        chk(f"t2.{code}.{cat}", f2(cats[cat]["median_pp"]) == f2(meds[col]), (cats[cat]["median_pp"], meds[col]))
    ranked = sorted(cats.items(), key=lambda kv: -kv[1]["median_pp"])[:2]
    top, second = ranked[0], ranked[1]
    if abs(top[1]["median_pp"] - second[1]["median_pp"]) < 0.01:
        exp_lead = f"{top[0]}与{second[0]}并列"
        chk(f"t2.{code}.tie", exp_lead == "BP5与BP6并列" and lead == exp_lead, (lead, exp_lead))
        lead_tie += 1
    else:
        chk(f"t2.{code}.lead", lead == top[0], (lead, top[0]))
        if top[0] == "BP5":
            lead_bp5 += 1
        elif top[0] == "BP6":
            lead_bp6 += 1
chk("t2.lead_counts", (lead_bp5, lead_bp6, lead_tie) == (13, 7, 1), (lead_bp5, lead_bp6, lead_tie))
must("t2.lead_text", "21个行业中13个以BP5上肢为单独中位首位，7个以BP6下肢为单独中位首位，D电力与燃气BP5与BP6均为33.33%并列首位")

# 关键行业份额文本
c = lambda code, cat: j["composition"]["2024"]["D_GE4"][code]["main"]["categories"][cat]["median_pp"]
chk("t2.C.max", f2(c("C", "BP5")) == "53.38" and c("C", "BP5") == max(c(k, "BP5") for k in "ABCDEFGHIJKLMNOPQRSTU"))
chk("t2.I.second", f2(c("I", "BP5")) == "50.35")
chk("t2.R.min", f2(c("R", "BP5")) == "27.89" and c("R", "BP5") == min(c(k, "BP5") for k in "ABCDEFGHIJKLMNOPQRSTU"))
must("t2.text.bp5", "BP5中位份额最高为C制造业53.38%、I住宿与餐饮50.35%，最低为R娱乐文化27.89%")
for code, v in [("H", 38.42), ("K", 39.70), ("R", 46.21)]:
    chk("t2.bp6." + code, f2(c(code, "BP6")) == f2(v), c(code, "BP6"))
must("t2.text.bp6", "H运输与仓储38.42%、K金融与保险39.70%、R娱乐与文化46.21%等7个")
chk("t2.bp6.range", f2(c("C", "BP6")) == "25.47" and f2(c("R", "BP6")) == "46.21")
must("t2.text.bp6_range", "BP6跨度从C的25.47%到R的46.21%")
bp7_rng = [c(k, "BP7") for k in "ABCDEFGHIJKLMNOPQRSTU"]
top_k = sorted([(k, c(k, "BP7")) for k in "ABCDEFGHIJKLMNOPQRSTU"], key=lambda x: -x[1])[:3]
chk("t2.bp7.range", f2(min(bp7_rng)) == "0.00" and f2(max(bp7_rng)) == "7.37", (min(bp7_rng), max(bp7_rng)))
chk("t2.bp7.top3", [k for k, _ in top_k] == ["K", "H", "J"], top_k)
must("t2.text.bp7_range", "BP7在D_GE4各行业中位0.00%至7.37%")

# 2014 行业首位与 T/D
leads14 = {}
for k in "ABCDEFGHIJKLMNOPQRSTU":
    cc = j["composition"]["2014"]["D_GE4"][k]["main"]
    ranked = sorted(cc["categories"].items(), key=lambda kv: -kv[1]["median_pp"])[:2]
    leads14[k] = ranked
n_bp5_14 = sum(1 for k, r in leads14.items() if r[0][0] == "BP5" and abs(r[0][1]["median_pp"] - r[1][1]["median_pp"]) >= 0.01)
n_bp6_14 = sum(1 for k, r in leads14.items() if r[0][0] == "BP6" and abs(r[0][1]["median_pp"] - r[1][1]["median_pp"]) >= 0.01)
chk("t2.2014.lead_counts", (n_bp5_14, n_bp6_14) == (15, 6), (n_bp5_14, n_bp6_14))
must("t2.text.2014_lead", "2014年行业首位为15个BP5与6个BP6")
t14 = j["composition"]["2014"]["D_GE4"]["T"]["main"]
t24 = j["composition"]["2024"]["D_GE4"]["T"]["main"]
chk("t2.T.2014n", t14["n"] == 9, t14["n"])
chk("t2.T.2024n", t24["n"] == 12, t24["n"])
chk("t2.T.lead_change", t14["ranked"][0][0] == "BP5" and t24["ranked"][0][0] == "BP6")
must("t2.text.T_change", "T的样本国家数由9国增至12国后首位由BP5变为BP6")
d14 = j["composition"]["2014"]["D_GE4"]["D"]["main"]["categories"]
chk("t2.D.2014vals", f2(d14["BP5"]["median_pp"]) == "40.00" and f2(d14["BP6"]["median_pp"]) == "32.21")
must("t2.text.D_change", "D由BP5 40.00%对BP6 32.21%变为并列")

# FAT 行业充足与中位范围
fat_med = {k: v["median"] for k, v in j["fat_section_count_dist"]["2024"].items() if k != "TOTAL"}
adequate = sorted([k for k, v in fat_med.items() if v is not None and v >= 5])
chk("t3.adequate_five", adequate == ["A", "C", "F", "G", "H"], adequate)
bp7s = [j["composition"]["2024"]["FAT"][k]["main"]["categories"]["BP7"]["median_pp"] for k in adequate]
bp1s = [j["composition"]["2024"]["FAT"][k]["main"]["categories"]["BP1"]["median_pp"] for k in adequate]
chk("t3.fat_bp7_range", f2(min(bp7s)) == "48.32" and f2(max(bp7s)) == "65.52", (min(bp7s), max(bp7s)))
chk("t3.fat_bp1_range", f2(min(bp1s)) == "15.38" and f2(max(bp1s)) == "25.71", (min(bp1s), max(bp1s)))
must("t3.fat_range_text", "BP7中位48.32%至65.52%，BP1中位15.38%至25.71%")
must("t3.fat_adequate_text", "计数充足行业为A、C、F、G、H五行业，行业FAT中位计数7至17起")

# ---------------- 5. 表3 配对差 ----------------
T3 = t.split("### 表3")[1].split("### 3.4")[0]
rows3 = [r for r in re.findall(r"^\| (.+) \|$", T3, re.M) if r.startswith("TOTAL") or re.match(r"^[A-U] ", r)]
chk("table3.rows_12", len(rows3) == 12, len(rows3))
for r in rows3:
    cells = [c.strip() for c in r.split("|")]
    code = "TOTAL" if cells[0].startswith("TOTAL") else cells[0].split()[0]
    np_ = int(cells[1])
    vals = [cells[2], cells[3], cells[4], cells[5]]
    fatmed_s = cells[6]
    pm = j["paired_fat_minus_ge4"]["2024"]["main"][code]
    chk(f"t3.{code}.np", pm["n_pairs"] == np_, (pm["n_pairs"], np_))
    for s, cat in zip(vals, ["BP7", "BP5", "BP1", "BP4"]):
        chk(f"t3.{code}.{cat}", u2(pm["categories"][cat]["median_pp"]) == s, (pm["categories"][cat]["median_pp"], s))
    fm = j["fat_section_count_dist"]["2024"][code]["median"]
    chk(f"t3.{code}.fatmed", f"{fm:.1f}" == fatmed_s, (fm, fatmed_s))

# 全国层配对统计量
tot = j["paired_fat_minus_ge4"]["2024"]["main"]["TOTAL"]
for cat, med in [("BP7", 50.62), ("BP1", 16.02), ("BP4", 8.68), ("BP5", -40.14), ("BP6", -31.99), ("BP3", -2.94)]:
    chk("paired.TOTAL." + cat, f2(tot["categories"][cat]["median_pp"]) == f2(med), tot["categories"][cat]["median_pp"])
bp7 = tot["categories"]["BP7"]
chk("paired.BP7.ci", f2(bp7["boot_ci_low_pp"]) == "38.91" and f2(bp7["boot_ci_high_pp"]) == "57.78", (bp7["boot_ci_low_pp"], bp7["boot_ci_high_pp"]))
chk("paired.BP7.wilcox", f"{bp7['wilcoxon_p']:.4f}" == "0.0025", bp7["wilcoxon_p"])
chk("paired.BP7.q", f"{bp7['bh_q_wilcoxon']:.4f}" == "0.0040", bp7["bh_q_wilcoxon"])
chk("paired.BP7.pos", bp7["n_positive"] == 12)
chk("paired.BP5.pos0", tot["categories"]["BP5"]["n_positive"] == 0 and tot["categories"]["BP5"]["n_negative"] == 12)
chk("paired.BP5.ci", f2(tot["categories"]["BP5"]["boot_ci_low_pp"]) == "-43.48" and f2(tot["categories"]["BP5"]["boot_ci_high_pp"]) == "-38.08")
chk("paired.BP3.q", f"{tot['categories']['BP3']['bh_q_wilcoxon']:.4f}" == "0.0180")
for cat in ["BP7", "BP5", "BP6", "BP1", "BP4"]:
    chk("paired.sign_p." + cat, f"{tot['categories'][cat]['sign_test_p']:.4f}" == "0.0005", tot["categories"][cat]["sign_test_p"])
    chk("paired.perm_p." + cat, tot["categories"][cat]["perm_mean_p"] < 0.001, tot["categories"][cat]["perm_mean_p"])
must("paired.sign_perm_text", "精确符号检验p均为0.0005，20,000次置换检验p均小于0.001")
must("paired.bp7_wilcox_text", "Wilcoxon p=0.0025，BH q=0.0040，bootstrap 95%区间38.91至57.78")
must("paired.bp5_ci_text", "BP5上肢−40.14（0对为正，q=0.0040，区间−43.48至−38.08）")

# 多元置换
chk("multi.stat", f"{mj['primary_exact_signflip']['observed_stat']:.2f}".replace(",", "") == "5489.28", mj["primary_exact_signflip"]["observed_stat"])
chk("multi.sign_patterns", mj["primary_exact_signflip"]["n_sign_patterns"] == 4096)
chk("multi.p", f"{mj['primary_exact_signflip']['exact_p']:.4f}" == "0.0005", mj["primary_exact_signflip"]["exact_p"])
chk("multi.unanimous", mj["unanimous_categories"] == ["BP1", "BP4", "BP5", "BP6", "BP7"], mj["unanimous_categories"])
must("multi.text", "8类均值向量平方和（5,489.28）的4,096种符号翻转精确多元置换检验p=0.0005")

# 17对 / 29对 / 2014 11对
for tag, path in [("comp90", j["paired_fat_minus_ge4"]["2024"]["comp90"]["TOTAL"]),
                  ("allvalid", j["paired_fat_minus_ge4"]["2024"]["all_valid"]["TOTAL"]),
                  ("y2014", j["paired_fat_minus_ge4"]["2014"]["main"]["TOTAL"])]:
    chk("paired.alt." + tag + ".np", path["n_pairs"] == {"comp90": 17, "allvalid": 29, "y2014": 11}[tag], path["n_pairs"])
exp17 = [f2(j["paired_fat_minus_ge4"]["2024"]["comp90"]["TOTAL"]["categories"][c]["median_pp"]) for c in ["BP7", "BP5", "BP1", "BP4"]]
exp29 = [f2(j["paired_fat_minus_ge4"]["2024"]["all_valid"]["TOTAL"]["categories"][c]["median_pp"]) for c in ["BP7", "BP5", "BP1", "BP4"]]
exp14 = [f2(j["paired_fat_minus_ge4"]["2014"]["main"]["TOTAL"]["categories"][c]["median_pp"]) for c in ["BP7", "BP5", "BP1", "BP4"]]
chk("paired.alt.vals17", [x.replace("-", "−") for x in exp17] == ["50.77", "−40.06", "14.11", "9.00"], exp17)
chk("paired.alt.vals29", [x.replace("-", "−") for x in exp29] == ["46.31", "−39.72", "14.91", "8.36"], exp29)
chk("paired.alt.vals14", ["39.69", "−40.03", "17.51", "14.80"] == [v.replace("-", "−") for v in exp14], exp14)
must("paired.alt.text", "BP7为50.77、46.31与39.69，BP5为−40.06、−39.72与−40.03，BP1为14.11、14.91与17.51，BP4为9.00、8.36与14.80")

# 行业层配对
pm24 = j["paired_fat_minus_ge4"]["2024"]["main"]
rep_inds = sorted([k for k, v in pm24.items() if k != "TOTAL" and v["n_pairs"] >= 10])
chk("paired.reportable_11", len(rep_inds) == 11, rep_inds)
nonrep = sorted([k for k, v in pm24.items() if k != "TOTAL" and v["n_pairs"] < 10])
chk("paired.nonreportable_10", len(nonrep) == 10, nonrep)
bp5_vals = [pm24[k]["categories"]["BP5"]["median_pp"] for k in rep_inds]
chk("paired.ind.bp5_range", f2(min(bp5_vals)) == "-54.24" and f2(max(bp5_vals)) == "-28.27", (min(bp5_vals), max(bp5_vals)))
chk("paired.ind.bp5_all_neg", all(pm24[k]["categories"]["BP5"]["median_pp"] < 0 for k in rep_inds))
bp7_pos = sum(1 for k in rep_inds if pm24[k]["categories"]["BP7"]["median_pp"] > 0)
chk("paired.ind.bp7_pos10", bp7_pos == 10, bp7_pos)
chk("paired.ind.bp7_I0", pm24["I"]["categories"]["BP7"]["median_pp"] == 0.0)
chk("paired.ind.bp7_M", f2(pm24["M"]["categories"]["BP7"]["median_pp"]) == "73.78")
chk("paired.ind.bp1_M", f2(pm24["M"]["categories"]["BP1"]["median_pp"]) == "-6.11")
chk("paired.ind.bp1_I", f2(pm24["I"]["categories"]["BP1"]["median_pp"]) == "30.33")
must("paired.ind.text", "BP5中位配对差在全部11个行业均为负（−54.24至−28.27），BP7有10个行业为正，范围为I住宿与餐饮的0.00%到M专业科技的73.78%，BP1为M的−6.11%到I的30.33%")
must("paired.ind.adequate", "A、C、F、G、H五行业行业FAT中位计数7至17起")
must("paired.ind.exploratory", "E、I、M、N、O、P六行业1至4起")

# ---------------- 6. 跨年变化 ----------------
ch = j["change_2014_2024"]["D_GE4"]["main"]["TOTAL"]
bp6c = ch["categories"]["BP6"]; bp2c = ch["categories"]["BP2"]
chk("change.BP6", f2(bp6c["median_pp"]) == "1.47" and bp6c["n_up"] == 18 and bp6c["n_down"] == 6, (bp6c["median_pp"], bp6c["n_up"], bp6c["n_down"]))
chk("change.BP6.pq", f"{bp6c['wilcoxon_p']:.4f}" == "0.0041" and f"{bp6c['bh_q_wilcoxon']:.4f}" == "0.0302", (bp6c["wilcoxon_p"], bp6c["bh_q_wilcoxon"]))
chk("change.BP2", f2(bp2c["median_pp"]) == "-0.20" and bp2c["n_up"] == 5 and bp2c["n_down"] == 19, (bp2c["median_pp"], bp2c["n_up"], bp2c["n_down"]))
chk("change.BP2.pq", f"{bp2c['wilcoxon_p']:.4f}" == "0.0076" and f"{bp2c['bh_q_wilcoxon']:.4f}" == "0.0302", (bp2c["wilcoxon_p"], bp2c["bh_q_wilcoxon"]))
must("change.text", "BP6下肢+1.47个百分点（18升6降，p=0.0041，q=0.0302）与BP2颈部−0.20（5升19降，p=0.0076，q=0.0302）")
chf = j["change_2014_2024"]["FAT"]["main"]["TOTAL"]
chk("change.FAT.np", chf["n_pairs"] == 10, chf["n_pairs"])
passed_f = [k for k, v in chf["categories"].items() if v["bh_q_wilcoxon"] < 0.05]
chk("change.FAT.none_passed", not passed_f, passed_f)
absmax_f = sorted([(k, v["median_pp"]) for k, v in chf["categories"].items()], key=lambda x: -abs(x[1]))[:2]
chk("change.FAT.absmax", [(k, f2(v)) for k, v in absmax_f] == [("BP4", "-6.23"), ("BP7", "5.00")], absmax_f)
must("change.FAT.text", "FAT的10对中无类别通过探索性BH校正，绝对值最大的BP4为−6.23与BP7为+5.00")

# ---------------- 7. 敏感性 ----------------
st = j["sensitivity"]
ths = ["0.8", "0.85", "0.9", "0.95"]
ns = [st["completeness_thresholds"][x]["D_GE4"]["TOTAL"]["n"] for x in ths]
chk("sens.comp.ns", ns == [27, 27, 27, 25], ns)
bp5s = [f2(st["completeness_thresholds"][x]["D_GE4"]["TOTAL"]["medians_pp"]["BP5"]) for x in ths]
chk("sens.comp.bp5", set(bp5s) == {"41.15"}, bp5s)
must("sens.comp.text", "完整度门槛0.80、0.85、0.90与0.95下2024年D_GE4主样本为27、27、27与25国，BP5恒为41.15%")
fat_np = [st["fat_count_thresholds"][x]["TOTAL"]["n_pairs"] for x in ["0", "10", "20", "30", "50"]]
chk("sens.fat.nps", fat_np == [17, 13, 12, 11, 9], fat_np)
bp7r = [st["fat_count_thresholds"][x]["TOTAL"]["paired_medians_pp"]["BP7"] for x in ["0", "10", "20", "30", "50"]]
bp5r = [st["fat_count_thresholds"][x]["TOTAL"]["paired_medians_pp"]["BP5"] for x in ["0", "10", "20", "30", "50"]]
chk("sens.fat.bp7r", f2(min(bp7r)) == "50.47" and f2(max(bp7r)) == "50.77", (min(bp7r), max(bp7r)))
chk("sens.fat.bp5r", f2(min(bp5r)) == "-40.74" and f2(max(bp5r)) == "-39.54", (min(bp5r), max(bp5r)))
must("sens.fat.text", "FAT计数门槛0、10、20、30与50起下配对数17、13、12、11与9，配对BP7中位50.47至50.77，BP5为−40.74至−39.54")
acc = []
def walkdiff(o):
    if isinstance(o, dict):
        if "sum_cls_medians_pp" in o and "total_medians_pp" in o:
            for k in o["sum_cls_medians_pp"]:
                acc.append(abs(o["sum_cls_medians_pp"][k] - o["total_medians_pp"][k]))
        for v in o.values():
            walkdiff(v)
walkdiff(st["denominator"])
chk("sens.denom.maxdiff", f2(max(acc)) == "2.27", max(acc))
must("sens.denom.text", "分母换为TOTAL后中位份额差额最大2.27个百分点")
eu = st["eu27_reference"]["2024"]
chk("sens.eu27.fatcomp", f"{eu['FAT']['TOTAL']['completeness']:.4f}" == "0.7336", eu["FAT"]["TOTAL"]["completeness"])
chk("sens.eu27.fatbp7", f2(eu["FAT"]["TOTAL"]["shares_pp"]["BP7"]) == "43.97", eu["FAT"]["TOTAL"]["shares_pp"]["BP7"])
must("sens.eu27.text", "EU27_2020官方汇总2024年FAT完整度仅0.7336、BP7 43.97%")
fi = st["flag_inclusion_2014"]
chk("sens.flag.D", f2(fi["D_GE4"]["TOTAL"]["excl_medians_pp"]["BP5"]) == "42.75" and f2(fi["D_GE4"]["TOTAL"]["incl_medians_pp"]["BP5"]) == "42.71")
chk("sens.flag.F", f2(fi["FAT"]["TOTAL"]["excl_medians_pp"]["BP7"]) == "42.65" and f2(fi["FAT"]["TOTAL"]["incl_medians_pp"]["BP7"]) == "41.67")
must("sens.flag.text", "D_GE4并入BE、EL与FR三国（25国增至28国），BP5从42.75%变为42.71%。FAT并入BE、EL与NL三国（12国增至15国），BP7从42.65%变为41.67%。NL与NO非致死完整度低于0.90，未并入")
bg = st["broad_groups"]["2024"]["D_GE4"]
chk("sens.broad.goods", bg["goods_A_F"]["n"] == 27 and f2(bg["goods_A_F"]["medians_pp"]["BP5"]) == "46.93", bg["goods_A_F"]["medians_pp"]["BP5"])
chk("sens.broad.services", bg["services_G_S"]["n"] == 25 and f2(bg["services_G_S"]["medians_pp"]["BP5"]) == "35.96", bg["services_G_S"]["medians_pp"]["BP5"])
chk("sens.broad.FAT", st["broad_groups"]["2024"]["FAT"]["goods_A_F"]["n"] == 5 and st["broad_groups"]["2024"]["FAT"]["services_G_S"]["n"] == 1)
must("sens.broad.text", "合并大类后D_GE4货物生产组BP5 46.93%，服务组35.96%，FAT合并组不可报告")

# ---------------- 8. 偏倚与缺失（面板复算） ----------------
sub = df[(df["year"] == 2024) & (df["severity"] == "D_GE4") & (df["nace_r2"] == "TOTAL") & (df["valid"] == 1)]
low = sub[sub["completeness"] < 0.90][["geo", "completeness", "UNK", "total"]]
vals = {r["geo"]: round(100 * r["completeness"], 1) for _, r in low.iterrows()}
chk("bias.low_completeness", vals == {"CH": 4.9, "NL": 73.4, "NO": 16.9}, vals)
unk = {r["geo"]: round(100 * r["UNK"] / r["total"], 1) for _, r in low.iterrows()}
chk("bias.unk_share", unk == {"CH": 95.1, "NL": 26.6, "NO": 83.1}, unk)
must("bias.low_text", "瑞士4.9%、荷兰73.4%与挪威16.9%")
must("bias.unk_text", "95.1%、26.6%与83.1%")
fat24 = j["sample_flow"]["2024"]["FAT"]["TOTAL"]
valid_countries_24 = [c for c in j["meta"]["countries"] if c not in fat24["zero_countries"] and c not in fat24["missing_countries"]]
chk("bias.fat_valid_29", len(valid_countries_24) == 29, len(valid_countries_24))
fat_not_main = sorted(set(valid_countries_24) - set(fat24["main_countries"]))
exp15 = ["BE", "CY", "CZ", "DK", "EE", "FR", "HR", "IS", "IT", "LU", "LV", "MT", "NO", "SE", "SI"]
chk("bias.fat_not_main", fat_not_main == exp15, fat_not_main)
must("bias.fat_not_main_text", "BE、CY、CZ、DK、EE、FR、HR、IS、IT、LU、LV、MT、NO、SE与SI")
chk("bias.uk_missing", sf24["D_GE4"]["TOTAL"]["missing_countries"] == ["UK"])
chk("bias.ie_zero", sf24["FAT"]["TOTAL"]["zero_countries"] == ["IE"])
must("bias.missing_text", "2024年英国缺失，爱尔兰FAT为全零行")

# ---------------- 9. 2014旗标流程 ----------------
chk("flags.2014_list", j["stage1_alignment"]["flag_countries"]["2014"] == ["BE", "EL", "FR", "NL", "NO"])
must("flow.text.flagflow", "5个b旗标国（BE、EL、FR、NL、NO）中，D_GE4达门槛的28国含BE、EL、FR，剔除后主样本25国，FAT达门槛的18国含BE、EL、NL，剔除后余15国，再剔除国家层FAT总数低于20起的CY、IS、MT，得主样本12国")

# ---------------- 10. 结论 ----------------
must("concl.key", "同国同年12对中全身与多处高于非致死端50.62个百分点，方向与2014年11对一致")


# ---------------- 11. v2 门 B 裁决落实断言 ----------------
# P1-1 FAT 行业归属
must("v2.p1_1", "其余15个有FAT数据的行业中，E、I、M、N、O、P六行业已在表3以†列示，只作探索性参考。B、D、J、K、L、Q、R、S、T九行业只列补充材料。U无FAT数据。")
# P1-2 flag inclusion by severity
must("v2.p1_2", "2014年按严重度纳入达标的旗标国后，D_GE4并入BE、EL与FR三国（25国增至28国），BP5从42.75%变为42.71%。FAT并入BE、EL与NL三国（12国增至15国），BP7从42.65%变为41.67%。NL与NO非致死完整度低于0.90，未并入")
# P1-3 discussion method reference paragraph
must("v2.p1_3", "对国内职业伤害监测，统计口径层面可参照将伤害部位按统一定义分类并单列未指明部位，构成表并列分母、有效报告单位数与完整度，严重度比较在同一报告单位集合内配对并报告区间估计[9-11]。上述提示不涉及对中国事故数据的推断。")
chk("v2.p1_3_no_old_claim", "说明致死端事故集中于高风险作业类型" not in t)
# P1-4 Mai wording
must("v2.p1_4", "麦秋苑等报道的盲目施救事故[13]提示关注有限空间等高风险作业与救援场景的致死风险")
chk("v2.p1_4_old_removed", "盲目施救案例[13]说明" not in t)
# P1-5 small paired sample in English abstract
chk("v2.p1_5", "small paired sample" in en)
# P1-6 exploratory BH in abstract, 3.4, discussion and conclusion
chk("v2.p1_6_zh_abs", "非致死跨年变化经探索性BH校正的为下肢1.47与颈部−0.20个百分点" in ab)
chk("v2.p1_6_en_abs", "exploratory Benjamini-Hochberg correction" in en)
chk("v2.p1_6_34", "FAT的10对中无类别通过探索性BH校正" in t and "D_GE4的24对经探索性BH校正通过的为" in t)
chk("v2.p1_6_concl", "跨年变化经探索性BH校正的为非致死下肢1.47与颈部−0.20个百分点" in t)
# P2-1 Table 3 note
must("v2.p2_1", "FAT主样本14国中瑞士与荷兰因非致死完整度4.9%与73.4%未入D_GE4主样本，故主配对为12对。")
# P2-2 English abstract extra categories
chk("v2.p2_2", "−31.99 for lower limbs and −2.94 for back" in en)
# P2-4 split sentence
chk("v2.p2_4", "全部有效30国前四为BP5 40.63%、BP6 31.71%、BP1 8.71%、BP3 6.14%。作为参照年，2014年主样本25国为" in t)
# P2-5 coding propensity in limitations
must("v2.p2_5", "各国对全身与多处等类别的编码倾向差异难以校正")
# v2 wordlike within 7000
chk("v2.wordlike_le7000", wordlike <= 7000 and wordlike == 6983, wordlike)

# ---------------- 汇总 ----------------
n_fail = len(fails)
out = {
    "manuscript": MS,
    "sha256": sha,
    "bytes": len(raw),
    "chars": len(t),
    "nonws": len(re.sub(r"\s", "", t)),
    "lines": len(t.splitlines()),
    "han": han,
    "tokens": tokens,
    "wordlike": wordlike,
    "title_han": title_han,
    "zh_abstract": {"han": ab_han, "tokens": ab_tok, "wordlike": ab_wl, "chars": ab_chars},
    "en_abstract_words": en_words,
    "refs": len(refs),
    "checks_total": len(checks),
    "checks_failed": n_fail,
    "pass": n_fail == 0,
    "fails": fails,
    "checks": checks,
}
open(OUT, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
print("checks:", len(checks), "failed:", n_fail, "pass:", n_fail == 0)
print("sha256", sha, "wordlike", wordlike, "han", han, "tokens", tokens, "abstract", ab_wl, ab_chars, "en_words", en_words)
if fails:
    for x in fails[:30]:
        print("FAIL:", x)
sys.exit(0 if n_fail == 0 else 1)
