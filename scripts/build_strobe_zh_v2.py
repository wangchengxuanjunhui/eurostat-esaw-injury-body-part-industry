# -*- coding: utf-8 -*-
"""由 v1 STROBE 清单生成 v2（对照 Manuscript_zh_v2_安全与环境工程.md）。"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
V1 = S3 / "STROBE_checklist_zh_v1.md"
V2 = S3 / "STROBE_checklist_zh_v2.md"
MS = S3 / "Manuscript_zh_v2_安全与环境工程.md"

t = V1.read_text(encoding="utf-8")
checks = []


def rep(old, new, label):
    global t
    n = t.count(old)
    checks.append({"label": label, "count": n, "ok": n == 1})
    assert n == 1, f"{label}: got {n}"
    t = t.replace(old, new, 1)


rep("# STROBE 清单 · 中文投稿稿 v1（round-013 候选 3，拟投《安全与环境工程》）",
    "# STROBE 清单 · 中文投稿稿 v2（round-013 候选 3，拟投《安全与环境工程》）",
    "header")

old_meta = "> 2026-12-26｜对应稿件 `Manuscript_zh_v1_安全与环境工程.md`（242 行，21,439 字符，非空白 19,461 字符，36,051 字节，SHA-256 e8ca6674d3418fe91f3d380d9b4883100c34154cc00ec916c8dec60e4e3a739b，题名 22 个汉字，中文摘要 300 word-like 含汉字 268 个，英文摘要 320 实词，中英文关键词各 6 个，主表 3 个（表1 11 行数据、表2 21 行、表3 12 行），主图注 3 条中英文对照，参考文献 16 条顺序编码制含 3 条《安全与环境工程》本刊自引，声明 6 项齐备）"
new_meta = "> 2026-12-26｜对应稿件 `Manuscript_zh_v2_安全与环境工程.md`（242 行，22,305 字符，非空白 20,283 字符，37,950 字节，SHA-256 126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19，题名 25 个汉字，中文摘要 296 word-like 含汉字 264 个，英文摘要 361 实词，中英文关键词各 6 个，主表 3 个（表1 11 行数据、表2 21 行、表3 12 行），主图注 3 条中英文对照，参考文献 16 条顺序编码制含 3 条《安全与环境工程》本刊自引，声明 6 项齐备）"
rep(old_meta, new_meta, "meta_line")

old_1a = "| 1a | 标题或摘要中用通用术语指明研究设计 | 题名 L3, 摘要 L9, Abstract L15, §1 L27 | Partial | 题名点明行业伤害部位联合剖面与严重度梯度，中文摘要 L9 以【目的】描述与【方法】分析 hsw_n2_06 比较 2024 年 30 国与 2014 年对照，英文摘要 L15 写明 describes 与 2014 as an exploratory comparison，§1 L27 明写研究为描述性生态学分析且不估计发生率、个体风险或因果效应。题名与中英文摘要均未出现横断面或生态学等通用设计术语，按 STROBE 1a 判 Partial，建议下一版在中文摘要【方法】与英文摘要 Methods 首句补横断面与描述性生态学设计表述，或在不超 300 word-like 前提下替换同等字数。 |"
new_1a = "| 1a | 标题或摘要中用通用术语指明研究设计 | 题名 L3, 摘要 L9, Abstract L15, §1 L27 | Reported | 题名点明欧洲主样本国家职业事故行业伤害部位构成与严重度梯度，中文摘要 L9 【方法】首句写明横断面分析 Eurostat 表 hsw_n2_06，英文摘要 L15 写明 In a cross-sectional descriptive design，§1 L27 明写研究为描述性生态学分析且不估计发生率、个体风险或因果效应，通用设计术语已在两语摘要中出现。 |"
rep(old_1a, new_1a, "row_1a")

old_1b = "| 1b | 摘要给出信息均衡的概述 | 摘要 L9, Abstract L15 | Reported | 中文摘要 L9 为 300 word-like（汉字 268、token 32），含【目的】【方法】【结果】【结论】四要素，写明 hsw_n2_06、8 类合计分母、完整度不低于 0.90 与国家层致死总数不少于 20 起，2024 年 30 国 21 个行业，非致死主样本 27 国与 14 与 7 个行业首位，上肢 27.89% 至 53.38%，致死主样本 14 国与 12 对主配对 50.62、−40.14、16.02 与 8.68（q=0.0040），2014 年 11 对同向，跨年变化通过 BH 校正的为非致死下肢 1.47 与颈部 −0.20 个百分点，结论写明致死端集中于全身多处与头部、非致死端集中于上下肢、两期国家集合不同、不作趋势推断与外推。英文摘要 L15 四要素同口径，320 实词，主要数值与中文稿一致。 |"
new_1b = "| 1b | 摘要给出信息均衡的概述 | 摘要 L9, Abstract L15 | Reported | 中文摘要 L9 为 296 word-like（汉字 264、token 32），含【目的】【方法】【结果】【结论】四要素，写明横断面分析 hsw_n2_06、8 类合计分母、完整度不低于 0.90 与国家致死总数不少于 20 起，2024 年 21 个行业，非致死主样本 27 国与 14 与 7 个行业首位，上肢 27.89% 至 53.38%，致死主样本 14 国与 12 对中全身与多处 50.62、−40.14、16.02 与 8.68（探索性 BH q=0.0040，受 8 类合计约束），2014 年 11 对同向，跨年变化通过 BH 校正的为非致死下肢 1.47 与颈部 −0.20 个百分点，结论写明致死端集中于全身多处与头部、非致死端集中于上下肢、两期国家集合不同、不作趋势推断与外推。英文摘要 L15 四要素同口径，361 实词，写明 main-sample European countries、exploratory q 与构成约束，主要数值与中文稿一致。 |"
rep(old_1b, new_1b, "row_1b")

rep("非致死主样本＝无状态旗标且完整度不低于 0.90，致死主样本另要求国家层 FAT 总数不低于 20 起，0.80 与 0.95 门槛作敏感性",
    "非致死主样本＝无状态旗标且完整度不低于 0.90，致死主样本另要求国家层 FAT 总数不低于 20 起（用于降低小计数国家对中位数与秩检验的主导影响），0.80 与 0.95 门槛作敏感性",
    "row_6a")

rep("表1 注 L77、表2 注 L115 与表3 注 L142 补充口径。",
    "表1 注 L77、表2 注 L115 与表3 注 L142 补充口径。表2 注 L115 写明未单列 BP2 与 OTH 在 21 个行业中的中位份额范围 0.00% 至 2.15% 与 0.00% 至 0.27%，表3 注 L142 以 † 标记 E、I、M、N、O、P 六行业 FAT 中位计数 1 至 4 起、未达计数充足标准。",
    "row_8")

rep("表2 注 L115 说明份额分母，表3 注 L142 说明配对差定义与行业计数门槛。",
    "表2 注 L115 说明份额分母并交代省略的 BP2 与 OTH 中位范围，表3 注 L142 说明配对差定义与行业计数门槛并以 † 标记非计数充足六行业。",
    "row_16b")

rep("§2.1 L33 至 L39、§2.2 L43 与 §2.3 L47 定义 D_GE4 为非致死且引致 4 天及以上缺勤",
    "§2.1 L33 明确分析单元为国家×年份×行业×严重度的事故计数汇总并区分全国层 TOTAL 与行业层 NACE 一级大类，§2.2 L43 与 §2.3 L47 定义 D_GE4 为非致死且引致 4 天及以上缺勤",
    "row_16b_unit")

rep("§2.3 L47 规定缺失不插补，零值国与低完整度国按门槛排除",
    "§2.1 L33 明确分析单元为国家×年份×行业×严重度的事故计数汇总，§2.3 L47 规定缺失不插补，零值国与低完整度国按门槛排除",
    "row_12c_unit")

rep("行业层 FAT 仅 A、C、F、G、H 五行业计数充足，单纯形约束下 BH q 仅作探索性参考",
    "行业层 FAT 仅 A、C、F、G、H 五行业计数充足，其余六行业 E、I、M、N、O、P 只作探索性参考，单纯形约束下 BH q 仅作探索性参考",
    "row_19")

rep("数据与代码可用性（Eurostat hsw_n2_06 DOI 10.2908/HSW_N2_06 公开获取，分析脚本、衍生数据与结果文件将在投稿时于公开仓库提供）",
    "数据与代码可用性（Eurostat hsw_n2_06 DOI 10.2908/HSW_N2_06 公开获取，分析脚本、衍生数据与结果文件见公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry）",
    "row_22")

rep("| Reported | 32 | 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22 |\n| Partial | 1 | 1a |",
    "| Reported | 33 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22 |\n| Partial | 0 | 无 |",
    "summary_table")

rep("说明：34 个展开子项中 Reported 32、Partial 1、Pending 0、N/A 1，按非 N/A 子项计 Reported 覆盖率 32/33 = 97.0%，按全部子项计 32/34 = 94.1%。1a 判 Partial，其余均有明确稿件位置。核对依据：`Manuscript_zh_v1_安全与环境工程.md` 242 行（21,439 字符，非空白 19,461 字符，36,051 字节，SHA-256 e8ca6674d3418fe91f3d380d9b4883100c34154cc00ec916c8dec60e4e3a739b，题名 22 个汉字，中文摘要 300 word-like 含汉字 268 个，英文摘要 320 实词，中英文关键词各 6 个，主表 3 个共 3 个表对象位于 L59–142，主图注 3 条中英文对照位于 L221–231，参考文献 16 条位于 L184–217，含 [13][14][15] 3 条《安全与环境工程》本刊自引与 [16] von Elm 等 STROBE 声明，声明 6 项位于 L168–180，补充材料列表位于 L235–242）。阶段 2 `阶段2-Eurostat伤害部位行业/` 含 `injury_industry_panel.csv`（15,004 行）、`results_stage2.json`（1,565 项复核 0 失败）、`数据字典.md`、`分析计划.md` 与 `结果.md`。本清单由 `check_numbers_zh_v1.py` 的规格与文字锚点检查配合生成。",
    "说明：34 个展开子项中 Reported 33、Partial 0、Pending 0、N/A 1，按非 N/A 子项计 Reported 覆盖率 33/33 = 100%，按全部子项计 33/34 = 97.1%。1a 在 v2 中转为 Reported，全部非 N/A 子项均有明确稿件位置。核对依据：`Manuscript_zh_v2_安全与环境工程.md` 242 行（22,305 字符，非空白 20,283 字符，37,950 字节，SHA-256 126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19，题名 25 个汉字，中文摘要 296 word-like 含汉字 264 个，英文摘要 361 实词，中英文关键词各 6 个，主表 3 个共 3 个表对象位于 L59–142，主图注 3 条中英文对照位于 L221–231，参考文献 16 条位于 L184–217，含 [13][14][15] 3 条《安全与环境工程》本刊自引与 [16] von Elm 等 STROBE 声明，声明 6 项位于 L168–180，补充材料列表位于 L235–242）。阶段 2 `阶段2-Eurostat伤害部位行业/` 含 `injury_industry_panel.csv`（15,004 行）、`results_stage2.json`（1,565 项复核 0 失败）、`数据字典.md`、`分析计划.md` 与 `结果.md`。本清单由 `check_numbers_zh_v2.py` 的 586 项检查与文字锚点检查配合生成。",
    "summary_para")

rep("- 1a 为唯一 Partial 项，建议下一版在中文摘要与英文摘要中补横断面描述性生态学设计术语。其余 32 个非 N/A 子项均有明确稿件位置，未发现缺失的 STROBE 要素。",
    "- v2 已按门 B 初评 P0 与 P1 修订：题名与中英文摘要收窄为欧洲主样本国家口径并写明 D_GE4 主样本 27 国、FAT 主样本 14 国与主配对 12 对，摘要补探索性与组成数据约束，讨论补中国事故统计口径对照与主样本选择理由，表 2 注补 BP2 与 OTH 中位范围，表 3 与 3.3 补 E 并统一六行业探索性表述，2.1 明确分析单元，2.2 补 FAT 门槛理由，数据可得性写入公开仓库链接，两语摘要补横断面设计术语使 1a 转 Reported。其余非 N/A 子项均有明确稿件位置。",
    "reconciliation_bullet")

rep("- 本清单对照中文投稿稿 v1 生成，未改 `Manuscript_zh_v1_安全与环境工程.md`（SHA-256 e8ca6674d3418fe91f3d380d9b4883100c34154cc00ec916c8dec60e4e3a739b 为对账修正后值）、作者信息页、创新性评估、目标刊推荐、本刊自引核验、figures 图件与源数据、阶段 1 与阶段 2 文件、其他候选稿件、公开仓库、在投稿件、投稿台账与 `_ops/submission-locks.json`，未投稿，未推飞书。",
    "- 本清单对照中文投稿稿 v2 生成，未改 `Manuscript_zh_v1_安全与环境工程.md`（SHA-256 e8ca6674d3418fe91f3d380d9b4883100c34154cc00ec916c8dec60e4e3a739b）、`Manuscript_zh_v2_安全与环境工程.md`（SHA-256 126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19）、作者信息页、创新性评估、目标刊推荐、本刊自引核验、figures 图件与源数据、阶段 1 与阶段 2 文件、其他候选稿件、在投稿件、投稿台账与 `_ops/submission-locks.json`，未投稿，未推飞书。",
    "pending_unchanged")

rep("- 下一步：门 B 多厂商对抗审稿（不少于 3 家独立作答，至少 2 家复评 P0 清零），补充材料 S1 至 S7 与图 S1 生成，单栏 Word 投稿排版与门 A 逐页目检，门 C 机械检查，公开仓库与投稿包，向编辑部邮箱确认 .cdr 替代与版面费，复核在投锁并按 PENDING 2026-12-26 条目办理投稿（费用以编辑部通知与作者确认为准）。",
    "- 下一步：门 B 至少 2 家厂商（含 1 家与初评不同厂商）复评 v2 确认 P0 清零，生成补充材料 S1 至 S7 与补充图 S1，同步公开仓库全部素材并回读验证，按 v2 重排单栏 Word 投稿 DOCX 与 PDF，重做门 A 逐页目检与门 C 机械检查，复核在投锁并按 PENDING 2026-12-26 条目办理投稿（费用以编辑部通知与作者确认为准）。",
    "pending_next")

V2.write_text(t, encoding="utf-8")

# independent verification
raw_ms = MS.read_bytes()
sha_ms = hashlib.sha256(raw_ms).hexdigest()
body = t
rows = re.findall(r"^\| (\d+[a-e]?) \|", t, re.M)
status = re.findall(r"^\| (\d+[a-e]?) \|.*?\| (Reported|Partial|Pending|N/A) \|", t, re.M)
counts = {}
for _, st in status:
    counts[st] = counts.get(st, 0) + 1
out = {
    "v2": str(V2),
    "bytes": len(V2.read_bytes()),
    "chars": len(t),
    "lines": len(t.splitlines()),
    "sha256": hashlib.sha256(V2.read_bytes()).hexdigest(),
    "manuscript_sha256": sha_ms,
    "row_count": len(status),
    "status_counts": counts,
    "replacement_checks": checks,
    "verdict": "PASS" if (
        len(status) == 34 and counts.get("Reported") == 33 and counts.get("Partial", 0) == 0 and counts.get("N/A") == 1
        and sha_ms == "126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19"
        and all(c["ok"] for c in checks)
    ) else "FAIL",
}
(SRC / "build_strobe_zh_v2_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: v for k, v in out.items() if k != "replacement_checks"}, ensure_ascii=False, indent=2))
print("ALL OK:", out["verdict"])
