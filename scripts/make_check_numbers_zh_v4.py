# -*- coding: utf-8 -*-
"""由 check_numbers_zh_v3.py 生成 check_numbers_zh_v4.py（更新 v4 规格与新增 v4 专项断言）。"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_injury_industry\stage3")
V3 = SRC / "check_numbers_zh_v3.py"
V4 = SRC / "check_numbers_zh_v4.py"

t = V3.read_text(encoding="utf-8")


def rep(old, new, label):
    global t
    n = t.count(old)
    assert n == 1, f"{label}: expected 1, got {n}"
    t = t.replace(old, new, 1)


assert t.count('Manuscript_zh_v3_安全与环境工程.md') == 2
t = t.replace('Manuscript_zh_v3_安全与环境工程.md', 'Manuscript_zh_v4_安全与环境工程.md')
assert t.count('check_numbers_zh_v3_result.json') == 2
t = t.replace('check_numbers_zh_v3_result.json', 'check_numbers_zh_v4_result.json')

rep('chk("spec.sha256", sha == "4c60c1ed291c57f9409bba1a21753b593d1a61a1ec4e8d7ee4418cc10b5fe90a", sha)',
    'chk("spec.sha256", sha == "723369d37e4913d18a70435537a1885ca0659ca17a5a026fd6b25103a1ef8598", sha)', "sha")
rep('chk("spec.bytes", len(raw) == 41828, len(raw))', 'chk("spec.bytes", len(raw) == 43123, len(raw))', "bytes")
rep('chk("spec.chars", len(t) == 24213, len(t))', 'chk("spec.chars", len(t) == 24456, len(t))', "chars")
rep('chk("spec.nonws", len(re.sub(r"\\s", "", t)) == 22098, len(re.sub(r"\\s", "", t)))',
    'chk("spec.nonws", len(re.sub(r"\\s", "", t)) == 22389, len(re.sub(r"\\s", "", t)))', "nonws")
rep('chk("spec.wordlike", han + tokens == 10682, han + tokens)', 'chk("spec.wordlike", han + tokens == 11151, han + tokens)', "wordlike")
rep('chk("spec.en_abstract.words441", en_words == 441, en_words)', 'chk("spec.en_abstract.words395", en_words == 395, en_words)', "en_words")

# ---- p3.1 P0-4 ----
rep(
    'need("p3.1.b", f"排除5个b旗标国后D_GE4主样本{sf14d[\'n_main\']}国、FAT主样本{sf14f[\'n_main\']}国")',
    'need("p3.1.b1", "2014年带b旗标的国家为BE、EL、FR、NL、NO五国，其中D_GE4完整度不低于0.90的28国中含BE、EL、FR三国，剔除后主样本25国，NL与NO完整度低于0.90未进入该计数。")\n'
    'need("p3.1.b2", "FAT完整度不低于0.90的18国中含BE、EL、NL三国，剔除后余15国，再按国家层FAT总数不低于20起剔除CY、IS、MT三国，得主样本12国。")\n'
    'chk("p3.1.b_counts", (sf14d["threshold_counts"]["0.9"] - 3, sf14f["threshold_counts"]["0.9"] - 3 - 3) == (sf14d["n_main"], sf14f["n_main"]))',
    "p31_b",
)

# ---- p3.1 P1-3 pair rule ----
rep(
    'chk("p3.1.pairs_country_sets", (len(p24["countries"]), len(p14["countries"])) == (12, 11))',
    'chk("p3.1.pairs_country_sets", (len(p24["countries"]), len(p14["countries"])) == (12, 11))\n'
    'need("p3.1.pairn_rule", "同国同年配对要求该年两严重度同时进入对应行业分析单元的主样本，单严重度未入样本的国家不能配对，因此行业层配对数可小于该行业单严重度分析样本国家数，如2024年FAT行业A与O的分析样本各16国而主配对数分别为15对与14对。")',
    "p31_pairn",
)

# ---- table2/table3 notes ----
rep(
    'need("table2.note_unit", "n为该行业D_GE4分析样本国家数，按该行业分析单元完整度不低于0.90且国家年无旗标筛选，与全国层主样本27国不必相同（A、F、R为28国，含荷兰）")',
    'need("table2.note_unit", "n为该行业D_GE4分析样本国家数，按该行业分析单元完整度不低于0.90且国家年无旗标筛选，与全国层主样本27国不必相同（A、F、R为28国，含荷兰）")\n'
    'need("table2.note_median_sum", "表2为跨国家中位数，分项中位数之和不等于100%，不表示各国份额加总，仅用于国别间比较。")',
    "t2note",
)
rep(
    'need("table3.note_pointer", "配对差95%区间与Wilcoxon p值见3.3节与图3，区间为2,000次国家重采样（种子20261226），q为8类内探索性BH校正")',
    'need("table3.note_pointer", "配对差95%区间与Wilcoxon p值见3.3节与图3，区间为2,000次国家重采样（种子20261226），q为8类内探索性BH校正")\n'
    'need("table3.note_pair_n", "同国同年配对要求该年两严重度同时进入对应行业分析单元主样本，配对n可小于该行业单严重度分析样本国家数。")',
    "t3note",
)

# ---- English abstract anchor ----
rep(
    'need("abstract.en_change", "Two changes passed the Benjamini-Hochberg threshold: +1.47 points in non-fatal lower limbs and −0.20 points in the neck")',
    'need("abstract.en_change", "Two non-fatal changes passed Benjamini-Hochberg correction, lower limbs +1.47 and neck −0.20 percentage points")',
    "en_change",
)

# ---- v2 repo link flip ----
rep(
    'need("v2.p1_2.repo_link", "https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry")',
    'chk("v2.p1_2.repo_anonymous", "https://github.com" not in t and "wangchengxuanjunhui" not in t and "公开仓库" in t, "repo link hidden")\n'
    'chk("v2.p1_2.author_page_v3_link", "https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry" in (Path(MS).parent / "作者信息页_安全与环境工程_v3.md").read_text(encoding="utf-8"), "author page link")',
    "repo_flip",
)
# need Path import
rep('import hashlib\nimport json', 'import hashlib\nimport json\nfrom pathlib import Path', "import_path")

# ---- en composition string changed ----
rep(
    'need("v2.p1_1.en_composition", "Because shares are constrained to sum to 100% and categories are not independent, q values are interpreted exploratorily")',
    'need("v2.p1_1.en_composition", "Because shares sum to 100% and categories are not independent, q values are interpreted exploratorily")',
    "en_composition",
)

# ---- append section 14 ----
marker = '# ---------------- 汇总 ----------------'
assert t.count(marker) == 1
sec14 = '''# ---------------- 14. v4 修订专项断言（门 B v3 复评 P0-4、P0-5、P1 四项与可并入 P2） ----------------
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
st4p = Path(MS).parent / "STROBE_checklist_zh_v4.md"
chk("v4.p1_1.s7_equals_strobe_v4", hashlib.sha256(s7p.read_bytes()).hexdigest() == hashlib.sha256(st4p.read_bytes()).hexdigest(), "s7 sync")
# P1-2 表2 注
need("v4.p1_2.table2_median_sum", "表2为跨国家中位数，分项中位数之和不等于100%，不表示各国份额加总，仅用于国别间比较。")
# P1-3 配对 n 与面板复算
for code_, exp_n_, exp_sample_ in [("A", 15, 16), ("O", 14, 16)]:
    fset = set(main_rows(2024, "FAT", code_).geo)
    dset = set(main_rows(2024, "D_GE4", code_).geo)
    chk(f"v4.p1_3.panel_pairn.{code_}", (len(fset), len(fset & dset)) == (exp_sample_, exp_n_), (len(fset), len(fset & dset)))
# P1-4 中国关联三段衔接
need("v4.p1_4.zh13", "国内事故灾难统计以死亡人口为对象分析长期时空分布并提出统计制度完善建议[13]，其年度统计资料可按上述字段核对分母口径、报告单位数与缺失处理。")
need("v4.p1_4.zh14", "建筑工程施工事故调查报告的致因共现分析表明，调查报告文本按事故经过、原因与伤亡信息组织[14]，按年度汇编比较前需核对报告期与口径变化。")
need("v4.p1_4.zh15", "流程行业事故致因与事故等级、事故类型及行业的对应分析表明，事故等级与行业维度可交叉核查[15]，按严重度分层比较时同样需说明各层报告单位是否一致。")
need("v4.p1_4.scope_kept", "上述建议只涉及统计口径与报告结构，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。")
# P2 英文摘要压缩与非致死限定
need("v4.p2.en_nonfatal_neck", "Two non-fatal changes passed Benjamini-Hochberg correction, lower limbs +1.47 and neck −0.20 percentage points")
need("v4.p2.en_small_sample", "In the 12 paired countries in 2024 (a small sample)")
chk("v4.p2.en_shorter", 300 <= en_words < 441 and en_words == 395, en_words)

'''
t = t.replace(marker, sec14 + marker, 1)
V4.write_text(t, encoding="utf-8")
print("written", V4, "lines", len(t.splitlines()))
