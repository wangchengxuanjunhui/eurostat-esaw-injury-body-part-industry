# -*- coding: utf-8 -*-
"""round-013 候选 3 阶段 1 数据核查：hsw_n2_06（Accidents at work by NACE Rev. 2 activity
and part of body injured）。

只读本地缓存 hsw_n2_06_NR_sections_DGE4_FAT_all_years.json，不联网，不改任何稿件/台账/锁。
产出 stage1_injury_industry_check.json 与三张 CSV。
"""
import json, statistics as st, csv
from pathlib import Path
from collections import defaultdict, Counter

S1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-Eurostat伤害部位行业")
CACHE = S1 / "_cache"
YEARS = [str(y) for y in range(2008, 2025)]
MAIN = ("2014", "2024")
SEVS = ("D_GE4", "FAT")
BPS = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7"]
CLS = BPS + ["OTH"]           # 分类项（含 OTH，不含 UNK）
SECTIONS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
            "N", "O", "P", "Q", "R", "S", "T", "U"]
SEC_LABEL = {
    "A": "Agriculture, forestry and fishing", "B": "Mining and quarrying",
    "C": "Manufacturing", "D": "Electricity, gas, steam and air conditioning supply",
    "E": "Water supply; sewerage, waste management", "F": "Construction",
    "G": "Wholesale and retail trade", "H": "Transportation and storage",
    "I": "Accommodation and food service activities", "J": "Information and communication",
    "K": "Financial and insurance activities", "L": "Real estate activities",
    "M": "Professional, scientific and technical activities",
    "N": "Administrative and support service activities",
    "O": "Public administration and defence", "P": "Education",
    "Q": "Human health and social work activities", "R": "Arts, entertainment and recreation",
    "S": "Other service activities", "T": "Activities of households",
    "U": "Activities of extraterritorial organisations",
}
fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


def unpack(d):
    ids = d["id"]; sizes = d["size"]
    strides = {}; s = 1
    for dim in reversed(ids):
        strides[dim] = s; s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    V = {}; S = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        V[rec] = float(v)
    for k, v in d.get("status", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        S[rec] = v
    return V, S


def q4(xs):
    xs = sorted(xs)
    if not xs:
        return None, None, None
    if len(xs) == 1:
        return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return st.median(xs), q[0], q[2]


d = json.loads((CACHE / "hsw_n2_06_NR_sections_DGE4_FAT_all_years.json").read_text(encoding="utf-8"))
V, S = unpack(d)
ids = d["id"]
# dim order: freq, nace_r2, bodypart, severity, unit, geo, time
check(d.get("label") == "Accidents at work by NACE Rev. 2 activity and part of body injured", "title")
check(ids == ["freq", "nace_r2", "bodypart", "severity", "unit", "geo", "time"], "dim ids %s" % ids)
check(d.get("updated", "").startswith("2026-09-25"), "updated %s" % d.get("updated"))
bp_lab = dict(d["dimension"]["bodypart"]["category"]["label"])
geo_all = sorted(d["dimension"]["geo"]["category"]["index"].keys())
COUNTRIES = [g for g in geo_all if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")]
time_lab = sorted(d["dimension"]["time"]["category"]["index"].keys())
check(time_lab == YEARS, "time labels %s" % time_lab)
check(len(COUNTRIES) == 31, "countries %s" % len(COUNTRIES))
check(sorted(d["dimension"]["bodypart"]["category"]["index"].keys()) ==
      sorted(["TOTAL"] + BPS + ["OTH", "UNK"]), "bodypart cats")
check(sorted(d["dimension"]["severity"]["category"]["index"].keys()) == ["D_GE4", "FAT"], "severity cats")
check(sorted(d["dimension"]["nace_r2"]["category"]["index"].keys()) == sorted(["TOTAL"] + SECTIONS), "nace cats")

# TOTAL = classified (BP1..BP7 + OTH) + UNK 完整性等式检查（Eurostat 值有小整数舍入，最大偏差 3）
ident_max_abs = 0.0
ident_main_max_abs = 0.0
ident_abs_gt1 = 0
ident_abs_gt3 = 0
for k, v in V.items():
    if k[0] != "A" or k[4] != "NR":
        continue
    if k[2] == "TOTAL":
        cls = sum(V.get((k[0], k[1], b, k[3], k[4], k[5], k[6]), 0.0) or 0.0 for b in CLS)
        unk = V.get((k[0], k[1], "UNK", k[3], k[4], k[5], k[6]), 0.0) or 0.0
        diff = abs(v - (cls + unk))
        ident_max_abs = max(ident_max_abs, diff)
        if k[6] in MAIN:
            ident_main_max_abs = max(ident_main_max_abs, diff)
        if diff > 1:
            ident_abs_gt1 += 1
        if diff > 3:
            ident_abs_gt3 += 1
check(ident_main_max_abs <= 3, "TOTAL identity main max=%s" % ident_main_max_abs)


def gv(nace, sev, g, y, cat="TOTAL"):
    return V.get(("A", nace, cat, sev, "NR", g, y))


def cls_sum(nace, sev, g, y):
    return sum(V.get(("A", nace, b, sev, "NR", g, y), 0.0) or 0.0 for b in CLS)


def prof(nace, sev, g, y):
    """share among classified (BP1..BP7 + OTH); returns None if sum<=0."""
    s = cls_sum(nace, sev, g, y)
    if s <= 0:
        return None
    return {b: (V.get(("A", nace, b, sev, "NR", g, y), 0.0) or 0.0) / s for b in BPS}


def comp(nace, sev, g, y):
    """completeness = classified sum / TOTAL."""
    tot = gv(nace, sev, g, y)
    s = cls_sum(nace, sev, g, y)
    if not tot or tot <= 0:
        return None
    return s / tot


# ---- per-year coverage & completeness (national TOTAL nace) ----
cov = {}
for y in YEARS:
    cov[y] = {}
    for sev in SEVS:
        comps = []; zeros = []; missing = []; unk_sh = []
        for g in COUNTRIES:
            tot = gv("TOTAL", sev, g, y)
            s = cls_sum("TOTAL", sev, g, y)
            unk = V.get(("A", "TOTAL", "UNK", sev, "NR", g, y), 0.0) or 0.0
            if tot is None and s == 0 and unk == 0:
                missing.append(g)
                continue
            if tot is not None and tot > 0:
                comps.append((g, s / tot, s, tot, unk))
                if s + unk > 0:
                    unk_sh.append((g, unk / (s + unk)))
            if s <= 0 and (tot or 0) > 0:
                zeros.append(g)
        cs = [c[1] for c in comps]
        med, q1, q3 = q4(cs)
        th = Counter()
        for c in cs:
            for t in (0.80, 0.90, 0.95):
                if c >= t:
                    th[str(t)] += 1
        unks = [u for _, u in unk_sh]
        cov[y][sev] = dict(
            n_total_cells=sum(1 for k in V if k[3] == sev and k[6] == y and k[5] in COUNTRIES and k[1] == "TOTAL"),
            n_computable=len(comps), n_zero=len(zeros), zero=sorted(zeros),
            n_missing=len(missing), missing=sorted(missing),
            completeness_median=round(med, 4) if med is not None else None,
            completeness_q1=round(q1, 4) if q1 is not None else None,
            completeness_q3=round(q3, 4) if q3 is not None else None,
            completeness_min=round(min(cs), 4) if cs else None,
            completeness_max=round(max(cs), 4) if cs else None,
            n_ge_080=th["0.8"], n_ge_090=th["0.9"], n_ge_095=th["0.95"],
            unk_share_median=round(st.median(unks), 4) if unks else None,
            unk_share_max=round(max(unks), 4) if unks else None,
            n_unk_gt_20=sum(1 for u in unks if u > 0.20),
            n_sum_gt_total=sum(1 for c in comps if c[2] > c[3] + 1e-6),
        )

# ---- national-level median shares (all computable countries) ----
med_share = {}
for y in YEARS:
    med_share[y] = {}
    for sev in SEVS:
        ps = [prof("TOTAL", sev, g, y) for g in COUNTRIES]
        ps = [p for p in ps if p]
        med_share[y][sev] = {b: (round(st.median([p[b] for p in ps]), 6) if ps else None) for b in BPS}
        med_share[y][sev]["_n"] = len(ps)

# ---- 2024 national detail ----
detail = {}
for y in MAIN:
    for sev in SEVS:
        ps = {g: prof("TOTAL", sev, g, y) for g in COUNTRIES}
        ps = {g: p for g, p in ps.items() if p}
        ranked = sorted(((b, st.median([p[b] for p in ps.values()])) for b in BPS), key=lambda x: -x[1])
        detail[f"{sev}_{y}"] = dict(
            n=len(ps), countries=sorted(ps),
            top4=[dict(cat=b, median=round(v, 4),
                       q1=round(q4([p[b] for p in ps.values()])[1], 4),
                       q3=round(q4([p[b] for p in ps.values()])[2], 4)) for b, v in ranked[:4]],
            all={b: round(v, 6) for b, v in ranked},
        )

# ---- 2024 section-level: computable, completeness, top bodypart ----
sec_2024 = {}
for sev in SEVS:
    blocks = {}
    for n in ["TOTAL"] + SECTIONS:
        ps = {g: prof(n, sev, g, "2024") for g in COUNTRIES}
        ps = {g: p for g, p in ps.items() if p}
        comps = [c for c in (comp(n, sev, g, "2024") for g in ps) if c is not None]
        if not ps:
            continue
        top = max(((b, st.median([p[b] for p in ps.values()])) for b in BPS), key=lambda x: x[1])
        fat_total_vals = [gv(n, sev, g, "2024") for g in ps]
        blocks[n] = dict(
            n_countries=len(ps),
            median_share_top=round(top[1], 4), top_bodypart=top[0],
            comp_median=round(st.median(comps), 4) if comps else None,
            comp_min=round(min(comps), 4) if comps else None,
            n_comp_ge_090=sum(1 for c in comps if c >= 0.90),
            n_total_ge_20=sum(1 for v in fat_total_vals if v is not None and v >= 20),
            n_total_ge_50=sum(1 for v in fat_total_vals if v is not None and v >= 50),
        )
    sec_2024[sev] = blocks

# ---- paired FAT - D_GE4 within country (2024), by section ----
tgt_bps = ["BP7", "BP5", "BP1", "BP4", "BP6", "BP3"]
paired = {}
for n in ["TOTAL"] + SECTIONS:
    a = {g: prof(n, "D_GE4", g, "2024") for g in COUNTRIES}
    b = {g: prof(n, "FAT", g, "2024") for g in COUNTRIES}
    common = sorted(g for g in COUNTRIES if a.get(g) and b.get(g))
    if not common:
        continue
    # restrict to countries with completeness >= 0.90 in both severities for the main paired set
    strict = [g for g in common
              if (comp(n, "D_GE4", g, "2024") or 0) >= 0.90 and (comp(n, "FAT", g, "2024") or 0) >= 0.90]
    row = dict(n_pairs_all=len(common), n_pairs_ge090=len(strict), targets={})
    for t in tgt_bps:
        ds_all = [b[g][t] - a[g][t] for g in common]
        ds_st = [b[g][t] - a[g][t] for g in strict] if strict else []
        row["targets"][t] = dict(
            median_pp_all=round(st.median(ds_all) * 100, 2) if ds_all else None,
            n_positive_all=sum(1 for x in ds_all if x > 0),
            median_pp_ge090=round(st.median(ds_st) * 100, 2) if ds_st else None,
            n_positive_ge090=sum(1 for x in ds_st if x > 0),
        )
    paired[n] = row

# ---- paired 2014 -> 2024 change (national TOTAL nace), all computable both years ----
change = {}
for sev in SEVS:
    p14 = {g: prof("TOTAL", sev, g, "2014") for g in COUNTRIES}
    p24 = {g: prof("TOTAL", sev, g, "2024") for g in COUNTRIES}
    common = sorted(g for g in COUNTRIES if p14.get(g) and p24.get(g))
    strict = [g for g in common if (comp("TOTAL", sev, g, "2014") or 0) >= 0.90 and (comp("TOTAL", sev, g, "2024") or 0) >= 0.90]
    diffs = {}
    for b in BPS:
        ds_all = [p24[g][b] - p14[g][b] for g in common]
        ds_st = [p24[g][b] - p14[g][b] for g in strict]
        diffs[b] = dict(
            median_pp_all=round(st.median(ds_all) * 100, 2) if ds_all else None,
            n_up_all=sum(1 for x in ds_all if x > 0),
            median_pp_ge090=round(st.median(ds_st) * 100, 2) if ds_st else None,
            n_up_ge090=sum(1 for x in ds_st if x > 0),
        )
    ranked = sorted(diffs.items(), key=lambda kv: -abs(kv[1]["median_pp_all"] or 0))
    change[sev] = dict(n_common=len(common), common=common, n_common_ge090=len(strict),
                       top4=[dict(cat=b, **v) for b, v in ranked[:4]], all=diffs)

# ---- status flags ----
flag_summary = {}
flag_detail = {}
for y in YEARS:
    fc = Counter(); by_geo = defaultdict(Counter)
    for k, v in S.items():
        if k[5] in COUNTRIES and k[6] == y:
            fc[v] += 1
            by_geo[k[5]][v] += 1
    flag_summary[y] = dict(total=sum(fc.values()), by_type=dict(fc),
                           n_geos=len(by_geo),
                           top=[(g, dict(c)) for g, c in sorted(by_geo.items(), key=lambda x: -sum(x[1].values()))[:8]])
    if y in MAIN:
        by_sev = defaultdict(Counter)
        for k, v in S.items():
            if k[5] in COUNTRIES and k[6] == y:
                by_sev[k[3]][v] += 1
        flag_detail[y] = {sev: dict(by_sev[sev]) for sev in SEVS}

# ---- check 2024 radar cache subset equals ----
radar = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\选题雷达\_cache_round013")
rd = sorted(radar.glob("hsw_n2_06*.json"))
radar_ok = None
if rd:
    r = json.loads(rd[0].read_text(encoding="utf-8"))
    rid = r["id"]; rsize = r["size"]
    rstrides = {}; s = 1
    for dim in reversed(rid):
        rstrides[dim] = s; s *= rsize[rid.index(dim)]
    rrev = {}
    for dim in rid:
        cats = r["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rrev[dim] = {i: n for n, i in idx.items()}
    rv = {}
    for k, v in r.get("value", {}).items():
        pos = int(k)
        rec = tuple(rrev[dim][(pos // rstrides[dim]) % rsize[rid.index(dim)]] for dim in rid)
        rv[rec] = float(v)
    # compare 2024 slices restricted to params of radar (nace sections, severity both, geo all)
    sub = {k: v for k, v in V.items() if k[6] == "2024"}
    same = set(rv) == set(sub) and all(abs(rv[k] - sub[k]) < 1e-9 for k in rv)
    radar_ok = dict(radar_values=len(rv), full_2024_values=len(sub), same=same)

out = dict(
    meta=dict(dataset="hsw_n2_06",
              title=d.get("label"),
              doi="10.2908/HSW_N2_06",
              api_updated=d.get("updated"),
              unit="NR", severity=list(SEVS), years=YEARS,
              n_countries=len(COUNTRIES), countries=COUNTRIES,
              bodypart=[b for b in ["TOTAL"] + BPS + ["OTH", "UNK"]],
              bodypart_labels={k: bp_lab.get(k) for k in ["TOTAL"] + BPS + ["OTH", "UNK"]}),
    checks_passed=checks, fails=fails,
    identity_check=dict(max_abs_diff=ident_max_abs, main_years_max_abs_diff=ident_main_max_abs,
                        n_abs_gt1=ident_abs_gt1, n_abs_gt3=ident_abs_gt3),
    coverage=cov, median_share=med_share, detail=detail,
    section_2024=sec_2024, paired_fat_minus_ge4_2024=paired,
    change_2014_2024=change, flags=flag_summary, flag_detail=flag_detail,
    radar_subset_match=radar_ok,
)
(S1 / "stage1_injury_industry_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# CSV 1: country coverage 2014/2024
with (S1 / "country_coverage_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["year", "geo", "dge4_total", "fat_total", "dge4_clssum", "dge4_cov", "dge4_unk",
                "fat_clssum", "fat_cov", "fat_unk"])
    for y in MAIN:
        for g in COUNTRIES:
            dg = gv("TOTAL", "D_GE4", g, y); ft = gv("TOTAL", "FAT", g, y)
            ds = cls_sum("TOTAL", "D_GE4", g, y); fs = cls_sum("TOTAL", "FAT", g, y)
            w.writerow([y, g, dg, ft, round(ds, 1), round(ds / dg, 4) if dg else None,
                        round(V.get(("A", "TOTAL", "UNK", "D_GE4", "NR", g, y), 0.0) or 0.0, 1),
                        round(fs, 1), round(fs / ft, 4) if ft else None,
                        round(V.get(("A", "TOTAL", "UNK", "FAT", "NR", g, y), 0.0) or 0.0, 1)])

# CSV 2: 2024 section x bodypart median shares (D_GE4 and FAT)
with (S1 / "section_bodypart_median_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["nace_r2", "severity", "n_countries", "top_bodypart", "top_median"] +
               [b + "_median" for b in BPS])
    for sev in SEVS:
        for n in ["TOTAL"] + SECTIONS:
            ps = {g: prof(n, sev, g, "2024") for g in COUNTRIES}
            ps = {g: p for g, p in ps.items() if p}
            if not ps:
                continue
            meds = {b: st.median([p[b] for p in ps.values()]) for b in BPS}
            top = sec_2024[sev][n]["top_bodypart"]
            w.writerow([n, sev, len(ps), top, round(meds[top], 4)] +
                       [round(meds[b], 4) for b in BPS])

# CSV 3: 2024 paired FAT minus D_GE4 by section x target bodypart
with (S1 / "paired_fat_minus_ge4_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["nace_r2", "n_pairs_all", "n_pairs_ge090"] +
               ["%s_median_pp_all" % b for b in tgt_bps] + ["%s_n_positive_all" % b for b in tgt_bps] +
               ["%s_median_pp_ge090" % b for b in tgt_bps])
    for n in ["TOTAL"] + SECTIONS:
        if n not in paired:
            continue
        r = paired[n]
        w.writerow([n, r["n_pairs_all"], r["n_pairs_ge090"]] +
                   [r["targets"][b]["median_pp_all"] for b in tgt_bps] +
                   [r["targets"][b]["n_positive_all"] for b in tgt_bps] +
                   [r["targets"][b]["median_pp_ge090"] for b in tgt_bps])

print("ASSERTIONS", checks, "FAILS", len(fails), fails[:5])
print("countries", len(COUNTRIES), "years", time_lab)
for y in ("2014", "2024"):
    for sev in SEVS:
        c = cov[y][sev]
        print(y, sev, "comp", c["n_computable"], "zero", c["n_zero"], c["zero"],
              "missing", c["missing"], "med", c["completeness_median"], "min", c["completeness_min"],
              "ge90", c["n_ge_090"], "ge80", c["n_ge_080"], "ge95", c["n_ge_095"],
              "unkMed", c["unk_share_median"], "unkMax", c["unk_share_max"], "unk>20", c["n_unk_gt_20"])
    print(" detail", y, {sev: detail[f"{sev}_{y}"]["top4"] for sev in SEVS})
print("paired 2024 TOTAL", json.dumps(paired["TOTAL"], ensure_ascii=False))
for n in ["B", "F", "H", "C", "Q", "I", "M", "D"]:
    if n in paired:
        print("paired", n, {b: paired[n]["targets"][b] for b in ["BP7", "BP5"]})
for sev in SEVS:
    print("change", sev, change[sev]["n_common"], change[sev]["n_common_ge090"], change[sev]["top4"])
for y in YEARS:
    print("flags", y, flag_summary[y]["total"], flag_summary[y]["by_type"], flag_summary[y]["n_geos"])
print("radar", radar_ok)
