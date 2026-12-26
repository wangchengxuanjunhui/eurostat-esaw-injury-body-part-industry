# -*- coding: utf-8 -*-
"""由 check_numbers_zh_v4.py 生成 check_numbers_zh_v5.py（更新 v5 规格、替换修订后文本断言、追加 v5 专项断言）。"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_injury_industry\stage3")
V4 = SRC / "check_numbers_zh_v4.py"
V5 = SRC / "check_numbers_zh_v5.py"

t = V4.read_text(encoding="utf-8")


def rep(old, new, label):
    global t
    n = t.count(old)
    assert n == 1, f"{label}: expected 1, got {n}"
    t = t.replace(old, new, 1)


assert t.count("Manuscript_zh_v4_安全与环境工程.md") == 2
t = t.replace("Manuscript_zh_v4_安全与环境工程.md", "Manuscript_zh_v5_安全与环境工程.md")
assert t.count("check_numbers_zh_v4_result.json") == 2
t = t.replace("check_numbers_zh_v4_result.json", "check_numbers_zh_v5_result.json")

rep('chk("spec.sha256", sha == "723369d37e4913d18a70435537a1885ca0659ca17a5a026fd6b25103a1ef8598", sha)',
    'chk("spec.sha256", sha == "062bd855d07f6b09e258c85d9b644a292c124d33f0dd7744c41e20e928bfa495", sha)', "sha")
rep('chk("spec.bytes", len(raw) == 43123, len(raw))', 'chk("spec.bytes", len(raw) == 42390, len(raw))', "bytes")
rep('chk("spec.chars", len(t) == 24456, len(t))', 'chk("spec.chars", len(t) == 24211, len(t))', "chars")
rep('chk("spec.nonws", len(re.sub(r"\\s", "", t)) == 22389, len(re.sub(r"\\s", "", t)))',
    'chk("spec.nonws", len(re.sub(r"\\s", "", t)) == 22144, len(re.sub(r"\\s", "", t)))', "nonws")
rep('chk("spec.wordlike", han + tokens == 11151, han + tokens)', 'chk("spec.wordlike", han + tokens == 10923, han + tokens)', "wordlike")
rep('chk("spec.zh_abstract.han265", ab_han == 265, ab_han)', 'chk("spec.zh_abstract.han267", ab_han == 267, ab_han)', "ab_han")
rep('chk("spec.zh_abstract.wordlike298", ab_han + ab_tok == 298, ab_han + ab_tok)',
    'chk("spec.zh_abstract.wordlike300", ab_han + ab_tok == 300, ab_han + ab_tok)', "ab_wl")

rep('for name in ["李悦", "晋良海", "钟化雨"]:\n    chk("spec.selfcite." + name, len(re.findall(name, re.sub(r"\\s", "", t))) == 3, len(re.findall(name, re.sub(r"\\s", "", t))))',
    'for name, exp_n in [("李悦", 3), ("晋良海", 4), ("钟化雨", 4)]:\n    chk("spec.selfcite." + name, len(re.findall(name, re.sub(r"\\s", "", t))) == exp_n, len(re.findall(name, re.sub(r"\\s", "", t))))',
    "selfcite")

# ---- P1-1 / P1-5 文本断言更新 ----
rep('need("v3.p1_1.zh_abstract", "21个行业中13个以上肢单独居首、7个以下肢单独居首，另1个上下肢并列居首")',
    'need("v3.p1_1.zh_abstract", "21个行业中13个以上肢单独居首、7个以下肢单独居首，1个上下肢并列居首")',
    "zh_abstract_tie")

rep('need("v3.p1_3.item1", "其一，在构成表中说明分母定义与有效报告单位数，按行业报告单位数补齐分母并同步公布完整度，把未指明部位比例与有效报告单位数并列报告，使部分上报可被识别[13]。")',
    'need("v3.p1_3.item1", "其一，在构成表中并列分母定义、有效报告单位数、未指明部位比例与完整度，使部分上报可被识别，对应李悦等基于事故灾难死亡人口时空分布提出的统计制度完善建议[13]。")',
    "item1")
rep('need("v3.p1_3.item2", "其二，将未上报与真实零值分开单列，对断序列旗标或口径调整年份单独标注，跨年比较前先核对同一报告单位集合[14]。")',
    'need("v3.p1_3.item2", "其二，将未上报与真实零值分开单列，对断序列旗标或口径调整年份单独标注，跨年比较前核对同一报告单位集合，对应晋良海等按事故经过、原因与伤亡信息组织的施工事故调查报告文本[14]。")',
    "item2")
rep('need("v3.p1_3.item3", "其三，同地区比较严重度时先核对两严重度的报告单位集合，再作同单位配对并附完整性指标，避免把上报差异读成严重度差异[15]。")',
    'need("v3.p1_3.item3", "其三，比较严重度前先核对两严重度的报告单位集合，再作同单位配对并附完整性指标，对应钟化雨等对流程行业事故致因与事故等级、事故类型及行业的对应分析[15]。")',
    "item3")
rep('need("v3.p1_3.scope", "上述建议只涉及统计口径与报告结构，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。")',
    'need("v3.p1_3.scope", "上述三点只作为统计口径与报告结构的方法参照，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。")',
    "scope")

# ---- v4 P1-4 四条旧断言替换为 v5 断言 ----
rep('need("v4.p1_4.zh13", "国内事故灾难统计以死亡人口为对象分析长期时空分布并提出统计制度完善建议[13]，其年度统计资料可按上述字段核对分母口径、报告单位数与缺失处理。")\n'
    'need("v4.p1_4.zh14", "建筑工程施工事故调查报告的致因共现分析表明，调查报告文本按事故经过、原因与伤亡信息组织[14]，按年度汇编比较前需核对报告期与口径变化。")\n'
    'need("v4.p1_4.zh15", "流程行业事故致因与事故等级、事故类型及行业的对应分析表明，事故等级与行业维度可交叉核查[15]，按严重度分层比较时同样需说明各层报告单位是否一致。")\n'
    'need("v4.p1_4.scope_kept", "上述建议只涉及统计口径与报告结构，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。")',
    'need("v5.p1_5.item1", "其一，在构成表中并列分母定义、有效报告单位数、未指明部位比例与完整度，使部分上报可被识别，对应李悦等基于事故灾难死亡人口时空分布提出的统计制度完善建议[13]。")\n'
    'need("v5.p1_5.item2", "其二，将未上报与真实零值分开单列，对断序列旗标或口径调整年份单独标注，跨年比较前核对同一报告单位集合，对应晋良海等按事故经过、原因与伤亡信息组织的施工事故调查报告文本[14]。")\n'
    'need("v5.p1_5.item3", "其三，比较严重度前先核对两严重度的报告单位集合，再作同单位配对并附完整性指标，对应钟化雨等对流程行业事故致因与事故等级、事故类型及行业的对应分析[15]。")\n'
    'need("v5.p1_5.scope", "上述三点只作为统计口径与报告结构的方法参照，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。")',
    "v4_p1_4_to_v5")

rep('st4p = Path(MS).parent / "STROBE_checklist_zh_v4.md"\nchk("v4.p1_1.s7_equals_strobe_v4", hashlib.sha256(s7p.read_bytes()).hexdigest() == hashlib.sha256(st4p.read_bytes()).hexdigest(), "s7 sync")',
    'st5p = Path(MS).parent / "STROBE_checklist_zh_v5.md"\nchk("v5.p1_1.s7_equals_strobe_v5", hashlib.sha256(s7p.read_bytes()).hexdigest() == hashlib.sha256(st5p.read_bytes()).hexdigest(), "s7 sync")',
    "s7_v5")

# ---- append section 15 ----
marker = "# ---------------- 汇总 ----------------"
assert t.count(marker) == 1
sec15 = '''# ---------------- 15. v5 修订专项断言（门 B v4 复评 P1-1 至 P1-5 与 P2-1、P2-2、P2-4） ----------------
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

'''
t = t.replace(marker, sec15 + marker, 1)
V5.write_text(t, encoding="utf-8")
print("written", V5, "lines", len(t.splitlines()))
