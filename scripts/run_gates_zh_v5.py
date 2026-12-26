# -*- coding: utf-8 -*-
"""对 v5 相关 Markdown 运行 writing_check / gate_text / writing-gate，并对阶段3目录复跑 paper_quality_gate。"""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-Eurostat伤害部位行业"
SRC = BASE / "论文流水线" / "_src" / "round013_injury_industry" / "stage3"
PY = sys.executable
WC = str(BASE / "_ops" / "scripts" / "writing_check.py")
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
PQ = str(BASE / "_ops" / "scripts" / "paper_quality_gate.py")

DOCS = [
    (D3 / "Manuscript_zh_v5_安全与环境工程.md", "manuscript_zh_v5"),
    (D3 / "STROBE_checklist_zh_v5.md", "strobe_zh_v5"),
    (D3 / "数字对账_zh_v5.md", "trace_v5"),
    (D3 / "中文投稿稿_v5_修订与核验记录.md", "record_v5"),
]


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        txt = out.decode("utf-8")
    except UnicodeDecodeError:
        txt = out.decode("gbk", errors="replace")
    return p.returncode, txt


summary = []
for path, tag in DOCS:
    if not path.exists():
        print("MISSING", path)
        continue
    rc, txt = run([PY, WC, str(path)])
    (SRC / f"writing_check_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    wc_ok = "结论: 通过" in txt
    rc2, txt2 = run([PY, GT, str(path)])
    (SRC / f"gate_text_{tag}.txt").write_text(txt2, encoding="utf-8", newline="\n")
    fail_line = [ln for ln in txt2.splitlines() if ln.strip().startswith("结论")]
    rc3, txt3 = run([PY, WG, str(path)])
    (SRC / f"writing_gate_{tag}.txt").write_text(txt3, encoding="utf-8", newline="\n")
    verdict = [ln for ln in txt3.splitlines() if "判定" in ln]
    ai = [ln for ln in txt3.splitlines() if "AI 率" in ln]
    print(f"== {tag}: writing_check={'PASS' if wc_ok else 'FAIL'} gate_text={fail_line[-1] if fail_line else '?'} writing-gate={verdict[-1] if verdict else '?'} {ai[0] if ai else ''}")
    summary.append({"tag": tag, "wc_ok": wc_ok, "gate_line": fail_line[-1] if fail_line else "", "wg": verdict[-1] if verdict else "", "ai": ai[0] if ai else ""})

rc, txt = run([PY, PQ, str(D3)])
(SRC / "paper_quality_gate_zh_v5.txt").write_text(txt, encoding="utf-8", newline="\n")
print("== paper_quality_gate exit", rc)
print(txt.strip()[-700:])
