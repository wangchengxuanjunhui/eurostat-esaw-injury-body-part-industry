# -*- coding: utf-8 -*-
"""由 v1 生成 round-013 候选 3 中文投稿稿 v2（回应门 B 初评 P0 两项与 P1 五项文本修订）。"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
V1 = S3 / "Manuscript_zh_v1_安全与环境工程.md"
V2 = S3 / "Manuscript_zh_v2_安全与环境工程.md"

t = V1.read_text(encoding="utf-8")
checks = []


def rep(old, new, label):
    global t
    n = t.count(old)
    checks.append({"label": label, "count": n, "ok": n == 1})
    assert n == 1, f"{label}: expected 1 occurrence, got {n}"
    t = t.replace(old, new, 1)


rep(
    "> 中文投稿稿 v1（《安全与环境工程》，匿名审稿正文版，作者信息见单独作者信息页）",
    "> 中文投稿稿 v2（《安全与环境工程》，匿名审稿正文版，作者信息见单独作者信息页）",
    "header_version",
)

rep(
    "# 欧洲职业事故行业伤害部位联合剖面与严重度梯度",
    "# 欧洲主样本国家职业事故行业伤害部位构成与严重度梯度",
    "title_narrowed",
)
# check title length <=25 Chinese chars
title = re.search(r"^# (.+)$", t, re.M).group(1)
title_han = len(re.findall(r"[\u4e00-\u9fff]", title))
checks.append({"label": "title_han", "count": title_han, "ok": title_han <= 25})

old_ab = "【目的】描述欧洲职业事故行业伤害部位构成与致死非致死严重度梯度。【方法】分析Eurostat表hsw_n2_06，以8类伤害部位合计为分母，按完整度不低于0.90与国家层致死总数不少于20起筛选主样本，比较2024年30国21个行业构成及同国同年致死减非致死配对差，2014年对照。【结果】2024年非致死主样本27国，14个行业以上肢为首位、7个以下肢为首位，上肢份额从文体娱乐业27.89%到制造业53.38%。致死主样本14国，同国同年12对主配对中全身与多处50.62个百分点（12对全正）、上肢−40.14、头部16.02与躯干内脏8.68（q=0.0040），2014年11对同向。跨年变化通过BH校正的为非致死下肢1.47与颈部−0.20个百分点，行业层致死计数仅5行业充足。【结论】主样本内行业解剖谱与严重度梯度明显，致死端集中于全身多处与头部，非致死端集中于上下肢，两期国家集合不同，不作趋势推断与外推。"
new_ab = "【目的】描述欧洲主样本国家职业事故伤害部位构成与严重度梯度。【方法】横断面分析Eurostat表hsw_n2_06，以8类伤害部位合计为分母，按完整度不低于0.90与国家致死总数不少于20起筛选主样本，比较2024年21个行业构成及同国同年严重度配对差，2014年对照。【结果】2024年非致死主样本27国，14个行业以上肢为首位、7个以下肢为首位，上肢份额从文体娱乐业27.89%到制造业53.38%。致死主样本14国，同国同年12对中全身与多处50.62个百分点（12对全正）、上肢−40.14、头部16.02与躯干内脏8.68（探索性BH q=0.0040），2014年11对同向。跨年变化通过BH校正的为非致死下肢1.47与颈部−0.20个百分点，行业层致死计数仅5行业充足。【结论】主样本内行业解剖谱与严重度梯度明显，致死端集中于全身多处与头部，非致死端集中于上下肢，两期国家集合不同，不作趋势推断与外推。"
rep(old_ab, new_ab, "zh_abstract_v2")

old_en_start = "This study describes industry-specific body-part profiles and the fatal versus non-fatal severity gradient in European countries in 2024, with 2014 as an exploratory comparison. **Methods:** Eurostat ESAW table hsw_n2_06 (DOI: 10.2908/HSW_N2_06) was analysed for 30 countries and 21 NACE Rev. 2 sections. Shares used the sum of the eight body-part categories as denominator."
new_en_start = "This study describes industry-specific body-part profiles and the fatal versus non-fatal severity gradient in main-sample European countries in 2024, with 2014 as an exploratory comparison. **Methods:** In a cross-sectional descriptive design, Eurostat ESAW table hsw_n2_06 (DOI: 10.2908/HSW_N2_06) was analysed for 21 NACE Rev. 2 sections. Main samples were restricted to reporting countries that met the decomposition completeness and country-level fatal-count criteria described below. Shares used the sum of the eight body-part categories as denominator."
rep(old_en_start, new_en_start, "en_abstract_methods_scope")

old_en_q = "two-sided Wilcoxon signed-rank tests and Benjamini-Hochberg correction across the eight categories. **Results:**"
new_en_q = "two-sided Wilcoxon signed-rank tests and Benjamini-Hochberg correction across the eight categories. Because shares are constrained to sum to 100% and categories are not independent, q values are interpreted exploratorily. **Results:**"
rep(old_en_q, new_en_q, "en_abstract_composition_caveat")

rep(
    "(12 of 12 positive, q = 0.0040), −40.14 for upper limbs, 16.02 for head and 8.68 for trunk and viscera (all q = 0.0040).",
    "(12 of 12 positive, exploratory q = 0.0040), −40.14 for upper limbs, 16.02 for head and 8.68 for trunk and viscera (all exploratory q = 0.0040).",
    "en_abstract_q_exploratory",
)

rep(
    "行业层致死计数过小的报告规则也缺少系统处理。本文使用该表描述2014年31国与2024年30国记录的",
    "行业层致死计数过小的报告规则也缺少系统处理。本文以欧洲报告国家为对象，按完整度与国家层致死计数门槛构建主样本，以限制部分上报与小计数对构成比较的影响，结果仅代表主样本国家。本文使用该表描述2014年31国与2024年30国记录的",
    "intro_main_sample_rationale",
)

rep(
    "分析取全部国家、两个严重度与NACE Rev.2一级行业大类（TOTAL与A至U共22类），单元为事故计数。",
    "分析取全部国家、两个严重度与NACE Rev.2一级行业大类（TOTAL与A至U共22类），分析单元为国家×年份×行业×严重度的事故计数汇总，全国层TOTAL与行业层NACE一级大类分别报告。",
    "methods_analysis_unit",
)

rep(
    "致死主样本另要求国家层FAT总数不低于20起。0.80与0.95门槛作敏感性。",
    "致死主样本另要求国家层FAT总数不低于20起，该门槛用于降低小计数国家对中位数与秩检验的主导影响。0.80与0.95门槛作敏感性。",
    "methods_fat_threshold_reason",
)

rep(
    "T主样本国家数12、U为14，样本量较小，结果只作描述。",
    "T主样本国家数12、U为14，样本量较小，结果只作描述。未单列的BP2颈部与OTH其他部位在21个行业中的中位份额分别为0.00%至2.15%与0.00%至0.27%，均未居各行业首位。",
    "table2_note_omitted_categories",
)

rep(
    "I、M、N、O、P五行业行业FAT中位计数1至3.5起，行业层配对差只作探索性参考。",
    "E、I、M、N、O、P六行业行业FAT中位计数1至4起，未达计数充足标准，行业层配对差只作探索性参考。",
    "p33_exploratory_six",
)

head, sep, tail = t.partition("### 表3 2024年同国同年致死减非致死配对差")
assert sep
table3_end = tail.find("\n\n注：配对差")
assert table3_end > 0
block = tail[:table3_end]
for ind in ["E 供水与排水", "I 住宿餐饮", "M 专业科技", "N 行政支持", "O 公共管理", "P 教育"]:
    old = f"| {ind} | "
    new = f"| {ind}† | "
    n = block.count(old)
    checks.append({"label": "table3_mark_" + ind.split()[0], "count": n, "ok": n == 1})
    assert n == 1, f"table3_mark_{ind}: got {n}"
    block = block.replace(old, new, 1)
t = head + sep + block + tail[table3_end:]

rep(
    "A、C、F、G、H五行业计数充足（中位7至17起），其余五行业只作探索性参考。全国层BP7、BP5、BP1、BP4与BP6的BH q均为0.0040",
    "A、C、F、G、H五行业计数充足（中位7至17起），E、I、M、N、O、P六行业行业FAT中位计数1至4起，未达计数充足标准，只作探索性参考（†）。全国层BP7、BP5、BP1、BP4与BP6的BH q均为0.0040",
    "table3_note_six",
)

rep(
    "李悦等指出事故统计口径与统计制度对防控决策有重要作用[13]。可迁移的统计实践包括：",
    "李悦等指出事故统计口径与统计制度对防控决策有重要作用[13]。与ESAW将伤害部位作为独立编码变量并在汇总表中单列分类计数的做法不同，国内事故统计与事故调查报告多按事故类型、行业、致因与死亡人口组织[13-15]，伤害部位并非统一的必报字段，两者不能直接当作同一指标比较，跨体系比较前需先对齐行业分类、报告单位与分母口径。本文选取欧洲报告国家中满足完整度与国家层致死计数门槛的主样本，而不纳入全部报告国，以降低部分上报与小计数对跨国构成比较的干扰，代价是纳入国家数减少且结果不可外推到欧洲整体。可迁移的统计实践包括：",
    "discussion_china_statistics_comparison",
)

rep(
    "**数据与代码可用性：** Eurostat ESAW表hsw_n2_06（DOI：10.2908/HSW_N2_06）公开获取。分析脚本、衍生数据与结果文件将在投稿时于公开仓库提供。",
    "**数据与代码可用性：** Eurostat ESAW表hsw_n2_06（DOI：10.2908/HSW_N2_06）公开获取。分析脚本、衍生数据与结果文件见公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry 。",
    "data_availability_repo_link",
)

V2.write_text(t, encoding="utf-8")
raw = V2.read_bytes()
han = len(re.findall(r"[\u4e00-\u9fff]", t))
tokens = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", t))
ab = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", t, re.S).group(1)
ab_han = len(re.findall(r"[\u4e00-\u9fff]", ab))
ab_tok = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab))
en = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", t, re.S).group(1)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", en)))

result = {
    "v1": str(V1),
    "v2": str(V2),
    "lines": len(t.splitlines()),
    "bytes": len(raw),
    "chars": len(t),
    "nonws": len(re.sub(r"\s", "", t)),
    "wordlike": han + tokens,
    "han": han,
    "tokens": tokens,
    "sha256": hashlib.sha256(raw).hexdigest(),
    "title": title,
    "title_han": title_han,
    "zh_abstract_han": ab_han,
    "zh_abstract_tok": ab_tok,
    "zh_abstract_wordlike": ab_han + ab_tok,
    "en_abstract_words": en_words,
    "n_replacements": len(checks),
    "checks": checks,
}
(SRC / "build_manuscript_zh_v2_check.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: v for k, v in result.items() if k != "checks"}, ensure_ascii=False, indent=2))
print("ALL REPLACEMENTS OK:", all(c["ok"] for c in checks) and ab_han + ab_tok <= 300 and en_words >= 300 and title_han <= 25)
