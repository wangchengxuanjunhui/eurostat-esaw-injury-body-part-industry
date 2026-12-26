# -*- coding: utf-8 -*-
"""由 v3 生成 round-013 候选 3 中文投稿稿 v4（回应门 B v3 复评 P0-4、P0-5、P1 四项与可并入 P2）。"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
V3 = S3 / "Manuscript_zh_v3_安全与环境工程.md"
V4 = S3 / "Manuscript_zh_v4_安全与环境工程.md"

t = V3.read_text(encoding="utf-8")
checks = []


def rep(old, new, label):
    global t
    n = t.count(old)
    checks.append({"label": label, "count": n, "ok": n == 1})
    assert n == 1, f"{label}: expected 1 occurrence, got {n}"
    t = t.replace(old, new, 1)


rep(
    "> 中文投稿稿 v3（《安全与环境工程》，匿名审稿正文版，作者信息见单独作者信息页）",
    "> 中文投稿稿 v4（《安全与环境工程》，匿名审稿正文版，作者信息见单独作者信息页）",
    "header_version",
)

# ---------- 英文摘要（P2-1 压缩与 P2-2 非致死限定） ----------
old_en = t.split("## Abstract\n\n", 1)[1].split("\n\n**Keywords", 1)[0]
new_en = (
    "**Purpose:** Industry-specific body-part distributions describe the anatomical profile of recorded occupational accidents and its contrast between fatal and non-fatal outcomes. "
    "This study compares industry-specific profiles and the fatal versus non-fatal severity gradient in main-sample European countries in 2024, with 2014 as an exploratory comparison. "
    "**Methods:** In a cross-sectional descriptive design, Eurostat ESAW table hsw_n2_06 (DOI: 10.2908/HSW_N2_06) was analysed for 21 NACE Rev. 2 sections. "
    "Main-sample selection operated at the analysis-unit level (country × year × industry × severity), with completeness evaluated on the TOTAL row for national estimates and on the specific industry row for industry estimates. "
    "Shares used the sum of the eight body-part categories as denominator. "
    "Non-fatal units required completeness of at least 0.90 and no country-year flag, and fatal units also required at least 20 fatal cases at the country level, so industry-level analysis samples need not equal the national main sample. "
    "Within-country-year paired differences were summarized by medians, country bootstrap 95% intervals (2,000 resamples), Wilcoxon signed-rank tests and Benjamini-Hochberg correction across the eight categories, with exact sign, permutation and multivariate sign-flip tests as sensitivity checks. "
    "Because shares sum to 100% and categories are not independent, q values are interpreted exploratorily. "
    "**Results:** In 2024 the national non-fatal main sample included 27 countries. "
    "In 13 of 21 sections the upper limbs were the sole leading category, in 7 the lower limbs, and in 1 (electricity and gas supply) the two tied, with upper-limb median shares from 27.89% to 53.38%. "
    "The national fatal main sample included 14 countries. "
    "In the 12 paired countries in 2024 (a small sample), the median fatal minus non-fatal difference was 50.62 percentage points for whole body and multiple sites (12 of 12 positive, exploratory q = 0.0040), −40.14 for upper limbs, 16.02 for head and 8.68 for trunk and viscera (all exploratory q = 0.0040). "
    "Exact sign and permutation tests gave p < 0.001 for the five categories with unanimous differences, and an exact multivariate sign-flip test gave p = 0.0005. "
    "Directions were consistent in the 11 paired countries in 2014. "
    "Two non-fatal changes passed Benjamini-Hochberg correction, lower limbs +1.47 and neck −0.20 percentage points, and fatal counts were sufficient in five sections. "
    "**Conclusions:** Industry-specific anatomical profiles and severity gradients were evident in the main-sample countries, with fatal accidents concentrated in whole-body and head injuries and non-fatal accidents in upper and lower limb injuries. "
    "Results are restricted to main-sample countries without trend inference or extrapolation."
)
rep(old_en, new_en, "en_abstract_v4")

# ---------- 3.1 P0-4 2014 样本流分步计数 ----------
rep(
    "表1汇总样本流与完整度。2014年31国D_GE4与FAT全部有效，完整度不低于0.90分别为28国与18国，排除5个b旗标国后D_GE4主样本25国、FAT主样本12国，完整度中位0.9945与0.9362。",
    "表1汇总样本流与完整度。2014年31国D_GE4与FAT全部有效，完整度不低于0.90分别为28国与18国。"
    "2014年带b旗标的国家为BE、EL、FR、NL、NO五国，其中D_GE4完整度不低于0.90的28国中含BE、EL、FR三国，剔除后主样本25国，NL与NO完整度低于0.90未进入该计数。"
    "FAT完整度不低于0.90的18国中含BE、EL、NL三国，剔除后余15国，再按国家层FAT总数不低于20起剔除CY、IS、MT三国，得主样本12国。"
    "2014年D_GE4与FAT完整度中位0.9945与0.9362。",
    "p31_2014_stepwise",
)

# ---------- 3.1 P1-3 配对 n 可小于单严重度分析样本数 ----------
rep(
    "2024年同国同年主配对12对（AT、BG、DE、EL、ES、FI、HU、LT、PL、PT、RO、SK），2014年11对（AT、BG、DE、ES、FI、IE、LT、PL、PT、RO、SI）。",
    "2024年同国同年主配对12对（AT、BG、DE、EL、ES、FI、HU、LT、PL、PT、RO、SK），2014年11对（AT、BG、DE、ES、FI、IE、LT、PL、PT、RO、SI）。"
    "同国同年配对要求该年两严重度同时进入对应行业分析单元的主样本，单严重度未入样本的国家不能配对，因此行业层配对数可小于该行业单严重度分析样本国家数，如2024年FAT行业A与O的分析样本各16国而主配对数分别为15对与14对。",
    "p31_pair_n_vs_sample",
)

# ---------- 表2 注 P1-2 中位数之和不等于 100% ----------
rep(
    "未单列的BP2颈部与OTH其他部位在21个行业中的中位份额分别为0.00%至2.15%与0.00%至0.27%，均未居各行业首位。",
    "未单列的BP2颈部与OTH其他部位在21个行业中的中位份额分别为0.00%至2.15%与0.00%至0.27%，均未居各行业首位。"
    "表2为跨国家中位数，分项中位数之和不等于100%，不表示各国份额加总，仅用于国别间比较。",
    "table2_note_median_sum",
)

# ---------- 表3 注 P1-3 ----------
rep(
    "配对数不足10的行业、2014年对照、全部8类结果与p值见补充表S4。",
    "同国同年配对要求该年两严重度同时进入对应行业分析单元主样本，配对n可小于该行业单严重度分析样本国家数。"
    "配对数不足10的行业、2014年对照、全部8类结果与p值见补充表S4。",
    "table3_note_pair_n",
)

# ---------- 讨论 P1-4 中国关联与统计实践衔接 ----------
old_cn = (
    "据此提出三点可迁移的统计实践建议。"
    "其一，在构成表中说明分母定义与有效报告单位数，按行业报告单位数补齐分母并同步公布完整度，把未指明部位比例与有效报告单位数并列报告，使部分上报可被识别[13]。"
    "其二，将未上报与真实零值分开单列，对断序列旗标或口径调整年份单独标注，跨年比较前先核对同一报告单位集合[14]。"
    "其三，同地区比较严重度时先核对两严重度的报告单位集合，再作同单位配对并附完整性指标，避免把上报差异读成严重度差异[15]。"
    "上述建议只涉及统计口径与报告结构，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。"
)
new_cn = (
    "据此提出三点可迁移的统计实践建议。"
    "其一，在构成表中说明分母定义与有效报告单位数，按行业报告单位数补齐分母并同步公布完整度，把未指明部位比例与有效报告单位数并列报告，使部分上报可被识别[13]。"
    "国内事故灾难统计以死亡人口为对象分析长期时空分布并提出统计制度完善建议[13]，其年度统计资料可按上述字段核对分母口径、报告单位数与缺失处理。"
    "其二，将未上报与真实零值分开单列，对断序列旗标或口径调整年份单独标注，跨年比较前先核对同一报告单位集合[14]。"
    "建筑工程施工事故调查报告的致因共现分析表明，调查报告文本按事故经过、原因与伤亡信息组织[14]，按年度汇编比较前需核对报告期与口径变化。"
    "其三，同地区比较严重度时先核对两严重度的报告单位集合，再作同单位配对并附完整性指标，避免把上报差异读成严重度差异[15]。"
    "流程行业事故致因与事故等级、事故类型及行业的对应分析表明，事故等级与行业维度可交叉核查[15]，按严重度分层比较时同样需说明各层报告单位是否一致。"
    "上述建议只涉及统计口径与报告结构，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。"
)
rep(old_cn, new_cn, "discussion_china_mapping")

# ---------- 4 时间比较段：与 3.1 分步计数口径一致 ----------
rep(
    "时间比较方面，2014与2024年为两个横断面。2014年排除5个b旗标国后主样本仅25国，2024年缺英国，中间年份存在b旗标且2020年断点。",
    "时间比较方面，2014与2024年为两个横断面。2014年5国带b旗标，其中D_GE4达完整度门槛的3国被剔除，主样本仅25国，2024年缺英国，中间年份存在b旗标且2020年断点。",
    "discussion_time_flags",
)

# ---------- 声明 P0-5 匿名稿隐去可识别身份的仓库链接 ----------
rep(
    "**数据与代码可用性：** Eurostat ESAW表hsw_n2_06（DOI：10.2908/HSW_N2_06）公开获取。分析脚本、衍生数据与结果文件见公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry ，主分析脚本为 scripts/build_injury_industry_stage2.py。",
    "**数据与代码可用性：** Eurostat ESAW表hsw_n2_06（DOI：10.2908/HSW_N2_06）公开获取。分析脚本、衍生数据与结果文件存放于公开仓库，为匿名审稿正文版此处隐去仓库链接，完整链接与作者信息见单独作者信息页并在投稿系统填写，主分析脚本为 scripts/build_injury_industry_stage2.py。",
    "data_availability_anonymous",
)

V4.write_text(t, encoding="utf-8")
raw = V4.read_bytes()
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
    "v3": str(V3),
    "v4": str(V4),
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
    "identity_tokens_in_manuscript": {
        k: (k in t) for k in ["wangchengxuanjunhui", "github.com", "王呈瑄", "cumt", "ORCID", "16263597"]
    },
}
(SRC / "build_manuscript_zh_v4_check.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps({k: v for k, v in result.items() if k != "checks"}, ensure_ascii=False, indent=2))
print(
    "ALL REPLACEMENTS OK:",
    all(c["ok"] for c in checks)
    and ab_han + ab_tok <= 300
    and en_words >= 300
    and en_words < 441
    and title_han <= 25
    and not any(result["identity_tokens_in_manuscript"].values()),
)
