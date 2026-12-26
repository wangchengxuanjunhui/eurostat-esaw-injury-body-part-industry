# -*- coding: utf-8 -*-
"""由 v4 STROBE 清单生成 v5（对照 Manuscript_zh_v5_安全与环境工程.md）。"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
V4 = S3 / "STROBE_checklist_zh_v4.md"
V5 = S3 / "STROBE_checklist_zh_v5.md"
MS = S3 / "Manuscript_zh_v5_安全与环境工程.md"

MS_SHA = "062bd855d07f6b09e258c85d9b644a292c124d33f0dd7744c41e20e928bfa495"

t = V4.read_text(encoding="utf-8")
checks = []


def rep(old, new, label):
    global t
    n = t.count(old)
    checks.append({"label": label, "count": n, "ok": n == 1})
    assert n == 1, f"{label}: expected 1, got {n}"
    t = t.replace(old, new, 1)


rep("# STROBE 清单 · 中文投稿稿 v4（round-013 候选 3，拟投《安全与环境工程》）",
    "# STROBE 清单 · 中文投稿稿 v5（round-013 候选 3，拟投《安全与环境工程》）",
    "header")

rep("对应稿件 `Manuscript_zh_v4_安全与环境工程.md`（242 行，24,456 字符，非空白 22,389 字符，43,123 字节，SHA-256 723369d37e4913d18a70435537a1885ca0659ca17a5a026fd6b25103a1ef8598，题名 25 个汉字，中文摘要 298 word-like 含汉字 265 个，英文摘要 395 实词",
    "对应稿件 `Manuscript_zh_v5_安全与环境工程.md`（242 行，24,211 字符，非空白 22,144 字符，42,390 字节，SHA-256 062bd855d07f6b09e258c85d9b644a292c124d33f0dd7744c41e20e928bfa495，题名 25 个汉字，中文摘要 300 word-like 含汉字 267 个，英文摘要 395 实词",
    "meta_line")

# 1b 中文摘要字数与限定
rep("中文摘要 L9 为 298 word-like（汉字 265、token 33）", "中文摘要 L9 为 300 word-like（汉字 267、token 33）", "row1b_count")
rep("与另 1 个上下肢并列居首", "与 1 个上下肢并列居首", "row1b_tie")
rep("2014 年 11 对同向，跨年变化经 BH 校正的为下肢 1.47 与颈部 −0.20 个百分点，结论写明",
    "2014 年 11 对同向，非致死跨年变化经 BH 校正的为下肢 1.47 与颈部 −0.20 个百分点，结论写明",
    "row1b_nonfatal")

# 9 偏倚：补 UNK 残差占比
rep("瑞士 4.9%、荷兰 73.4% 与挪威 16.9% 低完整度与 15 国未入 FAT 主样本。§3.4 L148 与补充表 S5",
    "瑞士 4.9%、荷兰 73.4% 与挪威 16.9% 低完整度（三国未指明部位残差占官方 TOTAL 的 95.1%、26.6% 与 83.1%，仅瑞士与挪威占多数）与 15 国未入 FAT 主样本。§3.4 L148 与补充表 S5",
    "row9_unk")

# 18 主要发现总结：与 v5 L152 去重后一致
old18 = ("| 18 | 主要发现的总结 | §4 L152 | Reported | §4 L152 总结 2014 与 2024 年两个横断面间 21 个行业 8 类伤害部位构成与致死非致死严重度梯度方向异同，"
         "2024 年非致死全国层主样本 27 国中 21 个行业里 13 个以上肢为单独中位首位、7 个以下肢为单独中位首位、D 电力与燃气 BP5 与 BP6 并列首位，"
         "上肢份额 27.89% 至 53.38%，致死全国层主样本 14 国中全身与多处与头部居前，12 对主配对 50.62、16.02、8.68、−40.14 与 −31.99 个百分点，"
         "2014 年 11 对方向相同，跨年变化通过 BH 校正的为下肢 1.47 与颈部 −0.20 个百分点，两期国家集合不同，结果限于主样本国家，不作趋势推断与外推。 |")
new18 = ("| 18 | 主要发现的总结 | §4 L152 | Reported | §4 L152 总结 2014 与 2024 年两个横断面间 21 个行业 8 类伤害部位构成与致死非致死严重度梯度方向异同，"
         "2024 年非致死端以四肢居首，21 个行业里 13 个以上肢为单独中位首位、7 个以下肢为单独中位首位、D 电力与燃气 BP5 与 BP6 并列首位，"
         "致死端全身与多处与头部居前，12 对主配对方向与 2014 年 11 对一致，完整度门槛 0.80 至 0.95 与全部有效 29 对口径下方向稳定，"
         "逐类份额与配对差见 3.2 与 3.3 节及表2、表3，跨年变化通过 BH 校正的为非致死下肢 1.47 与颈部 −0.20 个百分点，两期国家集合不同，结果限于主样本国家，不作趋势推断与外推。 |")
rep(old18, new18, "row18")

# 19 局限：份额非风险短语已在 v5 L162 删除
rep("§4 L162 集中列生态学谬误风险、结果不能推个体风险、发生率或因果，份额非风险，完整度门槛 0.90 对应未指明部位残差不超过 10%",
    "§4 L162 集中列生态学谬误风险、结果不能推个体风险、发生率或因果，完整度门槛 0.90 对应未指明部位残差不超过 10%",
    "row19")

# 53 summary
rep("核对依据：`Manuscript_zh_v4_安全与环境工程.md` 242 行（24,456 字符，非空白 22,389 字符，43,123 字节，SHA-256 723369d37e4913d18a70435537a1885ca0659ca17a5a026fd6b25103a1ef8598，题名 25 个汉字，中文摘要 298 word-like 含汉字 265 个，英文摘要 395 实词",
    "核对依据：`Manuscript_zh_v5_安全与环境工程.md` 242 行（24,211 字符，非空白 22,144 字符，42,390 字节，SHA-256 062bd855d07f6b09e258c85d9b644a292c124d33f0dd7744c41e20e928bfa495，题名 25 个汉字，中文摘要 300 word-like 含汉字 267 个，英文摘要 395 实词",
    "summary_meta")
rep("本清单由 `check_numbers_zh_v4.py` 与文字锚点检查配合生成。",
    "本清单由 `check_numbers_zh_v5.py` 与文字锚点检查配合生成。",
    "summary_script")

# reconciliation bullet: append v5 bullet before v4 bullet
rep("- v4 已按门 B v3 复评 P0-4、P0-5 与 P1 四项及 P2 修订：",
    "- v5 已按门 B v4 复评 P1-1 至 P1-5 与可并入 P2 修订：中文摘要补非致死跨年变化限定并压到 300 word-like（267 汉字 + 33 token，删「另」1 字），"
    "2.4 与 §4 L158 把低完整度三国 UNK 残差占官方 TOTAL 比例改为面板复算的 95.1%、26.6% 与 83.1%，仅瑞士与挪威占多数，"
    "表3 注补行业列选 BP7、BP5、BP1 与 BP4 四类及其余四类的补充表 S4 指向，3.1 与表3 注补配对 n 差异的缺失国细节（CH 行业 A 0.0460，CH 与 NL 行业 O 0.0554 与 0.6602），"
    "引言加「据本文检索所及」范围限定，讨论开篇、构成段、完整性段、严重度梯度段末句与结论做选择性去重，删去与摘要和结果重复的数值罗列与一处重复生态学免责，"
    "总 word-like 由 11,151 降至 10,923（净减 228，含新增门 B 修订文字），讨论三点建议与所引国内研究 [13][14][15] 逐条写为对应关系，不新增中国数据，声明与表1 至表3 数值未改。\n- v4 已按门 B v3 复评 P0-4、P0-5 与 P1 四项及 P2 修订：",
    "reconciliation_bullet")

rep("- 本清单对照中文投稿稿 v4 生成，未改 `Manuscript_zh_v1_安全与环境工程.md`（SHA-256 e8ca6674d3418fe91f3d380d9b4883100c34154cc00ec916c8dec60e4e3a739b）、`Manuscript_zh_v2_安全与环境工程.md`（SHA-256 126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19）、`Manuscript_zh_v3_安全与环境工程.md`（SHA-256 4c60c1ed291c57f9409bba1a21753b593d1a61a1ec4e8d7ee4418cc10b5fe90a）、`STROBE_checklist_zh_v3.md`、`作者信息页_安全与环境工程_v2.md`、创新性评估、目标刊推荐、本刊自引核验、figures 图件与源数据、阶段 1 与阶段 2 文件、其他候选稿件、在投稿件、投稿台账与 `_ops/submission-locks.json`，未投稿，未推飞书。",
    "- 本清单对照中文投稿稿 v5 生成，未改 `Manuscript_zh_v1_安全与环境工程.md`（SHA-256 e8ca6674d3418fe91f3d380d9b4883100c34154cc00ec916c8dec60e4e3a739b）、`Manuscript_zh_v2_安全与环境工程.md`（SHA-256 126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19）、`Manuscript_zh_v3_安全与环境工程.md`（SHA-256 4c60c1ed291c57f9409bba1a21753b593d1a61a1ec4e8d7ee4418cc10b5fe90a）、`Manuscript_zh_v4_安全与环境工程.md`（SHA-256 723369d37e4913d18a70435537a1885ca0659ca17a5a026fd6b25103a1ef8598）、`STROBE_checklist_zh_v3.md`、`STROBE_checklist_zh_v4.md`、`作者信息页_安全与环境工程_v3.md`、创新性评估、目标刊推荐、本刊自引核验、对抗自审_zh_v1 至 v4、figures 图件与源数据、阶段 1 与阶段 2 文件、其他候选稿件、在投稿件、投稿台账与 `_ops/submission-locks.json`，未投稿，未推飞书。",
    "pending_unchanged")

rep("- 下一步：门 B 至少 2 家厂商（含 1 家与原审不同厂商）复评 v4 确认 P0 清零，同步补充材料 S7 为 STROBE v4（替换原 v2 副本）并同步公开仓库 v4 稿件、STROBE、作者信息页与门禁日志并回读验证，按 v4 重排单栏 Word 投稿 DOCX 与 PDF，重做门 A 逐页目检与门 C 机械检查，向编辑部邮箱确认 .cdr 替代与版面费，复核在投锁并按 PENDING 2026-12-26 条目办理投稿（费用以编辑部通知与作者确认为准）。",
    "- 下一步：门 B 至少 2 家厂商（含 1 家与原审不同厂商）复评 v5 确认 P0 清零且 P1 落实，同步补充材料 S7 为 STROBE v5 并同步公开仓库 v5 稿件、STROBE、门禁日志并回读验证，按 v5 重排单栏 Word 投稿 DOCX 与 PDF，重做门 A 逐页目检与门 C 机械检查，向编辑部邮箱确认 .cdr 替代与版面费，复核在投锁并按 PENDING 2026-12-26 条目办理投稿（费用以编辑部通知与作者确认为准）。",
    "pending_next")

V5.write_text(t, encoding="utf-8")
raw_ms = MS.read_bytes()
sha_ms = hashlib.sha256(raw_ms).hexdigest()
status = re.findall(r"^\| (\d+[a-e]?) \|.*?\| (Reported|Partial|Pending|N/A) \|", t, re.M)
counts = {}
for _, st in status:
    counts[st] = counts.get(st, 0) + 1
out = {
    "v5": str(V5),
    "bytes": len(V5.read_bytes()),
    "chars": len(t),
    "lines": len(t.splitlines()),
    "sha256": hashlib.sha256(V5.read_bytes()).hexdigest(),
    "manuscript_sha256": sha_ms,
    "row_count": len(status),
    "status_counts": counts,
    "n_replacements": len(checks),
    "checks_ok": all(c["ok"] for c in checks),
    "identity_tokens": {k: (k in t) for k in ["wangchengxuanjunhui", "github.com", "王呈瑄", "cumt", "ORCID", "16263597"]},
    "verdict": "PASS"
    if (
        len(status) == 34
        and counts.get("Reported") == 33
        and counts.get("Partial", 0) == 0
        and counts.get("N/A") == 1
        and sha_ms == MS_SHA
        and all(c["ok"] for c in checks)
        and not any(k in t for k in ["wangchengxuanjunhui", "github.com"])
    )
    else "FAIL",
}
(SRC / "build_strobe_zh_v5_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=2))
assert out["verdict"] == "PASS"
