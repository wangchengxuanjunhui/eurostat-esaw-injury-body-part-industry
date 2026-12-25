# -*- coding: utf-8 -*-
"""阶段 2 独立复核：从 injury_industry_panel.csv 重算样本流、构成与配对差，与 results_stage2.json 及三张 CSV 逐项比对。
只读阶段 2 文件，不联网。产出 verify_stage2.json 与 verify_stage2_out.txt。
"""
import csv, json, hashlib, statistics as st
from pathlib import Path
from collections import defaultdict

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = ROOT / "阶段2-Eurostat伤害部位行业"
R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
BPS = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]
NACE = R["meta"]["nace_r2"]
checks = 0
fails = []


def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


rows = list(csv.DictReader((S2 / "injury_industry_panel.csv").open(encoding="utf-8-sig")))
ok(len(rows) == 15004, "panel rows 15004 vs %d" % len(rows))
keys = set((r["year"], r["geo"], r["severity"], r["nace_r2"]) for r in rows)
ok(len(keys) == 15004, "panel unique keys")

panel = {}
for r in rows:
    rec = dict(year=r["year"], geo=r["geo"], severity=r["severity"], nace_r2=r["nace_r2"],
               total=float(r["total"]) if r["total"] != "" else None,
               sum_cls=float(r["sum_cls"]) if r["sum_cls"] != "" else 0.0,
               completeness=float(r["completeness"]) if r["completeness"] != "" else None,
               valid=int(r["valid"]), zero_report=int(r["zero_report"]),
               n_missing_cls=int(r["n_missing_cls"]), flag_cells_stratum=int(r["flag_cells_stratum"]),
               country_flag_cells=int(r["country_flag_cells"]),
               national_fat_total=float(r["national_fat_total"]) if r["national_fat_total"] != "" else None)
    for b in BPS:
        rec[b] = float(r[b]) if r[b] != "" else None
    rec["UNK"] = float(r["UNK"]) if r["UNK"] != "" else None
    panel[(r["year"], r["geo"], r["severity"], r["nace_r2"])] = rec

# per-row derived variable re-check (all 15,004 rows)
bad_sum = 0
bad_comp = 0
bad_valid = 0
for k, p in panel.items():
    s = sum(p[b] for b in BPS if p[b] is not None)
    if abs(s - p["sum_cls"]) > 1e-6:
        bad_sum += 1
    if p["total"] is not None and p["total"] > 0:
        if p["completeness"] is None or abs(p["completeness"] - round(p["sum_cls"] / p["total"], 6)) > 1e-9:
            bad_comp += 1
    miss = sum(1 for b in BPS if p[b] is None)
    if p["n_missing_cls"] != miss:
        bad_valid += 1
    v = 1 if (p["total"] is not None and p["total"] > 0 and p["sum_cls"] > 0 and miss == 0) else 0
    if v != p["valid"]:
        bad_valid += 1
ok(bad_sum == 0, "sum_cls == sum(BPS) all rows (%d bad)" % bad_sum)
ok(bad_comp == 0, "completeness recomputed (%d bad)" % bad_comp)
ok(bad_valid == 0, "valid recomputed (%d bad)" % bad_valid)

YEARS = [str(y) for y in range(2014, 2025)]
COUNTRIES = R["meta"]["countries"]


def main_ok(p, sev, comp_thr=0.90, fat_min=20):
    if not p["valid"]:
        return False
    if p["completeness"] is None or p["completeness"] < comp_thr - 1e-12:
        return False
    if p["country_flag_cells"] > 0:
        return False
    if sev == "FAT":
        if p["national_fat_total"] is None or p["national_fat_total"] < fat_min:
            return False
    return True


# sample flow re-check
sf = R["sample_flow"]
for y in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        for n in NACE:
            ml = sorted([g for g in COUNTRIES if main_ok(panel[(y, g, sev, n)], sev)])
            j = sf[y][sev][n]
            ok(j["n_main"] == len(ml), "sample_flow main n %s %s %s" % (y, sev, n))
            ok(j["main_countries"] == ml, "sample_flow main list %s %s %s" % (y, sev, n))
            nv = sum(1 for g in COUNTRIES if panel[(y, g, sev, n)]["valid"])
            ok(j["n_valid"] == nv, "sample_flow valid %s %s %s" % (y, sev, n))


def med(xs):
    return st.median(xs) if xs else None


# composition national 2024 main re-check from panel
def comp_medians(y, sev, n, countries):
    out = {}
    for b in BPS:
        vals = [panel[(y, g, sev, n)][b] / panel[(y, g, sev, n)]["sum_cls"] for g in countries]
        out[b] = 100.0 * med(vals)
    return out


for y in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        c = R["composition"][y][sev]["TOTAL"]["main"]
        mm = comp_medians(y, sev, "TOTAL", c["countries"])
        for b in BPS:
            ok(abs(round(mm[b], 4) - c["categories"][b]["median_pp"]) < 1e-6,
               "composition %s %s TOTAL %s" % (y, sev, b))
# 2024 D_GE4 all 21 sections main composition vs CSV
comp_csv = list(csv.DictReader((S2 / "injury_industry_composition_2014_2024.csv").open(encoding="utf-8-sig")))
ok(len(comp_csv) == 22 * 8, "composition csv rows 176 vs %d" % len(comp_csv))
for row in comp_csv:
    n = row["nace_r2"]; b = row["bodypart"]
    for col, key, y, sev, var in [
        ("ge4_2024_main_median_pp", "median_pp", "2024", "D_GE4", "main"),
        ("ge4_2014_main_median_pp", "median_pp", "2014", "D_GE4", "main"),
        ("fat_2024_main_median_pp", "median_pp", "2024", "FAT", "main"),
        ("ge4_2024_allvalid_median_pp", "median_pp", "2024", "D_GE4", "all_valid"),
    ]:
        jv = R["composition"][y][sev][n][var]["categories"][b]
        jv = None if jv is None else jv[key]
        cv = None if row[col] == "" else float(row[col])
        ok((jv is None and cv is None) or (jv is not None and cv is not None and abs(jv - cv) < 1e-9),
           "composition csv %s %s %s %s" % (n, b, col, y))

# paired 2024 main national recompute from panel
p = R["paired_fat_minus_ge4"]["2024"]["main"]["TOTAL"]
ok(p["n_pairs"] == 12, "paired 2024 main n")
for b in BPS:
    diffs = [100.0 * (panel[("2024", g, "FAT", "TOTAL")][b] / panel[("2024", g, "FAT", "TOTAL")]["sum_cls"] -
                      panel[("2024", g, "D_GE4", "TOTAL")][b] / panel[("2024", g, "D_GE4", "TOTAL")]["sum_cls"])
             for g in p["countries"]]
    ok(abs(round(med(diffs), 4) - p["categories"][b]["median_pp"]) < 1e-6, "paired 2024 main TOTAL %s" % b)
    ok(sum(1 for x in diffs if x > 1e-9) == p["categories"][b]["n_positive"], "paired 2024 main npos %s" % b)
# paired csv vs json
pair_csv = list(csv.DictReader((S2 / "injury_industry_paired_diff_2014_2024.csv").open(encoding="utf-8-sig")))
ok(len(pair_csv) == 22 * 8, "paired csv rows 176 vs %d" % len(pair_csv))
for row in pair_csv:
    n = row["nace_r2"]; b = row["bodypart"]
    j = R["paired_fat_minus_ge4"]["2024"]["main"][n]["categories"][b]
    cv = None if row["main2024_median_pp"] == "" else float(row["main2024_median_pp"])
    ok((j is None and cv is None) or (j is not None and cv is not None and abs(j["median_pp"] - cv) < 1e-9),
       "paired csv 2024 %s %s" % (n, b))
# change csv vs json
chg_csv = list(csv.DictReader((S2 / "injury_industry_change_2014_2024.csv").open(encoding="utf-8-sig")))
ok(len(chg_csv) == 2 * 22 * 8, "change csv rows 352 vs %d" % len(chg_csv))
for row in chg_csv:
    j = R["change_2014_2024"][row["severity"]]["main"][row["nace_r2"]]["categories"][row["bodypart"]]
    cv = None if row["main_median_change_pp"] == "" else float(row["main_median_change_pp"])
    ok((j is None and cv is None) or (j is not None and cv is not None and abs(j["median_pp"] - cv) < 1e-9),
       "change csv %s %s %s" % (row["severity"], row["nace_r2"], row["bodypart"]))

# results.md anchors and formatting
md = (S2 / "结果.md").read_text(encoding="utf-8")
for tok in ["41.15", "32.03", "50.62", "-40.14", "+50.62", "12/12", "53.38", "46.21", "0.0025", "0.0040", "全有效"]:
    if tok == "全有效":
        continue
    ok(tok in md, "results.md token %s" % tok)
ok("%%" not in md and "%s" not in md and "%d" not in md, "results.md no placeholders")
ok("；" not in md and "——" not in md, "results.md punctuation clean")

# hashes
files = ["injury_industry_panel.csv", "injury_industry_composition_2014_2024.csv",
         "injury_industry_paired_diff_2014_2024.csv", "injury_industry_change_2014_2024.csv",
         "results_stage2.json", "数据字典.md", "分析计划.md", "结果.md"]
hashes = {f: dict(bytes=(S2 / f).stat().st_size, sha256=sha(S2 / f)) for f in files}
out = dict(checks_passed=checks, fails=fails, verdict="PASS" if not fails else "FAIL", hashes=hashes)
(S2 / "verify_stage2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
txt = "VERIFY checks=%d fails=%d verdict=%s\n" % (checks, len(fails), out["verdict"]) + "\n".join(
    "%s %d %s" % (f, hashes[f]["bytes"], hashes[f]["sha256"]) for f in files)
(S2 / "verify_stage2_out.txt").write_text(txt, encoding="utf-8")
print("VERIFY checks=%d fails=%d verdict=%s" % (checks, len(fails), out["verdict"]))
if fails:
    print(fails[:10])
for f in files:
    print(f, hashes[f]["bytes"], hashes[f]["sha256"])
