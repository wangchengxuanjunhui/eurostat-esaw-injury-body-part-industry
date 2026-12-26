# -*- coding: utf-8 -*-
"""由 v2 生成 round-013 候选 3 中文投稿稿 v3（回应门 B v2 复评 P0-3 与 P1 五项及可并入 P2）。"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
V2 = S3 / "Manuscript_zh_v2_安全与环境工程.md"
V3 = S3 / "Manuscript_zh_v3_安全与环境工程.md"

t = V2.read_text(encoding="utf-8")
checks = []


def rep(old, new, label):
    global t
    n = t.count(old)
    checks.append({"label": label, "count": n, "ok": n == 1})
    assert n == 1, f"{label}: expected 1 occurrence, got {n}"
    t = t.replace(old, new, 1)


rep(
    "> 中文投稿稿 v2（《安全与环境工程》，匿名审稿正文版，作者信息见单独作者信息页）",
    "> 中文投稿稿 v3（《安全与环境工程》，匿名审稿正文版，作者信息见单独作者信息页）",
    "header_version",
)

# ---------- 中文摘要 ----------
old_ab = t.split("## 摘要\n\n", 1)[1].split("\n\n**关键词：**", 1)[0]
new_ab = (
    "【目的】描述欧洲主样本国家职业事故伤害部位构成与严重度梯度。"
    "【方法】横断面分析Eurostat表hsw_n2_06，以8类部位合计为分母，按分析单元完整度不低于0.90与国家层致死总数不少于20起筛选主样本，"
    "比较2024年行业构成及同国同年配对差，2014年对照。"
    "【结果】2024年非致死全国层主样本27国，21个行业中13个以上肢单独居首、7个以下肢单独居首，另1个上下肢并列居首，"
    "上肢份额从娱乐文化业27.89%到制造业53.38%。致死主样本14国，同国同年12对中全身与多处50.62个百分点（12对全正，小样本）、"
    "上肢−40.14、头部16.02与躯干内脏8.68（探索性BH q=0.0040），2014年11对同向。"
    "跨年变化经BH校正的为下肢1.47与颈部−0.20个百分点，行业致死计数仅5行业充足。"
    "【结论】主样本内行业解剖谱与严重度梯度明显，致死端偏全身多处与头部，非致死端偏上下肢，不作趋势推断与外推。"
)
rep(old_ab, new_ab, "zh_abstract_v3")

# ---------- 英文摘要 ----------
old_en_methods = (
    "Main samples were restricted to reporting countries that met the decomposition completeness and country-level fatal-count criteria described below. "
    "Shares used the sum of the eight body-part categories as denominator. "
    "Non-fatal main samples required a decomposition completeness of at least 0.90 and no country-year flag, and fatal accidents additionally required at least 20 cases at the country level. "
    "Within-country-year paired differences between fatal and non-fatal shares were summarized by medians, country bootstrap 95% intervals with 2,000 resamples, two-sided Wilcoxon signed-rank tests and Benjamini-Hochberg correction across the eight categories. "
    "Because shares are constrained to sum to 100% and categories are not independent, q values are interpreted exploratorily."
)
new_en_methods = (
    "Main-sample selection operated at the analysis-unit level (country × year × industry × severity), with completeness evaluated on the TOTAL row for national estimates and on the specific industry row for industry estimates. "
    "Shares used the sum of the eight body-part categories as denominator. "
    "Non-fatal units required a decomposition completeness of at least 0.90 and no country-year flag, and fatal units additionally required at least 20 fatal cases at the country level, so industry-level analysis samples need not equal the national main sample. "
    "Within-country-year paired differences between fatal and non-fatal shares were summarized by medians, country bootstrap 95% intervals with 2,000 resamples, two-sided Wilcoxon signed-rank tests and Benjamini-Hochberg correction across the eight categories, with exact sign, permutation and multivariate sign-flip tests as small-sample and compositional sensitivity checks. "
    "Because shares are constrained to sum to 100% and categories are not independent, q values are interpreted exploratorily."
)
rep(old_en_methods, new_en_methods, "en_abstract_methods_unit")

old_en_res = (
    "In 2024 the non-fatal main sample included 27 countries. In 14 of 21 sections the upper limbs were the leading category and in 7 the lower limbs, with upper-limb median shares ranging from 27.89% in arts and recreation to 53.38% in manufacturing. "
    "The fatal main sample included 14 countries. In the 12 paired countries in 2024, the median fatal minus non-fatal difference was 50.62 percentage points for whole body and multiple sites (12 of 12 positive, exploratory q = 0.0040), −40.14 for upper limbs, 16.02 for head and 8.68 for trunk and viscera (all exploratory q = 0.0040). "
    "Directions were consistent in the 11 paired countries in 2014."
)
new_en_res = (
    "In 2024 the national non-fatal main sample included 27 countries. In 13 of 21 sections the upper limbs were the sole leading category, in 7 the lower limbs, and in 1 (electricity and gas supply) the two tied, with upper-limb median shares ranging from 27.89% in arts and recreation to 53.38% in manufacturing. "
    "The national fatal main sample included 14 countries. In the 12 paired countries in 2024 (a small sample), the median fatal minus non-fatal difference was 50.62 percentage points for whole body and multiple sites (12 of 12 positive, exploratory q = 0.0040), −40.14 for upper limbs, 16.02 for head and 8.68 for trunk and viscera (all exploratory q = 0.0040). "
    "Exact sign and permutation tests gave p < 0.001 for all categories with unanimous paired differences, and an exact multivariate sign-flip test across the eight categories gave p = 0.0005. "
    "Directions were consistent in the 11 paired countries in 2014."
)
rep(old_en_res, new_en_res, "en_abstract_results_v3")

# ---------- 引言 ----------
rep(
    "综上，现有文献缺少以hsw_n2_06为基础的30国21个行业8类伤害部位联合构成比较与同国同年严重度配对差，行业层致死计数过小的报告规则也缺少系统处理。本文以欧洲报告国家为对象，按完整度与国家层致死计数门槛构建主样本，以限制部分上报与小计数对构成比较的影响，结果仅代表主样本国家。本文使用该表描述2014年31国与2024年30国记录的致死与非致死职业事故伤害部位构成，估计同国同年致死减非致死配对差，并作完整度门槛、致死计数门槛、分母口径、EU27_2020汇总参照与2014年旗标国纳入的敏感性分析。",
    "综上，现有文献缺少以hsw_n2_06为基础的21个行业8类伤害部位联合构成比较与同国同年严重度配对差，行业层致死计数过小的报告规则也缺少系统处理。本文以欧洲报告国家为对象，以分析单元为筛选单位，按完整度与国家层致死计数门槛构建主样本，以限制部分上报与小计数对构成比较的影响，结果仅代表主样本国家。该表2014年覆盖31国、2024年覆盖30个报告国，本文报告全国层主样本（2014年D_GE4 25国、FAT 12国，2024年D_GE4 27国、FAT 14国）的致死与非致死职业事故伤害部位构成，估计同国同年致死减非致死配对差，并作完整度门槛、致死计数门槛、分母口径、EU27_2020汇总参照与2014年旗标国纳入的敏感性分析。",
    "intro_coverage_vs_main_sample",
)

# ---------- 2.1 ----------
rep(
    "分析单元为国家×年份×行业×严重度的事故计数汇总，全国层TOTAL与行业层NACE一级大类分别报告。",
    "分析单元为国家×年份×行业×严重度的事故计数汇总，全国层TOTAL与行业层NACE一级大类分别报告。完整度与主样本筛选均以分析单元为单位，全国层用TOTAL行，行业层用该行业行。",
    "methods_unit_definition",
)

# ---------- 2.2 ----------
old_p22 = t.split("### 2.2 样本构建与定义\n\n", 1)[1].split("\n\n### 2.3", 1)[0]
new_p22 = (
    "国家年有效指TOTAL大于0、sum_cls大于0且8个分类部位齐全。零值国指TOTAL有值而8类与OTH全为0，视为未上报而非零份额。"
    "主样本筛选以分析单元（国家×年份×行业×严重度）为单位，完整度用该单元8类合计除以该单元TOTAL，全国层用TOTAL行，行业层用该行业行，因此行业层分析样本国家可与全国层主样本不同。"
    "分析单元无状态旗标且完整度不低于0.90进入非致死主样本，致死主样本另要求国家层FAT总数不低于20起，该门槛用于降低小计数国家对中位数与秩检验的主导影响。"
    "0.90门槛对应未指明部位残差不超过10%，0.80与0.95门槛作敏感性。"
    "2014年BE、EL、FR、NL、NO五国带b旗标予以排除，纳入作敏感性。"
    "同国同年配对要求该年两严重度同时入对应分析单元的主样本，跨年配对要求2014与2024年均入同一严重度主样本。"
    "行业层结果分两类：主配对数不低于10的行业为可报告行业，主样本国家数不低于10且行业FAT中位计数不低于5的行业为计数充足行业，后者可作行业层FAT描述性解读，其余行业结果只作探索性参考。"
    "全国层主样本2024年为D_GE4 27国与FAT 14国，2014年为25国与12国，行业层各行业分析样本国家数见3.1节、表2注与补充表S1、S2。"
)
rep(old_p22, new_p22, "methods_sample_definition_v3")

# ---------- 2.3 ----------
rep(
    "份额受8类合计100%约束，各类别不独立，q值仅作探索性参考。",
    "份额受8类合计100%约束，各类别不独立，q值仅作探索性参考，并补精确符号检验、置换检验与8类配对差均值向量的符号翻转多元置换检验。",
    "methods_multivariate_note",
)

# ---------- 3.1 ----------
rep(
    "2024年英国缺失，D_GE4有效30国，完整度不低于0.90与主样本均为27国，完整度中位0.9937。2024年FAT有TOTAL数据30国，其中爱尔兰为全零行，有效29国，完整度不低于0.90为19国，国家层FAT总数不低于20起后主样本14国，完整度中位0.9755。",
    "2024年英国缺失，D_GE4有效30国，全国层完整度不低于0.90与主样本均为27国，完整度中位0.9937。2024年FAT有TOTAL数据30国，其中爱尔兰为全零行，有效29国，完整度不低于0.90为19国，国家层FAT总数不低于20起后全国层主样本14国，完整度中位0.9755。",
    "p31_national_sample_label",
)

old_p31_ind = (
    "2024年D_GE4行业层主样本国家数在17个行业为27至28国，J信息与通信25国、K金融与保险26国、T家庭活动12国、U境外组织14国。"
    "2024年FAT行业层主样本以A农林渔与O公共管理各16国最高，TOTAL、C制造、H运输仓储与N行政支持各14国，E供水与排水、F建筑与I住宿餐饮各13国，"
    "G批发零售与M专业科技各11国，B采矿、P教育与Q卫生社会工作各10国，D与S各9国、L 7国、J与R各6国、K与T各4国，U无FAT数据（补充表S2）。"
)
new_p31_ind = (
    "行业层分析样本按该行业分析单元完整度筛选，国家数可高于或低于全国层主样本。"
    "2024年D_GE4行业层分析样本在17个行业为27至28国，J信息与通信25国、K金融与保险26国、T家庭活动12国、U境外组织14国。"
    "其中A农林渔、F建筑与R娱乐文化为28国，较全国层主样本27国多荷兰，荷兰全国层D_GE4完整度0.7340低于0.90，A、F、R行业完整度分别为1.0000、0.9352与1.0000。"
    "2024年FAT行业层分析样本以A农林渔与O公共管理各16国最高，A行业较全国层主样本14国多丹麦与拉脱维亚，两国全国层FAT完整度0.6563与0.7600低于0.90，但A行业完整度均为1.0000，国家层FAT总数32与25起不低于20起。"
    "O行业较全国层主样本多捷克、丹麦与意大利，三国O行业完整度均为1.0000，国家层FAT总数70、32与482起，全国层主样本中的立陶宛因O行无有效值未入O行业样本。"
    "TOTAL、C制造、H运输仓储与N行政支持各14国，E供水与排水、F建筑与I住宿餐饮各13国，G批发零售与M专业科技各11国，B采矿、P教育与Q卫生社会工作各10国，D与S各9国、L 7国、J与R各6国、K与T各4国，U无FAT数据（补充表S2）。"
)
rep(old_p31_ind, new_p31_ind, "p31_industry_sample_explanation")

# ---------- 表1 注 ----------
rep(
    "注：D_GE4为非致死4天及以上缺勤事故，FAT为致死事故。完整度＝8类伤害部位合计除以官方TOTAL。零值国为TOTAL有值而8类与OTH全为0，不视为零份额。主样本与各国家名单见补充表S1。",
    "注：D_GE4为非致死4天及以上缺勤事故，FAT为致死事故。完整度＝8类伤害部位合计除以官方TOTAL。零值国为TOTAL有值而8类与OTH全为0，不视为零份额。表1国家数为全国层TOTAL分析单元口径的主样本，行业层按各行业分析单元完整度筛选，行业样本国家数可不同，见3.1节与表2注。主样本与各国家名单见补充表S1。",
    "table1_note_unit",
)

# ---------- 3.2 ----------
rep(
    "21个行业中14个以BP5上肢为中位首位，7个以BP6下肢为首位。以BP5为首的行业为A、B、C、D、E、F、G、I、L、M、N、Q、S、U，其中D电力与燃气BP5与BP6均为33.33%并列。",
    "21个行业中13个以BP5上肢为单独中位首位，7个以BP6下肢为单独中位首位，D电力与燃气BP5与BP6均为33.33%并列首位。以BP5单独为首的行业为A、B、C、E、F、G、I、L、M、N、Q、S、U。",
    "p32_leaders_v3",
)
rep(
    "以BP6下肢为首位的行业为H运输与仓储38.42%、J信息与通信33.33%、K金融与保险39.70%、O公共管理36.29%、P教育41.28%、R娱乐与文化46.21%、T家庭活动34.64%。",
    "以BP6单独为首的行业为H运输与仓储38.42%、J信息与通信33.33%、K金融与保险39.70%、O公共管理36.29%、P教育41.28%、R娱乐与文化46.21%、T家庭活动34.64%。",
    "p32_bp6_label",
)
rep(
    "T的主样本国家数由9国增至12国后首位由BP5变为BP6",
    "T的行业层分析样本国家数由9国增至12国后首位由BP5变为BP6",
    "p32_T_industry_sample_label",
)

# ---------- 表2 注 ----------
rep(
    "注：表中数值为跨国家中位数，单位为百分数，分母为BP1至BP7与OTH八类合计。n为进入主样本的国家数。D_GE4主样本要求完整度不低于0.90且国家年无旗标。",
    "注：表中数值为跨国家中位数，单位为百分数，分母为BP1至BP7与OTH八类合计。n为该行业D_GE4分析样本国家数，按该行业分析单元完整度不低于0.90且国家年无旗标筛选，与全国层主样本27国不必相同（A、F、R为28国，含荷兰）。",
    "table2_note_unit",
)

# ---------- 3.3 ----------
rep(
    "BP2颈部−0.08（6对为正，q=0.4101）与OTH其他部位0.00（5对为正，q=0.1773）。完整性不低于0.90的17对口径中",
    "BP2颈部−0.08（6对为正，q=0.4101）与OTH其他部位0.00（5对为正，q=0.1773）。对BP7、BP5、BP6、BP1与BP4五类12对符号一致的配对差，精确符号检验p均为0.0005，20,000次置换检验p均小于0.001。以8类配对差均值向量平方和（5,489.28）为统计量作全部4,096种符号翻转的精确多元置换检验，p=0.0005，提示8类构成整体差异不为零，但n=12下各项检验只反映样本内一致性，bootstrap百分位区间与秩检验近似受限。完整性不低于0.90的17对口径中",
    "p33_exact_tests_multivariate",
)

# ---------- 表3 注 ----------
rep(
    "行业FAT中位计数为2024年该行业主样本国家FAT计数的中位数",
    "行业FAT中位计数为2024年该行业分析样本国家FAT计数的中位数",
    "table3_note_industry_sample",
)
rep(
    "95%区间为2,000次国家重采样（种子20261226），p为双侧Wilcoxon检验。",
    "配对差95%区间与Wilcoxon p值见3.3节与图3，区间为2,000次国家重采样（种子20261226），q为8类内探索性BH校正。",
    "table3_note_interval_pointer",
)

# ---------- 讨论 ----------
rep(
    "2024年非致死主样本27国中，14个行业以上肢为中位首位、7个以下肢为首位，上肢份额从娱乐文化业27.89%到制造业53.38%。致死主样本14国中全身与多处与头部居前",
    "2024年非致死全国层主样本27国中，21个行业里13个以上肢为单独中位首位、7个以下肢为单独中位首位，D电力与燃气BP5与BP6并列首位，上肢份额从娱乐文化业27.89%到制造业53.38%。致死全国层主样本14国中全身与多处与头部居前",
    "discussion_leaders_v3",
)

rep(
    "可迁移的统计实践包括：在构成表中说明分母定义与有效报告单位数，将未上报与真实零值分开单列，同地区比较严重度时先核对报告单位集合，再作同单位配对并附完整性指标，对断序列旗标年份单独处理。",
    "据此提出三点可迁移的统计实践建议。其一，在构成表中说明分母定义与有效报告单位数，按行业报告单位数补齐分母并同步公布完整度，把未指明部位比例与有效报告单位数并列报告，使部分上报可被识别[13]。其二，将未上报与真实零值分开单列，对断序列旗标或口径调整年份单独标注，跨年比较前先核对同一报告单位集合[14]。其三，同地区比较严重度时先核对两严重度的报告单位集合，再作同单位配对并附完整性指标，避免把上报差异读成严重度差异[15]。上述建议只涉及统计口径与报告结构，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。",
    "discussion_china_checklist",
)

old_limits = t.split("本研究有局限。", 1)[1].split("\n\n## 5", 1)[0]
new_limits = (
    "作为公开汇总统计的生态学分析，存在生态学谬误风险，结果不能估计个体风险、发生率或因果效应，份额不等同于风险。"
    "完整度门槛0.90对应未指明部位残差不超过10%，门槛0.80至0.95与TOTAL分母作敏感性。"
    "2024年全国层主样本为D_GE4 27国、FAT 14国与主配对12对，2014年为25国、12国与11对，bootstrap百分位区间与秩检验近似受限。"
    "行业层分析样本按行业单元完整度筛选，国家数可与全国层不同（见3.1节），行业层FAT计数仅在A、C、F、G、H五行业充足，其余行业只作探索性参考，配对数不足10的行业不进入结论。"
    "份额受8类合计100%约束，各类别不独立且处于7维单纯形，逐类Wilcoxon检验与BH q仅作描述性探索，n=12下精确符号检验、置换检验与多元符号翻转检验（p=0.0005）只反映样本内一致性。"
    "该表不含年龄、性别、职业与事故机理，不能控制个体层混杂。"
    "本文无中国数据，引用国内研究仅作统计制度与行业事故研究背景对照，结果不外推到欧洲整体。"
    "未来可在个体层登记数据或与其他ESAW表联接后，按行业、职业与事故机理分层验证上述构成差异。"
)
rep(old_limits, new_limits, "discussion_limits_v3")

# ---------- 结论 ----------
rep(
    "2024年非致死主样本27国中，21个行业14个以上肢为中位首位、7个以下肢为首位，上肢份额从娱乐文化业27.89%到制造业53.38%。",
    "2024年非致死全国层主样本27国中，21个行业里13个以上肢为单独中位首位、7个以下肢为单独中位首位，D电力与燃气BP5与BP6并列首位，上肢份额从娱乐文化业27.89%到制造业53.38%。",
    "conclusion_leaders_v3",
)
rep(
    "报告事故构成宜说明分母、完整度门槛、零值国处理与配对口径。",
    "报告事故构成宜说明分母、分析单元完整度门槛、零值国处理与配对口径。",
    "conclusion_reporting_scope",
)

# ---------- 数据与代码可用性（P2-2 主分析脚本名） ----------
rep(
    "**数据与代码可用性：** Eurostat ESAW表hsw_n2_06（DOI：10.2908/HSW_N2_06）公开获取。分析脚本、衍生数据与结果文件见公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry 。",
    "**数据与代码可用性：** Eurostat ESAW表hsw_n2_06（DOI：10.2908/HSW_N2_06）公开获取。分析脚本、衍生数据与结果文件见公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry ，主分析脚本为 scripts/build_injury_industry_stage2.py。",
    "data_availability_main_script",
)

V3.write_text(t, encoding="utf-8")
raw = V3.read_bytes()
han = len(re.findall(r"[\u4e00-\u9fff]", t))
tokens = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", t))
ab = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", t, re.S).group(1)
ab_han = len(re.findall(r"[\u4e00-\u9fff]", ab))
ab_tok = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab))
en = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", t, re.S).group(1)
en_words = len(
    re.findall(
        r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*",
        re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", en),
    )
)
title = re.search(r"^# (.+)$", t, re.M).group(1)
title_han = len(re.findall(r"[\u4e00-\u9fff]", title))

result = {
    "v2": str(V2),
    "v3": str(V3),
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
(SRC / "build_manuscript_zh_v3_check.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps({k: v for k, v in result.items() if k != "checks"}, ensure_ascii=False, indent=2))
print(
    "ALL REPLACEMENTS OK:",
    all(c["ok"] for c in checks)
    and ab_han + ab_tok <= 300
    and en_words >= 300
    and title_han <= 25,
)
