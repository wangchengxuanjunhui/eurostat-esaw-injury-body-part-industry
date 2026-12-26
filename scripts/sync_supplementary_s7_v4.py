# -*- coding: utf-8 -*-
"""P1-1：把补充表 S7 由 STROBE v2 副本同步为 STROBE v4 全文，并更新补充材料清单中的 S7 指向。"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
SUPP = S3 / "补充材料"
S7 = SUPP / "补充表S7_STROBE报告清单.md"
STROBE4 = S3 / "STROBE_checklist_zh_v4.md"
STROBE2 = S3 / "STROBE_checklist_zh_v2.md"
LIST = SUPP / "补充材料清单.md"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


old_s7_sha = sha(S7)
old_strobe4_sha = sha(STROBE4)
assert old_s7_sha == sha(STROBE2), "S7 当前应与 STROBE v2 一致（历史状态）"

# 1) S7 <- STROBE v4
S7.write_bytes(STROBE4.read_bytes())
new_s7_sha = sha(S7)
assert new_s7_sha == sha(STROBE4), "S7 同步后应与 STROBE v4 逐字节一致"

# 2) 补充材料清单中文档指向更新
lt = LIST.read_text(encoding="utf-8")
checks = []


def rep(old, new, label):
    global lt
    n = lt.count(old)
    checks.append({"label": label, "count": n, "ok": n == 1})
    assert n == 1, f"{label}: expected 1, got {n}"
    lt = lt.replace(old, new, 1)


rep(
    "# 补充材料清单 · round-013 候选 3 中文投稿稿 v2（拟投《安全与环境工程》）",
    "# 补充材料清单 · round-013 候选 3 中文投稿稿 v4（拟投《安全与环境工程》）",
    "title_version",
)
rep(
    "对应正文稿：`Manuscript_zh_v2_安全与环境工程.md` 的补充材料列表",
    "对应正文稿：`Manuscript_zh_v4_安全与环境工程.md` 的补充材料列表（S1 至 S6 与图 S1 沿用 v1 生成件，数据未变）",
    "manuscript_ref",
)
rep(
    "STROBE报告清单中文版全文，与 `STROBE_checklist_zh_v2.md` 逐字节一致 | 阶段3 `STROBE_checklist_zh_v2.md` |",
    "STROBE报告清单中文版全文，与 `STROBE_checklist_zh_v4.md` 逐字节一致 | 阶段3 `STROBE_checklist_zh_v4.md` |",
    "s7_row",
)
rep(
    "3. 生成与校验未改 `Manuscript_zh_v2_安全与环境工程.md`、`STROBE_checklist_zh_v2.md`、`figures/` 目录、阶段1与阶段2任何文件、公开仓库、在投稿件、投稿台账与投稿锁。",
    "3. S1 至 S6 与图 S1 由 v1 生成，生成与校验当时未改 `Manuscript_zh_v2_安全与环境工程.md`、`STROBE_checklist_zh_v2.md`、`figures/` 目录、阶段1与阶段2任何文件、公开仓库、在投稿件、投稿台账与投稿锁。2026-12-26 v4 同步（门 B v3 复评 P1-1）：补充表 S7 由 STROBE v2 副本（SHA-256 36f7ecbe…86b7a4）替换为 `STROBE_checklist_zh_v4.md` 全文（SHA-256 c9dfebf5…c37c22d），更新本清单 S7 指向，其余补充文件未改。",
    "note3_v4_sync",
)
LIST.write_text(lt, encoding="utf-8", newline="\n")

out = {
    "s7_path": str(S7),
    "old_s7_sha256": old_s7_sha,
    "new_s7_sha256": new_s7_sha,
    "strobe_v4_sha256": old_strobe4_sha,
    "s7_equals_strobe_v4": sha(S7) == sha(STROBE4),
    "list_sha256": sha(LIST),
    "list_mentions_strobe_v4": "STROBE_checklist_zh_v4.md" in lt,
    "list_no_strobe_v2_row": "与 `STROBE_checklist_zh_v2.md` 逐字节一致" not in lt,
    "n_replacements": len(checks),
    "checks_ok": all(c["ok"] for c in checks),
    "verdict": "PASS" if (sha(S7) == sha(STROBE4) and all(c["ok"] for c in checks)) else "FAIL",
}
(SRC / "sync_supplementary_s7_v4_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=2))
assert out["verdict"] == "PASS"
