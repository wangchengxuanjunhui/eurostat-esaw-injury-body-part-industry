# -*- coding: utf-8 -*-
"""Independent number check: Manuscript_zh_v1_安全与环境工程.md vs results_stage2.json."""
import json, re, sys

MS = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业\Manuscript_zh_v1_安全与环境工程.md"
RES = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat伤害部位行业\results_stage2.json"
t = open(MS, encoding="utf-8").read()
j = json.load(open(RES, encoding="utf-8"))
fails = []
checks = 0

def r2(x):
    return round(float(x) + 0.0, 2)

def eq(a, b, label):
    global checks
    checks += 1
    if a != b:
        fails.append(f"{label}: manuscript={a} expected={b}")

# ---- Table 2: 2024 D_GE4 industry composition ----
tbl2 = {}
sec2 = t.split("### 表2")[1].split("### 表3")[0]
for line in sec2.splitlines():
    m = re.match(r"^\| ([A-U]) [^|]+ \| (\d+) \| ([^|]+) \| (.+)$", line)
    if m:
        code = m.group(1)
        cells = [c.strip() for c in line.strip("|").split("|")]
        tbl2[code] = cells
eq(len(tbl2), 21, "table2 row count")
order = ["BP5", "BP6", "BP1", "BP3", "BP4", "BP7"]
for code, cells in tbl2.items():
    c = j["composition"]["2024"]["D_GE4"][code]["main"]
    eq(int(cells[1]), c["n"], f"T2 {code} n")
    for i, cat in enumerate(order):
        eq(float(cells[3 + i]), r2(c["categories"][cat]["median_pp"]), f"T2 {code} {cat}")
    meds = {cat: c["categories"][cat]["median_pp"] for cat in ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]}
    mx = max(meds.values())
    leaders = [cat for cat, v in meds.items() if abs(v - mx) < 1e-9]
    lead = cells[2]
    if len(leaders) > 1:
        eq(lead, "BP5与BP6并列", f"T2 {code} leader")
    else:
        eq(lead, leaders[0], f"T2 {code} leader")

# ---- Table 3: 2024 paired difference ----
tbl3 = {}
sec3 = t.split("### 表3")[1].split("### 3.4")[0]
for line in sec3.splitlines():
    m = re.match(r"^\| (TOTAL|[A-U]) [^|]+ \| (\d+) \| (.+)$", line)
    if m:
        cells = [c.strip() for c in line.strip("|").split("|")]
        tbl3[m.group(1)] = cells
eq(sorted(tbl3.keys()), sorted(["TOTAL", "A", "C", "E", "F", "G", "H", "I", "M", "N", "O", "P"]), "table3 rows")
for code, cells in tbl3.items():
    c = j["paired_fat_minus_ge4"]["2024"]["main"][code]
    eq(int(cells[1]), c["n_pairs"], f"T3 {code} n_pairs")
    for i, cat in enumerate(["BP7", "BP5", "BP1", "BP4"]):
        val = float(cells[2 + i].replace("−", "-"))
        eq(val, r2(c["categories"][cat]["median_pp"]), f"T3 {code} {cat}")
    fm = r2(j["fat_section_count_dist"]["2024"][code]["median"])
    eq(float(cells[6]), fm, f"T3 {code} fat median count")

# ---- Table 1: sample flow ----
sf14 = j["sample_flow"]["2014"]
sf24 = j["sample_flow"]["2024"]
def row(label):
    for line in t.splitlines():
        if line.startswith("| " + label + " |"):
            return [c.strip() for c in line.strip("|").split("|")]
    return None
eq(row("D_GE4有效国家数")[1], "31", "T1 2014 D_GE4 valid")
eq(row("D_GE4完整度不低于0.90国家数")[2], "27", "T1 2024 D_GE4 ge90")
eq(row("D_GE4主样本国家数")[1], "25", "T1 2014 D_GE4 main")
eq(row("D_GE4主样本国家数")[2], "27", "T1 2024 D_GE4 main")
eq(row("FAT有效国家数")[1], "31", "T1 2014 FAT valid")
eq(row("FAT完整度不低于0.90国家数")[1], "18", "T1 2014 FAT ge90")
eq(row("FAT完整度不低于0.90国家数")[2], "19", "T1 2024 FAT ge90")
eq(row("FAT主样本国家数（国家层FAT总数不低于20起）")[1], "12", "T1 2014 FAT main")
eq(row("FAT主样本国家数（国家层FAT总数不低于20起）")[2], "14", "T1 2024 FAT main")
eq(row("同国同年主配对数")[1], "11", "T1 2014 pairs")
eq(row("同国同年主配对数")[2], "12", "T1 2024 pairs")
eq(row("D_GE4完整度中位数")[1], f"{sf14['D_GE4']['TOTAL']['completeness_median']:.4f}", "T1 2014 D_GE4 median")
eq(row("D_GE4完整度中位数")[2], f"{sf24['D_GE4']['TOTAL']['completeness_median']:.4f}", "T1 2024 D_GE4 median")
eq(row("FAT完整度中位数")[1], f"{sf14['FAT']['TOTAL']['completeness_median']:.4f}", "T1 2014 FAT median")
eq(row("FAT完整度中位数")[2], f"{sf24['FAT']['TOTAL']['completeness_median']:.4f}", "T1 2024 FAT median")

# ---- key prose numbers ----
def has(s, label):
    global checks
    checks += 1
    if s not in t:
        fails.append(f"missing text: {label} -> {s}")

# 2024 national composition
for s in ["41.15", "37.48%至43.92%", "32.03", "29.70%至34.03%", "8.51", "6.96%至10.05%", "5.92", "3.85%至11.48%",
          "40.63", "31.71", "8.71", "6.14", "53.16", "42.65%至59.96%", "23.32", "20.93%至28.78%", "12.08", "7.94%至16.84%"]:
    has(s, "2024 composition")
# paired values
for s in ["50.62", "38.91至57.78", "−40.14", "−43.48至−38.08", "16.02", "8.68", "−31.99", "−2.94", "−0.08", "0.0040", "0.0180", "0.4101", "0.1773",
          "50.77", "−40.06", "14.11", "9.00", "46.31", "−39.72", "14.91", "8.36", "39.69", "−40.03", "17.51", "14.80"]:
    has(s, "paired")
# sensitivity
for s in ["52.73", "54.30", "50.47", "50.77", "−40.74", "−39.54", "2.27", "40.17", "0.9728", "40.75%", "30.80%", "0.7336", "43.97%", "42.71%", "41.67%", "46.93%", "29.20%", "35.96%", "34.45%"]:
    has(s, "sensitivity")
# change
for s in ["1.47", "0.0533", "0.1393", "0.6599", "0.9431", "0.0302", "−6.23", "5.00"]:
    has(s, "change")

print("checks:", checks, "fails:", len(fails))
for f in fails:
    print("FAIL", f)
sys.exit(0 if not fails else 1)
