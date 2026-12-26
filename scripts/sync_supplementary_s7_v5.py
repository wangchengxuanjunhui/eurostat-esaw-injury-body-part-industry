# -*- coding: utf-8 -*-
"""v5 同步：把补充表 S7 由 STROBE v4 副本同步为 STROBE v5 全文，并更新补充材料清单中的指向。"""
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
STROBE5 = S3 / "STROBE_checklist_zh_v5.md"
LIST = SUPP / "补充材料清单.md"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


old_s7_sha = sha(S7)
old_strobe5_sha = sha(STROBE5)
assert old_s7_sha == sha(STROBE4), "S7 当前应与 STROBE v4 一致（历史状态）"

# 1) S7 <- STROBE v5
S7.write_bytes(STROBE5.read_bytes())
new_s7_sha = sha(S7)
assert new_s7_sha == sha(STROBE5), "S7 同步后应与 STROBE v5 逐字节一致"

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
    "# 补充材料清单 · round-013 候选 3 中文投稿稿 v4（拟投《安全与环境工程》）",
    "# 补充材料清单 · round-013 候选 3 中文投稿稿 v5（拟投《安全与环境工程》）",
    "title_version",
)
rep(
    "对应正文稿：`Manuscript_zh_v4_安全与环境工程.md` 的补充材料列表",
    "对应正文稿：`Manuscript_zh_v5_安全与环境工程.md` 的补充材料列表",
    "manuscript_ref",
)
rep(
    "与 `STROBE_checklist_zh_v4.md` 逐字节一致 | 阶段3 `STROBE_checklist_zh_v4.md` |",
    "与 `STROBE_checklist_zh_v5.md` 逐字节一致 | 阶段3 `STROBE_checklist_zh_v5.md` |",
    "s7_row",
)
rep(
    "其余补充文件未改。",
    "其余补充文件未改。2026-12-26 v5 同步（门 B v4 复评 P1-1 至 P1-5）：补充表 S7 由 STROBE v4 副本（SHA-256 9aa0b6c0…b5c7dbd）替换为 `STROBE_checklist_zh_v5.md` 全文（SHA-256 795c4bf7…8f7c2），更新本清单 S7 与正文稿指向，S1 至 S6 与图 S1 未改。",
    "note3_v5_sync",
)
LIST.write_text(lt, encoding="utf-8", newline="\n")

out = {
    "s7_path": str(S7),
    "old_s7_sha256": old_s7_sha,
    "new_s7_sha256": new_s7_sha,
    "strobe_v5_sha256": old_strobe5_sha,
    "s7_equals_strobe_v5": sha(S7) == sha(STROBE5),
    "list_sha256": sha(LIST),
    "list_mentions_strobe_v5": "STROBE_checklist_zh_v5.md" in lt,
    "n_replacements": len(checks),
    "checks_ok": all(c["ok"] for c in checks),
    "verdict": "PASS" if (sha(S7) == sha(STROBE5) and all(c["ok"] for c in checks)) else "FAIL",
}
(SRC / "sync_supplementary_s7_v5_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=2))
assert out["verdict"] == "PASS"
