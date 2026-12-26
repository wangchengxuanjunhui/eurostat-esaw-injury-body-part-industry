# -*- coding: utf-8 -*-
"""Build Manuscript_zh_v2_职业卫生与应急救援.md from v1 by applying Gate B v1 rulings.

v1 -> v2 changes:
- P1-1 3.2 FAT industry attribution (6 exploratory in Table 3, 9 supplement only, U no FAT data)
- P1-2 2014 flag-country sensitivity by severity (D_GE4 BE/EL/FR, FAT BE/EL/NL; NL/NO not in D_GE4)
- P1-3 Discussion method reference paragraph for OHER readers (non-inferential)
- P1-4 Mai Qiuyuan single-case wording softened
- P1-5 English abstract small paired sample limitation
- P1-6 exploratory BH wording in abstract, 3.4 and discussion/conclusion
- P2-1 Table 3 note: CH/NL low non-fatal completeness explains 14 fatal vs 12 pairs
- P2-2 English abstract adds BP6 -31.99 and BP3 -2.94
- P2-4 split all-valid vs 2014 sentence in 3.2
- P2-5 coding propensity in limitations
- Trims in discussion to stay within 7000 word-like limit
"""
import hashlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业"
V1 = BASE + r"\Manuscript_zh_v1_职业卫生与应急救援.md"
V2 = BASE + r"\Manuscript_zh_v2_职业卫生与应急救援.md"

t = open(V1, encoding="utf-8").read()

replacements = [
    # Header
    ("> 《职业卫生与应急救援》投稿稿 v1（匿名审稿正文版）",
     "> 《职业卫生与应急救援》投稿稿 v2（匿名审稿正文版，落实门 B v1 裁决）"),
    # P1-6 zh abstract exploratory BH
    ("非致死跨年变化经BH校正的为下肢1.47与颈部−0.20个百分点",
     "非致死跨年变化经探索性BH校正的为下肢1.47与颈部−0.20个百分点"),
    # P1-5 + P1-6 + P2-2 English abstract
    ("median fatal minus non-fatal differences were 50.62 percentage points for whole body and multiple sites (12/12 positive, exploratory q = 0.0040), −40.14 for upper limbs, 16.02 for head and 8.68 for torso and organs. The 11 pairs in 2014 showed the same directions. Non-fatal changes passed Benjamini-Hochberg correction for lower limbs (1.47) and neck (−0.20) percentage points, and only five industries had adequate fatal counts.",
     "median fatal minus non-fatal differences were 50.62 percentage points for whole body and multiple sites (12/12 positive, small paired sample, exploratory q = 0.0040), −40.14 for upper limbs, 16.02 for head, 8.68 for torso and organs, −31.99 for lower limbs and −2.94 for back. The 11 pairs in 2014 showed the same directions. Non-fatal changes passed exploratory Benjamini-Hochberg correction for lower limbs (1.47) and neck (−0.20) percentage points, and only five industries had adequate fatal counts."),
    # P2-4 split sentence
    ("全部有效30国前四为BP5 40.63%、BP6 31.71%、BP1 8.71%、BP3 6.14%，2014年主样本25国为BP5 42.75%、BP6 29.70%、BP1 8.25%、BP3 5.42%。",
     "全部有效30国前四为BP5 40.63%、BP6 31.71%、BP1 8.71%、BP3 6.14%。作为参照年，2014年主样本25国为BP5 42.75%、BP6 29.70%、BP1 8.25%、BP3 5.42%。"),
    # P1-1 FAT industry attribution
    ("其余15个行业中位计数1至4起，只列补充材料。",
     "其余15个有FAT数据的行业中，E、I、M、N、O、P六行业已在表3以†列示，只作探索性参考。B、D、J、K、L、Q、R、S、T九行业只列补充材料。U无FAT数据。"),
    # P2-1 Table 3 note
    ("可报告行业为主配对数不低于10的11个行业。† 为行业FAT中位计数1至4起、未达计数充足标准。",
     "FAT主样本14国中瑞士与荷兰因非致死完整度4.9%与73.4%未入D_GE4主样本，故主配对为12对。可报告行业为主配对数不低于10的11个行业。† 为行业FAT中位计数1至4起、未达计数充足标准。"),
    # P1-6 3.4 exploratory BH
    ("2014至2024年同国配对变化中，D_GE4的24对通过BH校正的为BP6下肢+1.47个百分点（18升6降，p=0.0041，q=0.0302）与BP2颈部−0.20（5升19降，p=0.0076，q=0.0302），其余6类未通过。FAT的10对中无类别通过BH校正，绝对值最大的BP4为−6.23与BP7为+5.00。",
     "2014至2024年同国配对变化中，D_GE4的24对经探索性BH校正通过的为BP6下肢+1.47个百分点（18升6降，p=0.0041，q=0.0302）与BP2颈部−0.20（5升19降，p=0.0076，q=0.0302），其余6类未通过。FAT的10对中无类别通过探索性BH校正，绝对值最大的BP4为−6.23与BP7为+5.00。"),
    # P1-2 flag-country sensitivity by severity
    ("2014年纳入5个旗标国后D_GE4 BP5从42.75%变为42.71%，FAT BP7从42.65%变为41.67%。",
     "2014年按严重度纳入达标的旗标国后，D_GE4并入BE、EL与FR三国（25国增至28国），BP5从42.75%变为42.71%。FAT并入BE、EL与NL三国（12国增至15国），BP7从42.65%变为41.67%。NL与NO非致死完整度低于0.90，未并入。"),
    # Trim discussion opening paragraph
    ("本文基于Eurostat ESAW表hsw_n2_06的2014与2024年数据，描述21个行业8类伤害部位构成与致死非致死严重度梯度。非致死端以四肢居首，13个行业以上肢为单独中位首位、7个以下肢为单独中位首位，致死端全身与多处与头部居前，同国同年12对与2014年11对方向一致。跨年变化经BH校正为下肢1.47与颈部−0.20个百分点，不作趋势推断与外推。",
     "本文基于Eurostat ESAW表hsw_n2_06的2014与2024年数据描述21个行业8类伤害部位构成与严重度梯度。非致死端以四肢居首，致死端全身与多处与头部居前，同国同年12对与2014年11对方向一致。跨年变化经探索性BH校正为下肢1.47与颈部−0.20个百分点，不作趋势推断与外推。"),
    # Trim discussion second paragraph + P1-4 wording
    ("构成方面，制造业、住宿餐饮、批发零售与建筑等非致死事故以上肢为首位，运输仓储、信息通信、金融保险、公共管理、教育、娱乐文化与家庭活动以下肢为首位。可能解释包括作业任务与暴露方式差异、编码习惯、上报完整度与行业内部职业构成差异。Mitrevska等报告EU-28建筑业2017年非致死上肢42.3%、致死全身与多处32.5%[4]，与本文2024年建筑业D_GE4上肢40.35%、下肢31.50%方向一致，Heimonen等[6]与Jeong[5]的单国或单行业差异亦与本文方向一致。晋良海与钟化雨的致因分析[10-11]与本文解剖谱互补。袁媛等报告我国急性职业中毒事件集中于制造业、批发零售业与建筑业并存在病死率差异[12]。杨春丽等报告有限空间事故集中于制造业与建筑业[14]，麦秋苑等的盲目施救案例[13]说明致死端事故集中于高风险作业类型。",
     "构成方面，制造业、住宿餐饮、批发零售与建筑等非致死事故以上肢为首位，运输仓储、信息通信、金融保险、公共管理与教育等以下肢为首位。可能解释包括作业任务、暴露方式、编码习惯、上报完整度与行业职业构成差异。Mitrevska等报告EU-28建筑业2017年非致死上肢42.3%、致死全身与多处32.5%[4]，与本文2024年建筑业D_GE4上肢40.35%、下肢31.50%方向一致，Heimonen等[6]与Jeong[5]的单国或单行业差异亦与本文方向一致。袁媛等报告我国急性职业中毒事件集中于制造业、批发零售业与建筑业并存在病死率差异[12]。杨春丽等报告有限空间事故集中于制造业与建筑业[14]，麦秋苑等报道的盲目施救事故[13]提示关注有限空间等高风险作业与救援场景的致死风险。"),
    # Trim discussion para 3 (reporting completeness duplicate) -- P1-3 old sentences handled below
    ("报告完整性方面，EU27_2020官方汇总2024年FAT完整度仅0.7336、BP7 43.97%，不能当作欧盟整体构成。2014年5国带b旗标，2020年28国带旗标使当年主样本仅1国，与2024年英国缺失共同限制跨年比较。",
     "EU27_2020官方汇总2024年FAT完整度仅0.7336，2014年5国与2020年28国带b旗标，2024年英国缺失，均限制跨年比较。"),
    # P1-3 remove old sentence from discussion para 3 (new paragraph added after limitations)
    ("国内事故统计多按事故类型、行业、致因与死亡人口组织[9-11]，跨体系比较前需对齐行业分类、报告单位与分母口径。对应所引国内研究，构成表宜并列分母定义、有效报告单位数、未指明部位比例与完整度，未上报与真实零值应分开单列，比较严重度前宜核对两严重度报告单位集合并作同单位配对[9-11]。上述建议不构成对中国事故数据的推断。",
     "国内事故统计多按事故类型、行业、致因与死亡人口组织[9-11]，跨体系比较前需对齐行业分类、报告单位与分母口径。"),
    # Trim limitations completeness sentence (already stated in 2.2) + P2-5 coding propensity + P1-3 new paragraph after limitations
    ("完整度门槛0.90对应未指明部位残差不超过10%，0.80至0.95与TOTAL分母作敏感性。2024年全国层主样本为D_GE4 27国、FAT 14国与主配对12对，2014年为25国、12国与11对，bootstrap百分位区间与秩检验近似受限。行业层FAT计数仅A、C、F、G、H五行业充足，其余只作探索性参考，配对数不足10的行业不进入结论。份额受8类合计100%约束，各类别不独立，n=12下逐类检验与BH q仅作描述性探索。该表不含年龄、性别、职业与事故机理，结果限主样本国家，不外推至欧洲整体。",
     "完整度门槛与TOTAL分母的敏感性见3.4。2024年全国层主样本为D_GE4 27国、FAT 14国与主配对12对，2014年为25国、12国与11对，bootstrap区间与秩检验近似受限。行业层FAT计数仅A、C、F、G、H五行业充足，其余只作探索性参考。份额受8类合计100%约束，各类别不独立，n=12下逐类检验与BH q仅作描述性探索，各国对全身与多处等类别的编码倾向差异难以校正。该表不含年龄、性别、职业与事故机理，结果限主样本国家，不外推至欧洲整体。\n\n对国内职业伤害监测，统计口径层面可参照将伤害部位按统一定义分类并单列未指明部位，构成表并列分母、有效报告单位数与完整度，严重度比较在同一报告单位集合内配对并报告区间估计[9-11]。上述提示不涉及对中国事故数据的推断。"),
    # P1-6 conclusion exploratory BH
    ("跨年变化经BH校正的为非致死下肢1.47与颈部−0.20个百分点",
     "跨年变化经探索性BH校正的为非致死下肢1.47与颈部−0.20个百分点"),
]

for old, new in replacements:
    n = t.count(old)
    if n != 1:
        print("COUNT ERROR", n, old[:60])
        sys.exit(1)
    t = t.replace(old, new)

open(V2, "w", encoding="utf-8", newline="\n").write(t)
raw = open(V2, "rb").read()
han = len(re.findall(r"[\u4e00-\u9fff]", t))
tokens = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", t))
print("bytes", len(raw), "chars", len(t), "nonws", len(re.sub(r"\s", "", t)))
print("sha256", hashlib.sha256(raw).hexdigest())
print("lines", len(t.splitlines()))
print("wordlike", han + tokens, "han", han, "tokens", tokens)
m = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", t, re.S)
ab = m.group(1)
print("zh_abstract wl", len(re.findall(r"[\u4e00-\u9fff]", ab)) + len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab)),
      "han", len(re.findall(r"[\u4e00-\u9fff]", ab)), "tok", len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab)), "chars", len(ab))
m = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", t, re.S)
en = m.group(1)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Objective|Methods|Results|Conclusions):\*\*", " ", en)))
print("en_abstract words", en_words)
