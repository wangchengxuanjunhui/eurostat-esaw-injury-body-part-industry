# -*- coding: utf-8 -*-
"""Independent verification of Manuscript_zh_v2_职业卫生与应急救援.md and STROBE v2."""
import hashlib
import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业"
V1 = BASE + r"\Manuscript_zh_v1_职业卫生与应急救援.md"
V2 = BASE + r"\Manuscript_zh_v2_职业卫生与应急救援.md"
SV1 = BASE + r"\STROBE_checklist_zh_v1_职业卫生与应急救援.md"
SV2 = BASE + r"\STROBE_checklist_zh_v2_职业卫生与应急救援.md"
OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_injury_industry\stage3\verify_manuscript_zh_v2_oher_result.json"

v1b = open(V1, "rb").read()
v2b = open(V2, "rb").read()
v1 = v1b.decode("utf-8")
v2 = v2b.decode("utf-8")
sv2 = open(SV2, "rb").read().decode("utf-8")

checks = []
fails = []


def chk(label, ok, detail=""):
    checks.append({"label": label, "ok": bool(ok), "detail": str(detail)[:160]})
    if not ok:
        fails.append(f"{label}: {detail}")


def sha(b):
    return hashlib.sha256(b).hexdigest()


chk("v1_unchanged", sha(v1b) == "b0058fbe33e33efd1ec924a8c93dcf7278e5fdb8119ef08c3ec633c7bbd3514d", sha(v1b))
chk("v2_sha", sha(v2b) == "bd5653249c4a2d191faf3649f3adb7f6e6f9a01804b43d742aeb28f0047142ea", sha(v2b))
chk("v2_lines_228", len(v2.splitlines()) == 228, len(v2.splitlines()))
chk("v2_bytes_28158", len(v2b) == 28158, len(v2b))
chk("v2_chars_17286", len(v2) == 17286, len(v2))
chk("v2_nonws_15522", len(re.sub(r"\s", "", v2)) == 15522)

# tables and references identical to v1
def block(t, start, end):
    return t.split(start)[1].split(end)[0]

for name, s, e in [("table1", "### 表1", "### 3.2"), ("table2", "### 表2", "### 3.3"), ("table3", "### 表3", "### 3.4"),
                   ("refs", "## 参考文献", "## 图注"), ("figs", "## 图注", "## 补充材料")]:
    if name.startswith("table"):
        rows1 = [l for l in block(v1, s, e).splitlines() if l.startswith("|")]
        rows2 = [l for l in block(v2, s, e).splitlines() if l.startswith("|")]
        chk("same." + name, rows1 == rows2)
    else:
        chk("same." + name, block(v1, s, e) == block(v2, s, e))

# table3 note changed only by inserted P2-1 sentence
t3note1 = [l for l in v1.splitlines() if l.startswith("注：配对差")][0]
t3note2 = [l for l in v2.splitlines() if l.startswith("注：配对差")][0]
ins = "FAT主样本14国中瑞士与荷兰因非致死完整度4.9%与73.4%未入D_GE4主样本，故主配对为12对。"
chk("t3note_insert", t3note2 == t3note1.replace("可报告行业为主配对数不低于10的11个行业。", ins + "可报告行业为主配对数不低于10的11个行业。"))

# intended v2 changes
texts = {
    "p1_1": "其余15个有FAT数据的行业中，E、I、M、N、O、P六行业已在表3以†列示，只作探索性参考。B、D、J、K、L、Q、R、S、T九行业只列补充材料。U无FAT数据。",
    "p1_2": "2014年按严重度纳入达标的旗标国后，D_GE4并入BE、EL与FR三国（25国增至28国），BP5从42.75%变为42.71%。FAT并入BE、EL与NL三国（12国增至15国），BP7从42.65%变为41.67%。NL与NO非致死完整度低于0.90，未并入。",
    "p1_3": "对国内职业伤害监测，统计口径层面可参照将伤害部位按统一定义分类并单列未指明部位，构成表并列分母、有效报告单位数与完整度，严重度比较在同一报告单位集合内配对并报告区间估计[9-11]。上述提示不涉及对中国事故数据的推断。",
    "p1_4": "麦秋苑等报道的盲目施救事故[13]提示关注有限空间等高风险作业与救援场景的致死风险。",
    "p1_6_abs": "非致死跨年变化经探索性BH校正的为下肢1.47与颈部−0.20个百分点",
    "p1_6_34": "FAT的10对中无类别通过探索性BH校正",
    "p1_6_concl": "跨年变化经探索性BH校正的为非致死下肢1.47与颈部−0.20个百分点",
    "p2_4": "全部有效30国前四为BP5 40.63%、BP6 31.71%、BP1 8.71%、BP3 6.14%。作为参照年，2014年主样本25国为",
    "p2_5": "各国对全身与多处等类别的编码倾向差异难以校正",
}
for k, s in texts.items():
    chk("v2." + k, s in v2)

en = block(v2, "## Abstract\n\n", "\n\n**Keywords")
chk("v2.p1_5", "small paired sample" in en)
chk("v2.p1_6_en", "exploratory Benjamini-Hochberg correction" in en)
chk("v2.p2_2", "−31.99 for lower limbs and −2.94 for back" in en)

old_removed = [
    "其余15个行业中位计数1至4起，只列补充材料。",
    "2014年纳入5个旗标国后D_GE4",
    "说明致死端事故集中于高风险作业类型",
    "对应所引国内研究",
    "上述建议不构成对中国事故数据的推断",
]
for s in old_removed:
    chk("v2.removed." + s[:12], s not in v2)

# word counts
han = len(re.findall(r"[\u4e00-\u9fff]", v2))
tok = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", v2))
chk("v2.wordlike_6983", han + tok == 6983, han + tok)
chk("v2.wordlike_le7000", han + tok <= 7000)
m = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", v2, re.S)
ab = m.group(1)
ab_wl = len(re.findall(r"[\u4e00-\u9fff]", ab)) + len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab))
chk("v2.zh_abs_315_429", (ab_wl, len(ab)) == (315, 429), (ab_wl, len(ab)))
chk("v2.zh_abs_300_500", 300 <= ab_wl <= 500 and 300 <= len(ab) <= 500)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Objective|Methods|Results|Conclusions):\*\*", " ", en)))
chk("v2.en_abs_211", en_words == 211, en_words)

# v2 vs v1 line diff count
l1 = v1.splitlines(); l2 = v2.splitlines()
chk("v2.same_line_count_plus2", len(l2) == len(l1) + 2, (len(l1), len(l2)))
# STROBE v2 checks
rows = [l for l in sv2.splitlines() if re.match(r"^\| \d", l)]
st = {}
for l in rows:
    cells = [c.strip() for c in l.split("|")]
    st[cells[4]] = st.get(cells[4], 0) + 1
chk("strobe.rows34", len(rows) == 34, len(rows))
chk("strobe.reported33", st == {"Reported": 33, "N/A": 1}, st)
anc = [int(x) for x in re.findall(r"L(\d+)", sv2)]
chk("strobe.anchors_le228", max(anc) <= 228 and min(anc) >= 1, (min(anc), max(anc)))
chk("strobe.v2_ref", "Manuscript_zh_v2_职业卫生与应急救援.md" in sv2)
chk("strobe.check517", "check_numbers_zh_v2_oher.py" in sv2 and "517 项检查 0 失败" in sv2)
chk("strobe.anchor_220", "图1 L220" in sv2)
chk("strobe.anchor_164", "§5 L164" in sv2)
chk("strobe.anchor_166_178", "声明 L166-L178" in sv2)
chk("strobe.l160", "§4 L160" in sv2)

out = {"checks_total": len(checks), "checks_failed": len(fails), "pass": len(fails) == 0, "fails": fails, "checks": checks}
open(OUT, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
print("checks", len(checks), "failed", len(fails), "pass", len(fails) == 0)
for f in fails:
    print("FAIL", f)
sys.exit(0 if not fails else 1)
