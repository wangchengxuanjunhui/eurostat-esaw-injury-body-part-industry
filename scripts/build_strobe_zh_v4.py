# -*- coding: utf-8 -*-
"""由 v3 STROBE 清单生成 v4（对照 Manuscript_zh_v4_安全与环境工程.md）。"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
V3 = S3 / "STROBE_checklist_zh_v3.md"
V4 = S3 / "STROBE_checklist_zh_v4.md"
MS = S3 / "Manuscript_zh_v4_安全与环境工程.md"

MS_SHA = "723369d37e4913d18a70435537a1885ca0659ca17a5a026fd6b25103a1ef8598"

t = V3.read_text(encoding="utf-8")
checks = []


def rep(old, new, label):
    global t
    n = t.count(old)
    checks.append({"label": label, "count": n, "ok": n == 1})
    assert n == 1, f"{label}: expected 1, got {n}"
    t = t.replace(old, new, 1)


rep("# STROBE 清单 · 中文投稿稿 v3（round-013 候选 3，拟投《安全与环境工程》）",
    "# STROBE 清单 · 中文投稿稿 v4（round-013 候选 3，拟投《安全与环境工程》）",
    "header")

rep("对应稿件 `Manuscript_zh_v3_安全与环境工程.md`（242 行，24,213 字符，非空白 22,098 字符，41,828 字节，SHA-256 4c60c1ed291c57f9409bba1a21753b593d1a61a1ec4e8d7ee4418cc10b5fe90a，题名 25 个汉字，中文摘要 298 word-like 含汉字 265 个，英文摘要 441 实词",
    "对应稿件 `Manuscript_zh_v4_安全与环境工程.md`（242 行，24,456 字符，非空白 22,389 字符，43,123 字节，SHA-256 723369d37e4913d18a70435537a1885ca0659ca17a5a026fd6b25103a1ef8598，题名 25 个汉字，中文摘要 298 word-like 含汉字 265 个，英文摘要 395 实词",
    "meta_line")

# 1b 英文摘要字数与非致死限定
rep("英文摘要 L15 四要素同口径，441 实词，写明 analysis-unit level、national main sample、exploratory q、构成约束与小样本，主要数值与中文稿一致。",
    "英文摘要 L15 四要素同口径，395 实词，写明 analysis-unit level、national main sample、exploratory q、构成约束、小样本与非致死跨年变化限定，主要数值与中文稿一致。",
    "row_1b")

# 8 表2 注与表3 注补口径
rep("表2 注 L115 说明 n 为该行业 D_GE4 分析样本国家数并交代未单列 BP2 与 OTH 在 21 个行业中的中位份额范围 0.00% 至 2.15% 与 0.00% 至 0.27%，表3 注 L142 以 † 标记 E、I、M、N、O、P 六行业 FAT 中位计数 1 至 4 起、未达计数充足标准并说明区间与 p 值见 3.3 节与图3。",
    "表2 注 L115 说明 n 为该行业 D_GE4 分析样本国家数并交代未单列 BP2 与 OTH 在 21 个行业中的中位份额范围 0.00% 至 2.15% 与 0.00% 至 0.27%，并写明分项中位数之和不等于 100% 且不表示各国份额加总，表3 注 L142 以 † 标记 E、I、M、N、O、P 六行业 FAT 中位计数 1 至 4 起、未达计数充足标准并说明区间与 p 值见 3.3 节与图3，且配对 n 可小于该行业单严重度分析样本国家数。",
    "row_8")

# 10 样本量
rep("2014 年 D_GE4 与 FAT 有效各 31 国，完整度不低于 0.90 为 28 国与 18 国，主样本 25 国与 12 国，同国同年主配对 11 对。",
    "2014 年 D_GE4 与 FAT 有效各 31 国，完整度不低于 0.90 为 28 国与 18 国，5 个 b 旗标国中 D_GE4 达门槛的为 BE、EL、FR 三国，剔除后主样本 25 国，FAT 达门槛的为 BE、EL、NL 三国，剔除后余 15 国再按国家层 FAT 总数不低于 20 起剔除 CY、IS、MT 三国得主样本 12 国，同国同年主配对 11 对。",
    "row_10")

# 13a 各阶段参加数
rep("§3.1 L57 与表1 L59 至 L77：2014 年 31 国 D_GE4 与 FAT 全部有效，完整度不低于 0.90 为 28 国与 18 国，主样本 25 国与 12 国，同国同年主配对 11 对。",
    "§3.1 L57 与表1 L59 至 L77：2014 年 31 国 D_GE4 与 FAT 全部有效，完整度不低于 0.90 为 28 国与 18 国，5 个 b 旗标国中 D_GE4 达门槛的为 BE、EL、FR 三国，剔除后主样本 25 国，FAT 达门槛的为 BE、EL、NL 三国，剔除后余 15 国再按国家层 FAT 总数不低于 20 起剔除 CY、IS、MT 三国得主样本 12 国，同国同年主配对 11 对。",
    "row_13a")
rep("FAT 行业 A 16 国含丹麦与拉脱维亚，FAT 行业 O 16 国含捷克、丹麦与意大利而立陶宛未入，见 3.1 节、表2 注与补充表 S2。",
    "FAT 行业 A 16 国含丹麦与拉脱维亚，FAT 行业 O 16 国含捷克、丹麦与意大利而立陶宛未入，行业层同国同年配对要求两严重度同时进入对应行业分析单元主样本，配对 n 可小于该行业单严重度分析样本国家数（2024 年 FAT 行业 A 与 O 分析样本各 16 国，主配对 15 对与 14 对），见 3.1 节、表2 注与表3 注与补充表 S2。",
    "row_13a_pair_n")

# 16b 类别边界
rep("表2 注 L115 说明份额分母、n 为行业分析样本国家数与省略的 BP2 与 OTH 中位范围，表3 注 L142 说明配对差定义、行业计数门槛与 † 标记非计数充足六行业，区间与 p 值指向 3.3 节与图3。",
    "表2 注 L115 说明份额分母、n 为行业分析样本国家数与省略的 BP2 与 OTH 中位范围，并写明分项中位数之和不等于 100% 且不表示各国份额加总，表3 注 L142 说明配对差定义、行业计数门槛与 † 标记非计数充足六行业，配对 n 可小于该行业单严重度分析样本国家数，区间与 p 值指向 3.3 节与图3。",
    "row_16b")

# 22 数据与代码可用性（匿名稿隐去仓库链接）
rep("数据与代码可用性（Eurostat hsw_n2_06 DOI 10.2908/HSW_N2_06 公开获取，分析脚本、衍生数据与结果文件见公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry，主分析脚本为 scripts/build_injury_industry_stage2.py）",
    "数据与代码可用性（Eurostat hsw_n2_06 DOI 10.2908/HSW_N2_06 公开获取，分析脚本、衍生数据与结果文件存放于公开仓库，匿名稿此处隐去仓库链接，完整链接与作者信息见单独作者信息页并在投稿系统填写，主分析脚本为 scripts/build_injury_industry_stage2.py）",
    "row_22")

# summary paragraph
rep("核对依据：`Manuscript_zh_v3_安全与环境工程.md` 242 行（24,213 字符，非空白 22,098 字符，41,828 字节，SHA-256 4c60c1ed291c57f9409bba1a21753b593d1a61a1ec4e8d7ee4418cc10b5fe90a，题名 25 个汉字，中文摘要 298 word-like 含汉字 265 个，英文摘要 441 实词，中英文关键词各 6 个，主表 3 个共 3 个表对象位于 L59–142，主图注 3 条中英文对照位于 L221–231，参考文献 16 条位于 L184–217，含 [13][14][15] 3 条《安全与环境工程》本刊自引与 [16] von Elm 等 STROBE 声明，声明 6 项位于 L168–180，补充材料列表位于 L235–242）。阶段 2 `阶段2-Eurostat伤害部位行业/` 含 `injury_industry_panel.csv`（15,004 行）、`results_stage2.json`（1,565 项复核 0 失败）、`数据字典.md`、`分析计划.md` 与 `结果.md`。本清单由 `check_numbers_zh_v3.py` 与文字锚点检查配合生成。",
    "核对依据：`Manuscript_zh_v4_安全与环境工程.md` 242 行（24,456 字符，非空白 22,389 字符，43,123 字节，SHA-256 723369d37e4913d18a70435537a1885ca0659ca17a5a026fd6b25103a1ef8598，题名 25 个汉字，中文摘要 298 word-like 含汉字 265 个，英文摘要 395 实词，中英文关键词各 6 个，主表 3 个共 3 个表对象位于 L59–142，主图注 3 条中英文对照位于 L221–231，参考文献 16 条位于 L184–217，含 [13][14][15] 3 条《安全与环境工程》本刊自引与 [16] von Elm 等 STROBE 声明，声明 6 项位于 L168–180，补充材料列表位于 L235–242）。阶段 2 `阶段2-Eurostat伤害部位行业/` 含 `injury_industry_panel.csv`（15,004 行）、`results_stage2.json`（1,565 项复核 0 失败）、`数据字典.md`、`分析计划.md` 与 `结果.md`。本清单由 `check_numbers_zh_v4.py` 与文字锚点检查配合生成。",
    "summary_para")

# reconciliation bullet: append v4 bullet
rep("- v3 已按门 B v2 复评 P0-3 与 P1 五项修订：",
    "- v4 已按门 B v3 复评 P0-4、P0-5 与 P1 四项及 P2 修订：3.1 把 2014 年样本流改为分步计数（28 国中 BE、EL、FR 三旗标国剔除得 25 国，18 国中 BE、EL、NL 三旗标国剔除余 15 国再按国家层 FAT 总数不低于 20 起剔除 CY、IS、MT 得 12 国），匿名正文数据与代码可用性隐去含作者姓名拼音的 GitHub 链接并改指单独作者信息页（完整链接在作者信息页 v3），表2 注补分项中位数之和不等于 100% 且不表示各国份额加总，3.1 与表3 注补配对 n 可小于该行业单严重度分析样本国家数（2024 年 FAT 行业 A 与 O 分析样本各 16 国而主配对 15 对与 14 对），讨论为三点统计实践建议各补一句与国内事故统计文献 [13][14][15] 的具体衔接，英文摘要压缩为 395 实词并写明非致死跨年变化限定。其余非 N/A 子项均有明确稿件位置。\n- v3 已按门 B v2 复评 P0-3 与 P1 五项修订：",
    "reconciliation_bullet")

rep("- 本清单对照中文投稿稿 v3 生成，未改 `Manuscript_zh_v1_安全与环境工程.md`（SHA-256 e8ca6674d3418fe91f3d380d9b4883100c34154cc00ec916c8dec60e4e3a739b）、`Manuscript_zh_v2_安全与环境工程.md`（SHA-256 126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19）、作者信息页、创新性评估、目标刊推荐、本刊自引核验、figures 图件与源数据、阶段 1 与阶段 2 文件、其他候选稿件、在投稿件、投稿台账与 `_ops/submission-locks.json`，未投稿，未推飞书。",
    "- 本清单对照中文投稿稿 v4 生成，未改 `Manuscript_zh_v1_安全与环境工程.md`（SHA-256 e8ca6674d3418fe91f3d380d9b4883100c34154cc00ec916c8dec60e4e3a739b）、`Manuscript_zh_v2_安全与环境工程.md`（SHA-256 126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19）、`Manuscript_zh_v3_安全与环境工程.md`（SHA-256 4c60c1ed291c57f9409bba1a21753b593d1a61a1ec4e8d7ee4418cc10b5fe90a）、`STROBE_checklist_zh_v3.md`、`作者信息页_安全与环境工程_v2.md`、创新性评估、目标刊推荐、本刊自引核验、figures 图件与源数据、阶段 1 与阶段 2 文件、其他候选稿件、在投稿件、投稿台账与 `_ops/submission-locks.json`，未投稿，未推飞书。",
    "pending_unchanged")

rep("- 下一步：门 B 至少 2 家厂商（含 1 家与原审不同厂商）复评 v3 确认 P0 清零，同步补充材料 S7 与公开仓库 v3 稿件、STROBE 与多元检验记录并回读验证，按 v3 重排单栏 Word 投稿 DOCX 与 PDF，重做门 A 逐页目检与门 C 机械检查，复核在投锁并按 PENDING 2026-12-26 条目办理投稿（费用以编辑部通知与作者确认为准）。",
    "- 下一步：门 B 至少 2 家厂商（含 1 家与原审不同厂商）复评 v4 确认 P0 清零，同步补充材料 S7 为 STROBE v4（替换原 v2 副本）并同步公开仓库 v4 稿件、STROBE、作者信息页与门禁日志并回读验证，按 v4 重排单栏 Word 投稿 DOCX 与 PDF，重做门 A 逐页目检与门 C 机械检查，向编辑部邮箱确认 .cdr 替代与版面费，复核在投锁并按 PENDING 2026-12-26 条目办理投稿（费用以编辑部通知与作者确认为准）。",
    "pending_next")

V4.write_text(t, encoding="utf-8")
raw_ms = MS.read_bytes()
sha_ms = hashlib.sha256(raw_ms).hexdigest()
status = re.findall(r"^\| (\d+[a-e]?) \|.*?\| (Reported|Partial|Pending|N/A) \|", t, re.M)
counts = {}
for _, st in status:
    counts[st] = counts.get(st, 0) + 1
out = {
    "v4": str(V4),
    "bytes": len(V4.read_bytes()),
    "chars": len(t),
    "lines": len(t.splitlines()),
    "sha256": hashlib.sha256(V4.read_bytes()).hexdigest(),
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
(SRC / "build_strobe_zh_v4_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=2))
assert out["verdict"] == "PASS"
