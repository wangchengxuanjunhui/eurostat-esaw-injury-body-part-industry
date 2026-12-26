# -*- coding: utf-8 -*-
"""Append this round to PROGRESS.md and T-0086 board note (no manuscript changes)."""
import hashlib
import importlib.util
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

prog = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\PROGRESS.md")
doc = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业\本刊自引检索与核验_职业卫生与应急救援.md")
sha = hashlib.sha256(doc.read_bytes()).hexdigest()
short = sha[:8] + "…" + sha[-6:]

line = (
    "- 2026-12-27 03:41 ｜ A 车道推进 round-013 候选 3（Eurostat ESAW 行业×伤害部位 hsw_n2_06）改投首选《职业卫生与应急救援》本刊自引检索与核验："
    "知网文献来源、主题与篇名检索及官网论文页（2026-12-27）选出并核验 3 条近 5 年本刊文章，"
    "袁媛等 2023（41(1):37-42，2004—2021 年急性职业中毒事件 528 起、中毒 5 426 人、死亡 600 人，制造业/批发零售/建筑业占事件 70.6%，制造业/采矿/建筑业占死亡 67.5%）、"
    "麦秋苑等 2023（41(3):373-376，有限空间缺氧窒息 3 人死亡事故调查，盲目施救致伤亡扩大）、"
    "杨春丽等 2025（43(6):790-794,830，2013—2023 年有限空间较大事故 179 起、635 人死亡，制造业 65 起、建筑业 48 起，救援人员占相关事故死亡 64.8%），"
    "三条均经知网详情页、官网论文页与 doi.org handle API（HTTP 200、responseCode 1）三重核验；"
    "cite_batch 三条均 unchecked 已如实记录；备选邓华欣等 2024（42(4):432-439，10 重点行业 57 501 人颈部疼痛）官网可读但其 DOI 在 doi.org 返回 404，暂作备选不列入。"
    "新建 阶段3-Eurostat伤害部位行业/本刊自引检索与核验_职业卫生与应急救援.md（13,869 字节，6,221 字，SHA-256 " + short + "），"
    "writing_check 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text FAIL 0 / WARN 0；"
    "证据脚本与结果 _src/round013_injury_industry/stage3/check_doi_selfcite_oher.py 与 selfcite_oher_doi_check.json。"
    "未改 Manuscript_zh_v5_安全与环境工程.md、图件、STROBE、数字对账、阶段 1 与阶段 2 文件、目标刊推荐、改投选刊评估、其他候选、公开仓库、投稿锁与投稿台账，未投稿，未推飞书。"
    "下一步：按《职业卫生与应急救援》投稿指南改写 7000 字以内论著稿（结构式摘要 300 至 500 字、GB/T 7714—2025 参考文献）并重过全部门禁。本轮无硬阻塞。"
)
text = prog.read_text(encoding="utf-8")
if not text.endswith("\n"):
    text += "\n"
text = text.rstrip("\n") + "\n\n" + line + "\n"
prog.write_text(text, encoding="utf-8", newline="\n")
print("PROGRESS lines:", len(prog.read_text(encoding="utf-8").splitlines()))

# update T-0086 note through board module functions (note length too large for argv)
spec = importlib.util.spec_from_file_location("board", r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\board.py")
board = importlib.util.module_from_spec(spec)
spec.loader.exec_module(board)
btext = board.read_text()
tasks = board.parse_tasks(btext)
t = board.find(tasks, "T-0086")
if not t:
    raise SystemExit("T-0086 not found")
note = (
    "2026-12-27 03:41 ｜ A 车道推进 round-013 候选 3（Eurostat ESAW 行业×伤害部位 hsw_n2_06）改投首选《职业卫生与应急救援》本刊自引检索与核验完成："
    "选出并三重核验 3 条近 5 年本刊文章，袁媛等 2023（41(1):37-42，急性职业中毒事件 528 起、死亡 600 人）、"
    "麦秋苑等 2023（41(3):373-376，有限空间缺氧窒息 3 人死亡事故调查）、杨春丽等 2025（43(6):790-794,830，有限空间较大事故 179 起、635 人死亡），"
    "均经知网详情页、官网论文页与 doi.org handle API responseCode 1 核验；cite_batch 三条 unchecked，备选邓华欣等 2024 DOI 404 暂不列入。"
    "新建 本刊自引检索与核验_职业卫生与应急救援.md，writing_check 通过、gate_text FAIL 0 / WARN 0。"
    "未改稿件、图件、公开仓库、投稿锁与投稿台账，未投稿，未推飞书。下一步：按该刊须知改写 7000 字以内论著稿并重过门禁。"
)
t["备注"] = (t.get("备注", "").rstrip() + " " + note).strip()
t["更新"] = "2026-12-27 03:41"
board.write_tasks(btext, tasks)
print("T-0086 note appended, len:", len(t["备注"]))
