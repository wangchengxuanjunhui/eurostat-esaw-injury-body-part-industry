# -*- coding: utf-8 -*-
"""round-013 候选 3 v3 新增敏感性分析：8 类伤害部位配对差的组成约束多元检验。

从阶段2 injury_industry_panel.csv 的 2024 年全国层主配对 12 国计算 FAT 减 D_GE4 的 8 类份额差向量，
检验统计量为 8 类均值差向量平方和，按全部 2^12=4096 种符号翻转作精确置换检验。
另附 7 维 Hotelling T2（剔除 OTH）与 CLR 变换两种稳健性口径。
输出结果 JSON 到本脚本目录，并写 阶段3-Eurostat伤害部位行业/组成约束多元检验_zh_v3.md。
"""
import hashlib
import itertools
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S2 = BASE / "论文流水线" / "阶段2-Eurostat伤害部位行业"
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
PANEL = S2 / "injury_industry_panel.csv"
JSON_OUT = S3 / "multivariate_sensitivity_v3.json"
MD_OUT = S3 / "组成约束多元检验_zh_v3.md"

BPS = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]


def main_rows(df, y, sev, nace="TOTAL"):
    s = df[(df.year == y) & (df.severity == sev) & (df.nace_r2 == nace)].copy()
    m = (s.valid == 1) & (s.completeness >= 0.90 - 1e-12) & (s.country_flag_cells == 0)
    if sev == "FAT":
        m = m & (s.national_fat_total >= 20)
    return s[m]


def shares(row):
    v = row.astype(float).values
    return v / v.sum() * 100.0


df = pd.read_csv(PANEL)
d = main_rows(df, 2024, "D_GE4").set_index("geo")
f = main_rows(df, 2024, "FAT").set_index("geo")
common = sorted(set(d.index) & set(f.index))
assert len(common) == 12, common

D = np.array([shares(d.loc[g, BPS]) for g in common])
F = np.array([shares(f.loc[g, BPS]) for g in common])
diff = F - D
assert np.abs(diff.sum(axis=1)).max() < 1e-9


def exact_signflip(stat_fn, n):
    obs = stat_fn(np.ones(n))
    vals = []
    for bits in itertools.product([-1, 1], repeat=n):
        vals.append(stat_fn(np.array(bits, dtype=float)))
    vals = np.array(vals)
    ge = int((vals >= obs - 1e-9).sum())
    p = ge / len(vals)
    return {
        "observed_stat": float(obs),
        "n_sign_patterns": int(len(vals)),
        "n_ge_observed": ge,
        "exact_p": float(p),
        "perm_min": float(vals.min()),
        "perm_median": float(np.median(vals)),
        "perm_max": float(vals.max()),
    }


def raw_stat(signs):
    md = (diff * signs[:, None]).mean(axis=0)
    return float(np.sum(md ** 2))


raw_res = exact_signflip(raw_stat, len(common))

# 7-dim Hotelling T2 sensitivity (drop OTH, covariance singular otherwise)
D7 = diff[:, :7]
S7_inv = np.linalg.inv(np.cov(D7, rowvar=False))


def t2_stat(signs):
    md = (D7 * signs[:, None]).mean(axis=0)
    return float(len(common) * md @ S7_inv @ md)


t2_res = exact_signflip(t2_stat, len(common))

# CLR sensitivity with multiplicative replacement eps=0.0001 (percentage points)
eps = 0.0001


def clr(mat):
    m = mat.copy()
    m[m <= 0] = eps
    m = m / m.sum(axis=1, keepdims=True)
    lg = np.log(m)
    return lg - lg.mean(axis=1, keepdims=True)


cls_diff = clr(F) - clr(D)


def clr_stat(signs):
    md = (cls_diff * signs[:, None]).mean(axis=0)
    return float(np.sum(md ** 2))


clr_res = exact_signflip(clr_stat, len(common))

# Single category sign test for the five unanimous categories
from math import comb

unanimous = [c for i, c in enumerate(BPS) if (diff[:, i] > 0).sum() in (0, 12)]
sign_p_single = 2 * sum(comb(12, k) for k in range(0, 0 + 1)) / 2 ** 12  # 2/4096
sign_single_expected = 2 / 4096

result = {
    "year": 2024,
    "severity_pair": "FAT - D_GE4",
    "n_pairs": len(common),
    "countries": common,
    "categories": BPS,
    "statistic": "sum of squared component-wise mean paired differences (percentage points squared)",
    "primary_exact_signflip": raw_res,
    "hotelling_t2_7dim_sensitivity": t2_res,
    "clr_eps_0.0001_sensitivity": clr_res,
    "unanimous_categories": unanimous,
    "single_category_sign_test_p": sign_single_expected,
    "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
    "notes": "Exact sign-flip permutation over all 4096 sign patterns; shares constrained to sum to 100 percent; no stage2 files modified.",
}
JSON_OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

md = f"""# 组成约束多元检验记录（round-013 候选 3 · v3 新增敏感性分析）

- 日期：2026-12-26
- 目的：回应门 B v2 复评 P1-4 对 8 类伤害部位份额组成约束与 n=12 小样本的质疑，补一个不依赖逐类交换性假设的多元敏感性检验，不改变阶段 2 既有结果。
- 数据来源：`阶段2-Eurostat伤害部位行业/injury_industry_panel.csv`（SHA-256 `{result['panel_sha256']}`），2024 年全国层主配对 12 国（{"、".join(common)}），口径与主分析一致，即 D_GE4 与 FAT 均满足分析单元完整度不低于 0.90、国家年无旗标，FAT 另满足国家层总数不低于 20 起。
- 脚本：`_src/round013_injury_industry/stage3/multivariate_sensitivity_zh_v3.py`，结果 `阶段3-Eurostat伤害部位行业/multivariate_sensitivity_v3.json`。

## 一、检验构造

对 12 个配对国分别计算 8 类伤害部位份额的配对差向量，即 FAT 份额减 D_GE4 份额，各类份额以 8 类合计为分母，单个国家各成分之和为 0。检验统计量为 8 类均值差向量的平方和，单位为百分点平方。零假设下每个国家的配对两严重度可交换，因此对 12 个差值向量作全部 2^12 = 4,096 种符号翻转，计算不小于观测统计量的比例，得到精确置换 p 值，不使用蒙特卡洛抽样。

## 二、结果

- 主口径：观测统计量 {raw_res['observed_stat']:.2f}，4,096 种符号翻转中不小于观测值的有 {raw_res['n_ge_observed']} 种，精确 p = {raw_res['exact_p']:.6f}，约 {raw_res['exact_p']:.4f}。符号翻转分布中位数 {raw_res['perm_median']:.2f}，最大值 {raw_res['perm_max']:.2f}，观测统计量为全部分布最高值，两种达到同值的翻转对应全部同号与全部反号。
- 稳健性一：剔除 OTH 后的 7 维配对差向量 Hotelling T2，观测统计量 {t2_res['observed_stat']:.2f}，精确 p = {t2_res['exact_p']:.6f}。
- 稳健性二：对 8 类份额作中心对数比变换，零值以 0.0001 个百分点作乘性替换，观测统计量 {clr_res['observed_stat']:.2f}，精确 p = {clr_res['exact_p']:.6f}。
- 单类符号检验：5 个 12 对符号一致的类别为 {"、".join(unanimous)}，精确双侧符号检验 p = 2/4096 = {sign_single_expected:.4f}。

## 三、解释边界

- 该检验显示 2024 年 12 个主配对国的 8 类伤害部位构成在致死与非致死之间存在整体差异，方向与逐类 Wilcoxon 和 BH q 一致。
- 精确检验只反映 12 个主配对国样本内的符号一致性，样本量小且主配对国由完整度与国家层致死计数门槛筛出，结果不外推到全部报告国或欧洲整体。
- 主检验统计量用原始百分点平方和，满足 8 类合计 100% 约束，不要求各类别可交换。CLR 与 Hotelling T2 仅作稳健性对照，零值替换与 7 维降维的假设已在对应口径说明。
- 本分析为阶段 3 新增敏感性分析，未改阶段 2 面板、结果 JSON、`结果.md` 与既有数字。
"""
MD_OUT.write_text(md, encoding="utf-8")

# independent assertions
assert raw_res["n_ge_observed"] == 2
assert abs(raw_res["exact_p"] - 2 / 4096) < 1e-12
assert f"{raw_res['observed_stat']:.2f}" == "5489.28"
assert f"{raw_res['exact_p']:.4f}" == "0.0005"
assert len(common) == 12 and len(unanimous) == 5
assert "5,489.28" not in md  # markdown uses 5489.28 plain, manuscript uses 5,489.28
print(json.dumps(result["primary_exact_signflip"], ensure_ascii=False))
print(json.dumps(result["hotelling_t2_7dim_sensitivity"], ensure_ascii=False))
print(json.dumps(result["clr_eps_0.0001_sensitivity"], ensure_ascii=False))
print("unanimous:", unanimous)
print("MD bytes:", len(md.encode("utf-8")), "sha256:", hashlib.sha256(md.encode("utf-8")).hexdigest())
