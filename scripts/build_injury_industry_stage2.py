# -*- coding: utf-8 -*-
"""round-013 候选 3 阶段 2：Eurostat ESAW hsw_n2_06 行业 × 伤害部位联合剖面与严重度梯度。

只读阶段 1 缓存 hsw_n2_06_NR_sections_DGE4_FAT_all_years.json，不联网，不改任何稿件、台账或锁。
产出（阶段2-Eurostat伤害部位行业/）：
  injury_industry_panel.csv
  injury_industry_composition_2014_2024.csv
  injury_industry_paired_diff_2014_2024.csv
  injury_industry_change_2014_2024.csv
  results_stage2.json
"""
import json, csv, math, statistics as st
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np
from scipy import stats as sps

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S1 = ROOT / "阶段1-Eurostat伤害部位行业"
S2 = ROOT / "阶段2-Eurostat伤害部位行业"
CACHE = S1 / "_cache" / "hsw_n2_06_NR_sections_DGE4_FAT_all_years.json"
S2.mkdir(parents=True, exist_ok=True)

YEARS_ALL = [str(y) for y in range(2008, 2025)]
YEARS = [str(y) for y in range(2014, 2025)]
MAIN_YEARS = ("2014", "2024")
SEVS = ("D_GE4", "FAT")
BPS = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7"]
CLASSIFIED = BPS + ["OTH"]          # 分母 sum_cls = BP1..BP7 + OTH
UNK = "UNK"
SECTIONS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
            "N", "O", "P", "Q", "R", "S", "T", "U"]
NACE = ["TOTAL"] + SECTIONS
COMP_MAIN = 0.90
FAT_MIN_MAIN = 20
COMP_THRESHOLDS = (0.80, 0.85, 0.90, 0.95)
FAT_THRESHOLDS = (0, 10, 20, 30, 50)
SEC_FAT_THRESHOLDS = (0, 10, 20)
SENS_DOMAINS = ["TOTAL", "A", "C", "F", "G", "H"]   # FAT 计数最大的五个行业加全国层
B = 2000
N_PERM = 20000
SEED = 20261226
MIN_N_REPORT = 10

fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


def q4(xs):
    xs = sorted(xs)
    if not xs:
        return None, None, None
    if len(xs) == 1:
        return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return st.median(xs), q[0], q[2]


def unpack(d):
    ids = d["id"]
    sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    V = {}
    S = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        V[rec] = float(v)
    for k, v in d.get("status", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        S[rec] = v
    return V, S


# ---------------- load & structure ----------------
d = json.loads(CACHE.read_text(encoding="utf-8"))
V, S = unpack(d)
ids = d["id"]
check(ids == ["freq", "nace_r2", "bodypart", "severity", "unit", "geo", "time"], "dim ids %s" % ids)
check(d.get("label") == "Accidents at work by NACE Rev. 2 activity and part of body injured", "title")
check(str(d.get("updated", "")).startswith("2026-09-25"), "updated %s" % d.get("updated"))

bp_lab = dict(d["dimension"]["bodypart"]["category"]["label"])
nace_lab = dict(d["dimension"]["nace_r2"]["category"]["label"])
geo_all = sorted(d["dimension"]["geo"]["category"]["index"].keys())
COUNTRIES = sorted([g for g in geo_all if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")])
AGG = sorted([g for g in geo_all if g not in COUNTRIES])
time_lab = sorted(d["dimension"]["time"]["category"]["index"].keys())

check(len(COUNTRIES) == 31, "31 countries")
check(AGG == ["EU15", "EU27_2007", "EU27_2020", "EU28"], "4 aggregates %s" % AGG)
check(time_lab == YEARS_ALL, "time labels 2008-2024")
check(sorted(d["dimension"]["bodypart"]["category"]["index"].keys()) == sorted(["TOTAL"] + BPS + ["OTH", "UNK"]), "bodypart cats")
check(sorted(d["dimension"]["severity"]["category"]["index"].keys()) == ["D_GE4", "FAT"], "severity cats")
check(sorted(d["dimension"]["nace_r2"]["category"]["index"].keys()) == sorted(NACE), "nace cats")
check(len(V) == 247015, "value cells %d" % len(V))

BODY_LABEL = {b: bp_lab.get(b, b) for b in ["TOTAL"] + CLASSIFIED + [UNK]}
NACE_LABEL = {n: nace_lab.get(n, n) for n in NACE}


def vrec(n, b, sev, g, y):
    return ("A", n, b, sev, "NR", g, y)


def cell(n, b, sev, g, y):
    r = vrec(n, b, sev, g, y)
    return V.get(r), S.get(r)


# country-year flag counts (all nace / bodypart / severity cells of a country-year)
country_flag = Counter()
for k, fl in S.items():
    if k[5] in COUNTRIES:
        country_flag[(k[6], k[5])] += 1

flag_countries_by_year = defaultdict(list)
for (y, g), c in country_flag.items():
    if c > 0:
        flag_countries_by_year[y].append(g)
for y in flag_countries_by_year:
    flag_countries_by_year[y].sort()

# ---------------- panel records ----------------
panel = {}  # (y, g, sev, nace) -> record
for y in YEARS:
    for g in COUNTRIES:
        nft, _ = cell("TOTAL", "TOTAL", "FAT", g, y)
        cflag = country_flag.get((y, g), 0)
        for sev in SEVS:
            for n in NACE:
                tot, _ = cell(n, "TOTAL", sev, g, y)
                counts = {}
                nmiss = 0
                for b in CLASSIFIED:
                    v, _ = cell(n, b, sev, g, y)
                    counts[b] = v
                    if v is None:
                        nmiss += 1
                unk, _ = cell(n, UNK, sev, g, y)
                sum_cls = sum(v for v in counts.values() if v is not None)
                fls = 0
                for b in ["TOTAL"] + CLASSIFIED + [UNK]:
                    _, f = cell(n, b, sev, g, y)
                    if f:
                        fls += 1
                valid = (tot is not None and tot > 0 and sum_cls > 0 and nmiss == 0)
                zero_report = (tot is not None and tot > 0 and sum_cls <= 0)
                comp = (sum_cls / tot) if (tot is not None and tot > 0) else None
                panel[(y, g, sev, n)] = dict(
                    year=y, geo=g, severity=sev, nace_r2=n, total=tot,
                    counts=counts, unk=unk, sum_cls=sum_cls, n_missing_cls=nmiss,
                    completeness=comp, valid=valid, zero_report=zero_report,
                    flag_cells_stratum=fls, country_flag_cells=cflag,
                    national_fat_total=nft,
                )

# basic assertions
# Eurostat 小计数格存在整数舍入：分类项合计可略高于 TOTAL（阶段 1 记录 2014 与 2024 最大差 3）
n_sum_gt_total = sum(1 for p in panel.values() if p["total"] is not None and p["sum_cls"] > p["total"] + 1e-6)
# TOTAL = 分类项合计（BP1..BP7 + OTH）+ UNK；小计数格有整数舍入，用等式残差检验
ident_resid = [abs((p["sum_cls"] + (p["unk"] or 0.0)) - p["total"]) for p in panel.values() if p["total"] is not None]
max_abs_ident = max(ident_resid)
max_val_over_total = max(p["sum_cls"] - p["total"] for p in panel.values() if p["total"] is not None)
ident_resid_main = [abs((panel[(y, g, sev, n)]["sum_cls"] + (panel[(y, g, sev, n)]["unk"] or 0.0)) - panel[(y, g, sev, n)]["total"])
                    for y in MAIN_YEARS for g in COUNTRIES for sev in SEVS for n in NACE
                    if panel[(y, g, sev, n)]["total"] is not None]
max_abs_ident_main = max(ident_resid_main)
max_comp = max(p["completeness"] for p in panel.values() if p["completeness"] is not None)
check(max_abs_ident_main <= 3, "max |sum_cls+unk-total| main years = %s" % max_abs_ident_main)
check(max_abs_ident <= 3, "max |sum_cls+unk-total| 2014-2024 = %s" % max_abs_ident)
check(max_comp <= 2.0 + 1e-9, "max completeness = %s" % max_comp)
odd_missing = sum(1 for p in panel.values() if p["total"] is None and p["sum_cls"] > 0)
check(odd_missing == 0, "no sum_cls without total (%d)" % odd_missing)
check(sum(1 for p in panel.values() if p["valid"] and not (p["completeness"] is not None and 0 < p["completeness"] <= 2.0 + 1e-9)) == 0,
      "valid completeness in (0,2]")

# ---------------- stage 1 alignment assertions ----------------
def valid_ge90_count(y, sev, n="TOTAL"):
    v = [g for g in COUNTRIES if panel[(y, g, sev, n)]["valid"]]
    g90 = [g for g in v if panel[(y, g, sev, n)]["completeness"] >= 0.90 - 1e-12]
    return len(v), len(g90)


def is_main(sev, p, comp_thr=COMP_MAIN, fat_min=FAT_MIN_MAIN, exclude_flags=True):
    if not p["valid"]:
        return False
    if p["completeness"] is None or p["completeness"] < comp_thr - 1e-12:
        return False
    if exclude_flags and p["country_flag_cells"] > 0:
        return False
    if sev == "FAT":
        nft = p["national_fat_total"]
        if nft is None or nft < fat_min:
            return False
    return True


n_main_over_total = sum(1 for y in MAIN_YEARS for g in COUNTRIES for sev in SEVS for n in NACE
                        if is_main(sev, panel[(y, g, sev, n)])
                        and panel[(y, g, sev, n)]["sum_cls"] > panel[(y, g, sev, n)]["total"] + 1e-6)


v14, g14 = valid_ge90_count("2014", "D_GE4")
v24, g24 = valid_ge90_count("2024", "D_GE4")
fv14, fg14 = valid_ge90_count("2014", "FAT")
fv24, fg24 = valid_ge90_count("2024", "FAT")
check((v14, g14) == (31, 28), "2014 D_GE4 valid/ge90 %s" % ((v14, g14),))
check((v24, g24) == (30, 27), "2024 D_GE4 valid/ge90 %s" % ((v24, g24),))
check((fv14, fg14) == (31, 18), "2014 FAT valid/ge90 %s" % ((fv14, fg14),))
# 2024 FAT: 30 countries with TOTAL>0, IE zero-row, 29 valid with sum_cls>0, 19 ge90
f24_present = sum(1 for g in COUNTRIES if panel[("2024", g, "FAT", "TOTAL")]["total"] is not None)
check(f24_present == 30, "2024 FAT total-present 30 vs %d" % f24_present)
check(sum(1 for g in COUNTRIES if panel[("2024", g, "FAT", "TOTAL")]["zero_report"]) == 1, "2024 FAT zero row IE")
check(sum(1 for g in COUNTRIES if panel[("2024", g, "FAT", "TOTAL")]["valid"]) == 29, "2024 FAT valid 29")
check(fg24 == 19, "2024 FAT ge90 19")


# completeness medians (national TOTAL); include_zero 复现阶段 1 口径（含全零国 IE 的 0）
def comp_median(y, sev, include_zero=False):
    vals = []
    for g in COUNTRIES:
        p = panel[(y, g, sev, "TOTAL")]
        if p["valid"] or (include_zero and p["total"] is not None and p["total"] > 0):
            vals.append(p["completeness"] if p["completeness"] is not None else 0.0)
    return round(st.median(vals), 4)


check(comp_median("2024", "D_GE4", True) == 0.9937, "2024 D_GE4 comp median %s" % comp_median("2024", "D_GE4", True))
check(comp_median("2014", "D_GE4", True) == 0.9945, "2014 D_GE4 comp median %s" % comp_median("2014", "D_GE4", True))
check(comp_median("2024", "FAT", True) == 0.9716, "2024 FAT comp median (total-present) %s" % comp_median("2024", "FAT", True))
check(comp_median("2014", "FAT", True) == 0.9362, "2014 FAT comp median %s" % comp_median("2014", "FAT", True))
check(comp_median("2024", "FAT") == 0.9755, "2024 FAT comp median (valid-only) %s" % comp_median("2024", "FAT"))

check(sorted(flag_countries_by_year["2014"]) == ["BE", "EL", "FR", "NL", "NO"], "2014 flag countries")
check(len(flag_countries_by_year["2020"]) == 28, "2020 flag countries 28")
check(country_flag.get(("2024", "DE"), 0) == 0, "2024 no flags")

# main sample counts (national TOTAL)
n_main_24_ge4 = sum(1 for g in COUNTRIES if is_main("D_GE4", panel[("2024", g, "D_GE4", "TOTAL")]))
n_main_24_fat = sum(1 for g in COUNTRIES if is_main("FAT", panel[("2024", g, "FAT", "TOTAL")]))
check(n_main_24_ge4 == 27, "2024 main D_GE4 national 27 vs %d" % n_main_24_ge4)
check(n_main_24_fat == 14, "2024 main FAT national 14 vs %d" % n_main_24_fat)

# 2024 D_GE4 section main counts expected from stage 1
exp_sec_24 = {"T": 12, "U": 14, "J": 25, "K": 26}
for n, e in exp_sec_24.items():
    got = sum(1 for g in COUNTRIES if is_main("D_GE4", panel[("2024", g, "D_GE4", n)]))
    check(got == e, "2024 D_GE4 main %s %d vs %d" % (n, got, e))

# 2014 flag exclusion & national main counts
check(sum(1 for g in COUNTRIES if is_main("D_GE4", panel[("2014", g, "D_GE4", "TOTAL")])) == 25,
      "2014 main D_GE4 national 25")
check(sum(1 for g in COUNTRIES if panel[("2014", g, "D_GE4", "TOTAL")]["valid"]
          and panel[("2014", g, "D_GE4", "TOTAL")]["completeness"] >= 0.90 - 1e-12
          and panel[("2014", g, "D_GE4", "TOTAL")]["country_flag_cells"] > 0) == 3,
      "2014 flagged among ge90 D_GE4 = 3 (BE, EL, FR)")

# paired counts (national TOTAL) 2024: all computable 29, both ge90 17
def pair_country_list(y, comp_thr, fat_min, exclude_flags=True, n="TOTAL"):
    out = []
    for g in COUNTRIES:
        pg = panel[(y, g, "D_GE4", n)]
        pf = panel[(y, g, "FAT", n)]
        if not (pg["valid"] and pf["valid"]):
            continue
        if pg["completeness"] < comp_thr - 1e-12 or pf["completeness"] < comp_thr - 1e-12:
            continue
        if exclude_flags and (pg["country_flag_cells"] > 0 or pf["country_flag_cells"] > 0):
            continue
        nft = pf["national_fat_total"]
        if nft is None or nft < fat_min:
            continue
        out.append(g)
    return sorted(out)


check(len(pair_country_list("2024", 0.0, 0)) == 29, "2024 all valid pairs 29")
check(len(pair_country_list("2024", 0.90, 0)) == 17, "2024 comp90 pairs 17")
check(len(pair_country_list("2024", 0.90, 20)) == 12, "2024 main pairs 12")

# ---------------- statistics helpers ----------------
def pct(x):
    return None if x is None else round(100.0 * x, 4)


def bh_q(pvals):
    items = [(i, (1.0 if (p is None or (isinstance(p, float) and math.isnan(p))) else p)) for i, p in enumerate(pvals)]
    m = len(items)
    order = sorted(items, key=lambda x: x[1])
    q = [None] * m
    prev = 1.0
    for rank in range(m, 0, -1):
        idx, p = order[rank - 1]
        val = min(prev, p * m / rank)
        q[idx] = val
        prev = val
    return q


def boot_ci(vals, seed_off=3):
    if not vals:
        return (None, None)
    arr = np.asarray(vals, dtype=float)
    n = len(arr)
    rng = np.random.default_rng(SEED + seed_off)
    idx = rng.integers(0, n, size=(B, n))
    meds = np.median(arr[idx], axis=1)
    meds.sort()
    lo = meds[int(0.025 * (B - 1))]
    hi = meds[int(0.975 * (B - 1))]
    return float(lo), float(hi)


def paired_tests(diffs):
    """Two-sided Wilcoxon signed rank (normal approx, tie correction), sign test, sign-flip permutation (mean)."""
    d = [x for x in diffs if abs(x) > 1e-12]
    nz = len(d)
    if nz == 0:
        return dict(wilcoxon_p=None, sign_test_p=None, perm_mean_p=None, n_nonzero=0)
    try:
        w = sps.wilcoxon(d, zero_method="wilcox", correction=True, alternative="two-sided", method="approx")
        wp = float(w.pvalue)
    except Exception:
        wp = None
    pos = sum(1 for x in d if x > 0)
    try:
        spt = float(sps.binomtest(pos, nz, 0.5).pvalue)
    except Exception:
        spt = None
    obs_mean = sum(d) / nz
    rng = np.random.default_rng(SEED + 17)
    arr = np.asarray(d, dtype=float)
    signs = rng.integers(0, 2, size=(N_PERM, nz)).astype(float) * 2.0 - 1.0
    means = (signs * arr).mean(axis=1)
    cnt = int(np.sum(np.abs(means) >= abs(obs_mean) - 1e-12))
    perm_p = (cnt + 1.0) / (N_PERM + 1.0)
    return dict(wilcoxon_p=round(wp, 6) if wp is not None else None,
                sign_test_p=round(spt, 6) if spt is not None else None,
                perm_mean_p=round(perm_p, 6), n_nonzero=nz)


# ---------------- sample flow ----------------
sample_flow = {}
for y in YEARS:
    sample_flow[y] = {}
    for sev in SEVS:
        sample_flow[y][sev] = {}
        for n in NACE:
            rows = [panel[(y, g, sev, n)] for g in COUNTRIES]
            n_total_present = sum(1 for p in rows if p["total"] is not None)
            n_zero = sum(1 for p in rows if p["zero_report"])
            n_valid = sum(1 for p in rows if p["valid"])
            comps = [p["completeness"] for p in rows if p["valid"]]
            thr_counts = {}
            for t in COMP_THRESHOLDS:
                thr_counts[str(t)] = sum(1 for p in rows if p["valid"] and p["completeness"] >= t - 1e-12)
            main_c = sorted([g for g in COUNTRIES if is_main(sev, panel[(y, g, sev, n)])])
            block = dict(
                grid=len(COUNTRIES), n_total_present=n_total_present, n_zero_zero_report=n_zero,
                n_valid=n_valid, n_missing=len(COUNTRIES) - n_total_present,
                n_flagged_country_years=sum(1 for p in rows if p["country_flag_cells"] > 0),
                completeness_median=round(st.median(comps), 4) if comps else None,
                completeness_min=round(min(comps), 4) if comps else None,
                completeness_max=round(max(comps), 4) if comps else None,
                threshold_counts=thr_counts,
                n_main=len(main_c),
            )
            if y in MAIN_YEARS:
                block.update(
                    main_countries=main_c,
                    zero_countries=sorted([g for g in COUNTRIES if panel[(y, g, sev, n)]["zero_report"]]),
                    missing_countries=sorted([g for g in COUNTRIES if panel[(y, g, sev, n)]["total"] is None]),
                    threshold090_countries=sorted([g for g in COUNTRIES if panel[(y, g, sev, n)]["valid"]
                                                   and panel[(y, g, sev, n)]["completeness"] >= 0.90 - 1e-12]),
                )
            if sev == "FAT":
                block["n_national_fat_ge20"] = sum(1 for p in rows if p["national_fat_total"] is not None and p["national_fat_total"] >= 20)
            sample_flow[y][sev][n] = block

# ---------------- composition ----------------
def composition(y, sev, n, country_list, denom="sum_cls", seed_off=3):
    cats = {}
    for b in CLASSIFIED:
        vals = []
        for g in country_list:
            p = panel[(y, g, sev, n)]
            den = p["sum_cls"] if denom == "sum_cls" else p["total"]
            if den and den > 0 and p["counts"][b] is not None:
                vals.append(p["counts"][b] / den)
        if not vals:
            cats[b] = None
            continue
        med, q1, q3 = q4(vals)
        lo, hi = boot_ci(vals, seed_off)
        cats[b] = dict(
            median_pp=pct(med), q1_pp=pct(q1), q3_pp=pct(q3),
            min_pp=pct(min(vals)), max_pp=pct(max(vals)), mean_pp=pct(st.mean(vals)),
            n_positive=sum(1 for v in vals if v > 0), n_zero=sum(1 for v in vals if v <= 0),
            boot_ci_low_pp=pct(lo), boot_ci_high_pp=pct(hi), n=len(vals),
        )
    ranked = sorted([(b, cats[b]["median_pp"]) for b in CLASSIFIED if cats[b]], key=lambda x: -x[1])
    return dict(year=y, severity=sev, nace_r2=n, denominator=denom, n=len(country_list),
                countries=sorted(country_list), categories=cats, ranked=ranked)


composition_out = {}
for y in MAIN_YEARS:
    composition_out[y] = {}
    for sev in SEVS:
        composition_out[y][sev] = {}
        for n in NACE:
            main_c = [g for g in COUNTRIES if is_main(sev, panel[(y, g, sev, n)])]
            valid_c = [g for g in COUNTRIES if panel[(y, g, sev, n)]["valid"]
                       and panel[(y, g, sev, n)]["country_flag_cells"] == 0]
            composition_out[y][sev][n] = dict(
                main=composition(y, sev, n, main_c),
                all_valid=composition(y, sev, n, valid_c),
            )

# ---------------- paired FAT minus D_GE4 within country-year ----------------
def paired_diff(y, nace_list, comp_thr=COMP_MAIN, fat_min=FAT_MIN_MAIN, exclude_flags=True, label="main"):
    out = {}
    for n in nace_list:
        pairs = pair_country_list(y, comp_thr, fat_min, exclude_flags, n)
        cats = {}
        for b in CLASSIFIED:
            diffs = []
            for g in pairs:
                pf = panel[(y, g, "FAT", n)]
                pg = panel[(y, g, "D_GE4", n)]
                diffs.append(pf["counts"][b] / pf["sum_cls"] - pg["counts"][b] / pg["sum_cls"])
            if not diffs:
                cats[b] = None
                continue
            med, q1, q3 = q4(diffs)
            lo, hi = boot_ci(diffs, 5)
            tst = paired_tests(diffs)
            cats[b] = dict(
                median_pp=pct(med), q1_pp=pct(q1), q3_pp=pct(q3),
                min_pp=pct(min(diffs)), max_pp=pct(max(diffs)), mean_pp=pct(st.mean(diffs)),
                n_positive=sum(1 for x in diffs if x > 1e-12),
                n_negative=sum(1 for x in diffs if x < -1e-12),
                n_zero=sum(1 for x in diffs if abs(x) <= 1e-12),
                boot_ci_low_pp=pct(lo), boot_ci_high_pp=pct(hi), n_pairs=len(diffs), **tst,
            )
        pv = [cats[b]["wilcoxon_p"] if cats[b] else None for b in CLASSIFIED]
        qv = bh_q(pv)
        for i, b in enumerate(CLASSIFIED):
            if cats[b]:
                cats[b]["bh_q_wilcoxon"] = round(qv[i], 6) if qv[i] is not None else None
        ranked = sorted([(b, cats[b]["median_pp"]) for b in CLASSIFIED if cats[b]], key=lambda x: -x[1])
        ranked_abs = sorted([(b, cats[b]["median_pp"]) for b in CLASSIFIED if cats[b]], key=lambda x: -abs(x[1]))
        out[n] = dict(year=y, nace_r2=n, sample=label, n_pairs=len(pairs), countries=pairs,
                      categories=cats, ranked=ranked, ranked_abs=ranked_abs)
    return out


paired_out = {}
for y in MAIN_YEARS:
    paired_out[y] = {}
    paired_out[y]["main"] = paired_diff(y, NACE, COMP_MAIN, FAT_MIN_MAIN, True, "main_comp90_fat20_flagfree")
    paired_out[y]["comp90"] = paired_diff(y, NACE, COMP_MAIN, 0, True, "comp90_flagfree")
    paired_out[y]["all_valid"] = paired_diff(y, NACE, 0.0, 0, True, "all_valid_flagfree")
    paired_out[y]["comp80"] = paired_diff(y, SENS_DOMAINS, 0.80, FAT_MIN_MAIN, True, "comp80_fat20")
    paired_out[y]["comp95"] = paired_diff(y, SENS_DOMAINS, 0.95, FAT_MIN_MAIN, True, "comp95_fat20")
    paired_out[y]["fat10"] = paired_diff(y, SENS_DOMAINS, COMP_MAIN, 10, True, "comp90_fat10")
    paired_out[y]["fat30"] = paired_diff(y, SENS_DOMAINS, COMP_MAIN, 30, True, "comp90_fat30")
    paired_out[y]["fat50"] = paired_diff(y, SENS_DOMAINS, COMP_MAIN, 50, True, "comp90_fat50")
    paired_out[y]["incl_flags"] = paired_diff(y, SENS_DOMAINS, COMP_MAIN, FAT_MIN_MAIN, False, "incl_flags_comp90_fat20")

# ---------------- change 2014 -> 2024 ----------------
def change_1424(sev, nace_list, comp_thr=COMP_MAIN, fat_min=FAT_MIN_MAIN, exclude_flags=True, label="main"):
    out = {}
    for n in nace_list:
        common = []
        for g in COUNTRIES:
            p14 = panel[("2014", g, sev, n)]
            p24 = panel[("2024", g, sev, n)]
            if not (p14["valid"] and p24["valid"]):
                continue
            if exclude_flags and (p14["country_flag_cells"] > 0 or p24["country_flag_cells"] > 0):
                continue
            if not (is_main(sev, p14, comp_thr, fat_min, exclude_flags) and is_main(sev, p24, comp_thr, fat_min, exclude_flags)):
                continue
            common.append(g)
        common = sorted(common)
        cats = {}
        for b in CLASSIFIED:
            diffs = [(panel[("2024", g, sev, n)]["counts"][b] / panel[("2024", g, sev, n)]["sum_cls"]) -
                     (panel[("2014", g, sev, n)]["counts"][b] / panel[("2014", g, sev, n)]["sum_cls"]) for g in common]
            if not diffs:
                cats[b] = None
                continue
            med, q1, q3 = q4(diffs)
            lo, hi = boot_ci(diffs, 7)
            tst = paired_tests(diffs)
            cats[b] = dict(
                median_pp=pct(med), q1_pp=pct(q1), q3_pp=pct(q3), mean_pp=pct(st.mean(diffs)),
                n_up=sum(1 for x in diffs if x > 1e-12), n_down=sum(1 for x in diffs if x < -1e-12),
                n_zero=sum(1 for x in diffs if abs(x) <= 1e-12),
                boot_ci_low_pp=pct(lo), boot_ci_high_pp=pct(hi), n_pairs=len(diffs), **tst,
            )
        pv = [cats[b]["wilcoxon_p"] if cats[b] else None for b in CLASSIFIED]
        qv = bh_q(pv)
        for i, b in enumerate(CLASSIFIED):
            if cats[b]:
                cats[b]["bh_q_wilcoxon"] = round(qv[i], 6) if qv[i] is not None else None
        ranked_abs = sorted([(b, cats[b]["median_pp"]) for b in CLASSIFIED if cats[b]], key=lambda x: -abs(x[1]))
        out[n] = dict(severity=sev, nace_r2=n, sample=label, n_pairs=len(common), countries=common,
                      categories=cats, ranked_abs=ranked_abs)
    return out


change_out = {}
for sev in SEVS:
    change_out[sev] = dict(
        main=change_1424(sev, NACE, COMP_MAIN, FAT_MIN_MAIN, True, "main"),
        all_valid=change_1424(sev, NACE, 0.0, 0, True, "all_valid_flagfree"),
    )

# ---------------- sensitivity ----------------
sens_comp = {}
for t in list(COMP_THRESHOLDS) + [0.0]:
    key = "all_valid" if t == 0.0 else str(t)
    sens_comp[key] = {}
    for sev in SEVS:
        sens_comp[key][sev] = {}
        for n in SENS_DOMAINS:
            ctry = sorted([g for g in COUNTRIES if is_main(sev, panel[("2024", g, sev, n)], t, FAT_MIN_MAIN)])
            comp = composition("2024", sev, n, ctry, "sum_cls")
            sens_comp[key][sev][n] = dict(
                n=len(ctry), countries=ctry,
                completeness_median=round(st.median([panel[("2024", g, sev, n)]["completeness"] for g in ctry]), 4) if ctry else None,
                medians_pp={b: (comp["categories"][b]["median_pp"] if comp["categories"][b] else None) for b in CLASSIFIED},
            )

sens_fat = {}
for fmin in FAT_THRESHOLDS:
    sens_fat[str(fmin)] = {}
    for n in SENS_DOMAINS:
        ctry = sorted([g for g in COUNTRIES if is_main("FAT", panel[("2024", g, "FAT", n)], COMP_MAIN, fmin)])
        comp = composition("2024", "FAT", n, ctry, "sum_cls")
        pd = paired_diff("2024", [n], COMP_MAIN, fmin, True, "comp90_fat%d" % fmin)[n]
        sens_fat[str(fmin)][n] = dict(
            n_fat=len(ctry), fat_countries=ctry,
            fat_medians_pp={b: (comp["categories"][b]["median_pp"] if comp["categories"][b] else None) for b in CLASSIFIED},
            n_pairs=pd["n_pairs"], pairs=pd["countries"],
            paired_medians_pp={b: (pd["categories"][b]["median_pp"] if pd["categories"][b] else None) for b in CLASSIFIED},
        )

denom_sens = {}
for sev in SEVS:
    denom_sens[sev] = {}
    for n in SENS_DOMAINS:
        ctry = sorted([g for g in COUNTRIES if is_main(sev, panel[("2024", g, sev, n)])])
        c_cls = composition("2024", sev, n, ctry, "sum_cls")
        c_tot = composition("2024", sev, n, ctry, "total")
        denom_sens[sev][n] = dict(
            n=len(ctry),
            sum_cls_medians_pp={b: (c_cls["categories"][b]["median_pp"] if c_cls["categories"][b] else None) for b in CLASSIFIED},
            total_medians_pp={b: (c_tot["categories"][b]["median_pp"] if c_tot["categories"][b] else None) for b in CLASSIFIED},
            completeness_of_sample_median=round(st.median([panel[("2024", g, sev, n)]["completeness"] for g in ctry]), 4) if ctry else None,
        )

# EU27_2020 aggregate reference
eu27 = {}
for y in MAIN_YEARS:
    eu27[y] = {}
    for sev in SEVS:
        eu27[y][sev] = {}
        for n in NACE:
            tot, _ = cell(n, "TOTAL", sev, "EU27_2020", y)
            cnts = {b: (cell(n, b, sev, "EU27_2020", y)[0] or 0.0) for b in CLASSIFIED}
            scl = sum(cnts.values())
            fls = 0
            for b in ["TOTAL"] + CLASSIFIED + [UNK]:
                _, f = cell(n, b, sev, "EU27_2020", y)
                if f:
                    fls += 1
            eu27[y][sev][n] = dict(
                total=tot, sum_cls=scl,
                completeness=round(scl / tot, 4) if tot else None,
                shares_pp={b: round(100.0 * cnts[b] / scl, 4) for b in CLASSIFIED} if scl else None,
                flag_cells=fls,
            )

# 2014 flag inclusion/exclusion sensitivity
flag_incl = {}
for sev in SEVS:
    flag_incl[sev] = {}
    for n in SENS_DOMAINS:
        excl = [g for g in COUNTRIES if is_main(sev, panel[("2014", g, sev, n)], COMP_MAIN, FAT_MIN_MAIN, True)]
        incl = [g for g in COUNTRIES if is_main(sev, panel[("2014", g, sev, n)], COMP_MAIN, FAT_MIN_MAIN, False)]
        ce = composition("2014", sev, n, excl, "sum_cls")
        ci = composition("2014", sev, n, incl, "sum_cls")
        flag_incl[sev][n] = dict(
            n_excl=len(excl), n_incl=len(incl),
            added_countries=sorted(set(incl) - set(excl)),
            excl_medians_pp={b: (ce["categories"][b]["median_pp"] if ce["categories"][b] else None) for b in CLASSIFIED},
            incl_medians_pp={b: (ci["categories"][b]["median_pp"] if ci["categories"][b] else None) for b in CLASSIFIED},
        )

# section-level FAT count threshold sensitivity (2024, all nace)
sec_fat = {}
for thr in SEC_FAT_THRESHOLDS:
    key = str(thr)
    sec_fat[key] = {}
    for n in NACE:
        elig_fat = []
        for g in COUNTRIES:
            pf = panel[("2024", g, "FAT", n)]
            if not pf["valid"] or pf["country_flag_cells"] > 0:
                continue
            if pf["completeness"] < COMP_MAIN - 1e-12:
                continue
            if pf["total"] is None or pf["total"] < thr:
                continue
            elig_fat.append(g)
        comp = composition("2024", "FAT", n, elig_fat, "sum_cls")
        pairs = []
        for g in elig_fat:
            pg = panel[("2024", g, "D_GE4", n)]
            if pg["valid"] and pg["country_flag_cells"] == 0 and pg["completeness"] >= COMP_MAIN - 1e-12:
                pairs.append(g)
        pd = paired_diff("2024", [n], COMP_MAIN, 0, True, "secfat_%d" % thr)[n]
        # keep only pairs whose FAT side satisfies section threshold
        pd_sec = [g for g in pd["countries"] if g in elig_fat]
        cats_sec = {}
        for b in CLASSIFIED:
            diffs = [(panel[("2024", g, "FAT", n)]["counts"][b] / panel[("2024", g, "FAT", n)]["sum_cls"]) -
                     (panel[("2024", g, "D_GE4", n)]["counts"][b] / panel[("2024", g, "D_GE4", n)]["sum_cls"]) for g in pd_sec]
            cats_sec[b] = pct(st.median(diffs)) if diffs else None
        fat_vals = [panel[("2024", g, "FAT", n)]["total"] for g in elig_fat]
        sec_fat[key][n] = dict(
            n_fat=len(elig_fat), section_fat_median=round(st.median(fat_vals), 1) if fat_vals else None,
            n_sec_fat_ge10=sum(1 for v in fat_vals if v is not None and v >= 10),
            n_sec_fat_ge20=sum(1 for v in fat_vals if v is not None and v >= 20),
            fat_medians_pp={b: (comp["categories"][b]["median_pp"] if comp["categories"][b] else None) for b in CLASSIFIED},
            n_pairs=len(pd_sec), paired_medians_pp=cats_sec,
        )

# broad groups sensitivity (D_GE4 pools across sections; FAT too sparse)
BROAD = {"goods_A_F": ["A", "B", "C", "D", "E", "F"],
         "services_G_S": ["G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S"]}
broad = {}
for y in MAIN_YEARS:
    broad[y] = {}
    for sev in SEVS:
        broad[y][sev] = {}
        for gname, secs in BROAD.items():
            elig = []
            pooled = {}
            for g in COUNTRIES:
                okg = True
                cnt = {b: 0.0 for b in CLASSIFIED}
                for n in secs:
                    p = panel[(y, g, sev, n)]
                    if not is_main(sev, p):
                        okg = False
                        break
                    for b in CLASSIFIED:
                        cnt[b] += p["counts"][b]
                if okg and sum(cnt.values()) > 0:
                    elig.append(g)
                    pooled[g] = cnt
            if not elig:
                broad[y][sev][gname] = dict(n=0, countries=[], sections=secs, medians_pp=None, reportable=False)
                continue
            med = {}
            for b in CLASSIFIED:
                vals = [pooled[g][b] / sum(pooled[g].values()) for g in elig]
                med[b] = pct(st.median(vals))
            broad[y][sev][gname] = dict(n=len(elig), countries=sorted(elig), sections=secs,
                                        medians_pp=med, reportable=len(elig) >= MIN_N_REPORT)

# annual descriptive series (national TOTAL)
annual = {}
for y in YEARS:
    annual[y] = {}
    for sev in SEVS:
        ctry = sorted([g for g in COUNTRIES if is_main(sev, panel[(y, g, sev, "TOTAL")])])
        med = {}
        for b in CLASSIFIED:
            vals = [panel[(y, g, sev, "TOTAL")]["counts"][b] / panel[(y, g, sev, "TOTAL")]["sum_cls"] for g in ctry]
            med[b] = pct(st.median(vals)) if vals else None
        annual[y][sev] = dict(
            n=len(ctry), countries=ctry,
            n_flagged_countries=len(flag_countries_by_year.get(y, [])),
            flagged_countries=flag_countries_by_year.get(y, []),
            medians_pp=med,
        )

# flags summary 2008-2024
flags_summary = {}
for y in YEARS_ALL:
    by_type = Counter()
    geos = set()
    for k, fl in S.items():
        if k[5] in COUNTRIES and k[6] == y:
            by_type[fl] += 1
            geos.add(k[5])
    flags_summary[y] = dict(total=sum(by_type.values()), by_type=dict(by_type),
                            n_geos=len(geos), geos=sorted(geos))

# FAT section count distribution within 2024 main FAT sample
fat_count_dist = {}
for y in MAIN_YEARS:
    fat_count_dist[y] = {}
    for n in NACE:
        ctry = [g for g in COUNTRIES if is_main("FAT", panel[(y, g, "FAT", n)])]
        vals = [panel[(y, g, "FAT", n)]["total"] for g in ctry if panel[(y, g, "FAT", n)]["total"] is not None]
        med, q1, q3 = q4(vals)
        fat_count_dist[y][n] = dict(
            n=len(vals), median=round(med, 1) if med is not None else None,
            q1=round(q1, 1) if q1 is not None else None, q3=round(q3, 1) if q3 is not None else None,
            min=min(vals) if vals else None, max=max(vals) if vals else None,
            n_ge10=sum(1 for v in vals if v >= 10), n_ge20=sum(1 for v in vals if v >= 20),
            n_ge50=sum(1 for v in vals if v >= 50),
        )

# reportable sets: industries with main n >= 10
reportable_2024 = {
    "D_GE4_composition": sorted([n for n in NACE if sample_flow["2024"]["D_GE4"][n]["n_main"] >= MIN_N_REPORT]),
    "FAT_composition": sorted([n for n in NACE if sample_flow["2024"]["FAT"][n]["n_main"] >= MIN_N_REPORT]),
    "D_GE4_paired_main": sorted([n for n in NACE if paired_out["2024"]["main"][n]["n_pairs"] >= MIN_N_REPORT]),
    "FAT_paired_main": sorted([n for n in NACE if paired_out["2024"]["main"][n]["n_pairs"] >= MIN_N_REPORT]),
    "FAT_count_adequate_2024": sorted([n for n in NACE if sample_flow["2024"]["FAT"][n]["n_main"] >= MIN_N_REPORT
                                       and fat_count_dist["2024"][n]["median"] is not None and fat_count_dist["2024"][n]["median"] >= 5]),
    "FAT_count_adequate_2014": sorted([n for n in NACE if sample_flow["2014"]["FAT"][n]["n_main"] >= MIN_N_REPORT
                                       and fat_count_dist["2014"][n]["median"] is not None and fat_count_dist["2014"][n]["median"] >= 5]),
}

# ---------------- CSV outputs ----------------
# 1. panel
with (S2 / "injury_industry_panel.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["year", "geo", "severity", "nace_r2", "total", "sum_cls", "completeness", "valid",
                "zero_report", "n_missing_cls", "flag_cells_stratum", "country_flag_cells",
                "national_fat_total"] + CLASSIFIED + [UNK])
    for y in YEARS:
        for g in COUNTRIES:
            for sev in SEVS:
                for n in NACE:
                    p = panel[(y, g, sev, n)]
                    w.writerow([y, g, sev, n, p["total"], round(p["sum_cls"], 1),
                                round(p["completeness"], 6) if p["completeness"] is not None else None,
                                int(p["valid"]), int(p["zero_report"]), p["n_missing_cls"],
                                p["flag_cells_stratum"], p["country_flag_cells"], p["national_fat_total"]]
                               + [p["counts"][b] for b in CLASSIFIED] + [p["unk"]])

# 2. composition 2014/2024
with (S2 / "injury_industry_composition_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["nace_r2", "nace_label_en", "bodypart", "bodypart_label_en",
                "ge4_2014_main_n", "ge4_2014_main_median_pp", "ge4_2014_allvalid_median_pp",
                "ge4_2024_main_n", "ge4_2024_main_median_pp", "ge4_2024_allvalid_median_pp",
                "fat_2014_main_n", "fat_2014_main_median_pp",
                "fat_2024_main_n", "fat_2024_main_median_pp", "fat_2024_allvalid_median_pp"])
    for n in NACE:
        for b in CLASSIFIED:
            g14m = composition_out["2014"]["D_GE4"][n]["main"]
            g24m = composition_out["2024"]["D_GE4"][n]["main"]
            g14a = composition_out["2014"]["D_GE4"][n]["all_valid"]
            g24a = composition_out["2024"]["D_GE4"][n]["all_valid"]
            f14m = composition_out["2014"]["FAT"][n]["main"]
            f24m = composition_out["2024"]["FAT"][n]["main"]
            f24a = composition_out["2024"]["FAT"][n]["all_valid"]
            w.writerow([n, NACE_LABEL[n], b, BODY_LABEL[b],
                        g14m["n"], g14m["categories"][b]["median_pp"] if g14m["categories"][b] else None,
                        g14a["categories"][b]["median_pp"] if g14a["categories"][b] else None,
                        g24m["n"], g24m["categories"][b]["median_pp"] if g24m["categories"][b] else None,
                        g24a["categories"][b]["median_pp"] if g24a["categories"][b] else None,
                        f14m["n"], f14m["categories"][b]["median_pp"] if f14m["categories"][b] else None,
                        f24m["n"], f24m["categories"][b]["median_pp"] if f24m["categories"][b] else None,
                        f24a["categories"][b]["median_pp"] if f24a["categories"][b] else None])

# 3. paired diff
with (S2 / "injury_industry_paired_diff_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["nace_r2", "nace_label_en", "bodypart", "bodypart_label_en",
                "main2014_n_pairs", "main2014_median_pp", "main2014_n_pos", "main2014_n_neg", "main2014_wilcoxon_p", "main2014_bh_q",
                "main2024_n_pairs", "main2024_median_pp", "main2024_n_pos", "main2024_n_neg", "main2024_wilcoxon_p", "main2024_bh_q",
                "comp90_2024_n_pairs", "comp90_2024_median_pp",
                "allvalid2014_n_pairs", "allvalid2014_median_pp",
                "allvalid2024_n_pairs", "allvalid2024_median_pp"])
    for n in NACE:
        for b in CLASSIFIED:
            def get(y, var, field):
                c = paired_out[y][var][n]["categories"][b]
                return None if c is None else c[field]
            w.writerow([n, NACE_LABEL[n], b, BODY_LABEL[b],
                        paired_out["2014"]["main"][n]["n_pairs"], get("2014", "main", "median_pp"),
                        get("2014", "main", "n_positive"), get("2014", "main", "n_negative"),
                        get("2014", "main", "wilcoxon_p"), get("2014", "main", "bh_q_wilcoxon"),
                        paired_out["2024"]["main"][n]["n_pairs"], get("2024", "main", "median_pp"),
                        get("2024", "main", "n_positive"), get("2024", "main", "n_negative"),
                        get("2024", "main", "wilcoxon_p"), get("2024", "main", "bh_q_wilcoxon"),
                        paired_out["2024"]["comp90"][n]["n_pairs"], get("2024", "comp90", "median_pp"),
                        paired_out["2014"]["all_valid"][n]["n_pairs"], get("2014", "all_valid", "median_pp"),
                        paired_out["2024"]["all_valid"][n]["n_pairs"], get("2024", "all_valid", "median_pp")])

# 4. change
with (S2 / "injury_industry_change_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["severity", "nace_r2", "nace_label_en", "bodypart", "bodypart_label_en",
                "main_n_pairs", "main_median_change_pp", "main_n_up", "main_n_down",
                "main_wilcoxon_p", "main_bh_q", "allvalid_median_change_pp"])
    for sev in SEVS:
        for n in NACE:
            for b in CLASSIFIED:
                c = change_out[sev]["main"][n]["categories"][b]
                a = change_out[sev]["all_valid"][n]["categories"][b]
                w.writerow([sev, n, NACE_LABEL[n], b, BODY_LABEL[b],
                            change_out[sev]["main"][n]["n_pairs"],
                            c["median_pp"] if c else None, c["n_up"] if c else None,
                            c["n_down"] if c else None, c["wilcoxon_p"] if c else None,
                            c["bh_q_wilcoxon"] if c else None,
                            a["median_pp"] if a else None])

# ---------------- results JSON ----------------
out = dict(
    meta=dict(
        dataset="hsw_n2_06",
        title=d.get("label"),
        doi="10.2908/HSW_N2_06",
        api_updated=d.get("updated"),
        unit="NR",
        years=YEARS, years_all_in_cache=YEARS_ALL, main_years=list(MAIN_YEARS),
        n_countries=len(COUNTRIES), countries=COUNTRIES, aggregates=AGG,
        nace_r2=NACE, nace_labels=NACE_LABEL,
        bodypart=["TOTAL"] + CLASSIFIED + [UNK], bodypart_labels=BODY_LABEL,
        main_rules=dict(
            denominator="share = count / sum_cls, sum_cls = BP1..BP7 + OTH (all 8 classified categories)",
            completeness="completeness = sum_cls / TOTAL",
            valid="TOTAL > 0, sum_cls > 0, all 8 classified cells present",
            main_rule="valid & completeness >= %.2f & country-year flag-free; FAT additionally national FAT total (nace TOTAL) >= %d" % (COMP_MAIN, FAT_MIN_MAIN),
            flag_rule="exclude country-year with any status flag across all cells (2014: BE, EL, FR, NL, NO; 2024: none)",
            paired_rule="same country-year, both D_GE4 and FAT satisfy the main rule in the same nace_r2 stratum",
            reportable_rule="nace with main n >= %d only enter ranking/conclusions; others supplementary only" % MIN_N_REPORT,
            bootstrap=dict(B=B, seed=SEED, unit="country"),
            permutation=dict(N=N_PERM),
            bh="Benjamini-Hochberg within the 8 body-part categories per stratum",
        ),
    ),
    checks_passed=checks, fails=fails,
    stage1_alignment=dict(
        valid_ge90_2014_D_GE4=[v14, g14], valid_ge90_2024_D_GE4=[v24, g24],
        valid_ge90_2014_FAT=[fv14, fg14], valid_ge90_2024_FAT=[29, fg24],
        fat_2024_total_present=30, fat_2024_zero_rows=1, fat_2024_valid=29,
        completeness_median_2014_D_GE4=comp_median("2014", "D_GE4", True),
        completeness_median_2024_D_GE4=comp_median("2024", "D_GE4", True),
        completeness_median_2014_FAT=comp_median("2014", "FAT", True),
        completeness_median_2024_FAT_total_present=comp_median("2024", "FAT", True),
        completeness_median_2024_FAT_valid_only=comp_median("2024", "FAT"),
        rounding=dict(n_sum_gt_total=n_sum_gt_total, max_abs_identity_resid=max_abs_ident,
                      max_abs_identity_resid_main_years=max_abs_ident_main,
                      max_over_total=max_val_over_total, max_completeness=max_comp,
                      n_main_over_total=n_main_over_total),
        main_national_2024_D_GE4=n_main_24_ge4, main_national_2024_FAT=n_main_24_fat,
        main_national_2014_D_GE4=sum(1 for g in COUNTRIES if is_main("D_GE4", panel[("2014", g, "D_GE4", "TOTAL")])),
        main_national_2014_FAT=sum(1 for g in COUNTRIES if is_main("FAT", panel[("2014", g, "FAT", "TOTAL")])),
        paired_2024_all_valid=29, paired_2024_comp90=17, paired_2024_main=12,
        flag_countries=dict((y, flag_countries_by_year.get(y, [])) for y in YEARS),
    ),
    sample_flow=sample_flow,
    composition=composition_out,
    paired_fat_minus_ge4=paired_out,
    change_2014_2024=change_out,
    sensitivity=dict(
        completeness_thresholds=sens_comp,
        fat_count_thresholds=sens_fat,
        denominator=denom_sens,
        eu27_reference=eu27,
        flag_inclusion_2014=flag_incl,
        section_fat_count_thresholds=sec_fat,
        broad_groups=broad,
    ),
    fat_section_count_dist=fat_count_dist,
    reportable=reportable_2024,
    annual_series=annual,
    flags=flags_summary,
)
(S2 / "results_stage2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- console summary ----------------
print("ASSERTIONS", checks, "FAILS", len(fails), fails[:5])
print("ROUNDING", dict(n_sum_gt_total=n_sum_gt_total, max_abs_diff=max_abs_ident,
                       max_over_total=max_val_over_total, max_completeness=max_comp,
                       n_main_over_total=n_main_over_total))
print("PANEL ROWS", len(panel))
for y in MAIN_YEARS:
    for sev in SEVS:
        av = composition_out[y][sev]["TOTAL"]["all_valid"]
        print("NAT-ALLVALID", y, sev, "n=", av["n"], "top5=", av["ranked"][:5])
for y in MAIN_YEARS:
    for sev in SEVS:
        c = composition_out[y][sev]["TOTAL"]["main"]
        print("NAT", y, sev, "n=", c["n"], "top5=", c["ranked"][:5])
    for n in ["TOTAL", "A", "C", "F", "G", "H"]:
        c = composition_out[y]["D_GE4"][n]["main"]
        print("  GE4", y, n, "n=", c["n"], "top4=", c["ranked"][:4])
for y in MAIN_YEARS:
    for var in ("main", "comp90", "all_valid"):
        pd = paired_out[y][var]["TOTAL"]
        print("PAIR", y, var, "n=", pd["n_pairs"],
              [(b, pd["categories"][b]["median_pp"], pd["categories"][b]["n_positive"], pd["categories"][b]["wilcoxon_p"]) for b in ["BP7", "BP5", "BP1", "BP4", "BP6", "BP3"]])
print("PAIR 2024 main by nace BP7/BP5:")
for n in NACE:
    pd = paired_out["2024"]["main"][n]
    if pd["n_pairs"] >= 1:
        print(" ", n, "n=", pd["n_pairs"], "BP7=", pd["categories"]["BP7"]["median_pp"] if pd["categories"]["BP7"] else None,
              "BP5=", pd["categories"]["BP5"]["median_pp"] if pd["categories"]["BP5"] else None,
              "BP1=", pd["categories"]["BP1"]["median_pp"] if pd["categories"]["BP1"] else None)
print("CHANGE main nace TOTAL:")
for sev in SEVS:
    ch = change_out[sev]["main"]["TOTAL"]
    print(" ", sev, "n=", ch["n_pairs"], [(b, ch["categories"][b]["median_pp"], ch["categories"][b]["n_up"], ch["categories"][b]["n_down"]) for b in ["BP5", "BP6", "BP7", "BP1", "BP4"]])
print("REPORTABLE", reportable_2024)
print("FAT count dist 2024 TOTAL", fat_count_dist["2024"]["TOTAL"])
print("SENS fat thresholds TOTAL:", {k: (v["TOTAL"]["n_fat"], v["TOTAL"]["n_pairs"], v["TOTAL"]["paired_medians_pp"]["BP7"]) for k, v in sens_fat.items()})
print("SENS comp TOTAL D_GE4:", {k: (v["D_GE4"]["TOTAL"]["n"], v["D_GE4"]["TOTAL"]["medians_pp"]["BP5"]) for k, v in sens_comp.items()})
print("SEC FAT thr 2024 A/C/F/H:", {k: {n: (sec_fat[k][n]["n_fat"], sec_fat[k][n]["n_sec_fat_ge10"], sec_fat[k][n]["n_pairs"]) for n in ["A", "C", "F", "H"]} for k in sec_fat})
print("BROAD 2024:", {sev: {g: (broad["2024"][sev][g]["n"], broad["2024"][sev][g]["medians_pp"]) for g in BROAD if broad["2024"][sev][g]["medians_pp"]} for sev in SEVS})
print("EU27 2024:", {sev: {n: (eu27["2024"][sev][n]["completeness"], eu27["2024"][sev][n]["shares_pp"]["BP5"] if eu27["2024"][sev][n]["shares_pp"] else None) for n in ["TOTAL", "A", "C", "F"]} for sev in SEVS})
print("ANNUAL n main D_GE4", [(y, annual[y]["D_GE4"]["n"], annual[y]["D_GE4"]["n_flagged_countries"]) for y in YEARS])
print("ANNUAL n main FAT", [(y, annual[y]["FAT"]["n"]) for y in YEARS])
