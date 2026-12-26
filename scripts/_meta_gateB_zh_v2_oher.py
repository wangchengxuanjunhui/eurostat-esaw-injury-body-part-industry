# -*- coding: utf-8 -*-
import hashlib, json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
D3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业"
SRC = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_injury_industry\stage3"
MODELS = [
    ("deepseek", "gateB_zh_v2_oher_prompt_deepseek.txt", "gateB_zh_v2_oher_deepseek_raw.json", "deepseek"),
    ("kimi", "gateB_zh_v2_oher_prompt_kimi.txt", "gateB_zh_v2_oher_kimi_raw.json", "kimi"),
    ("zhipu", "gateB_zh_v2_oher_prompt_zhipu.txt", "gateB_zh_v2_oher_zhipu_raw.json", "zhipu"),
    ("qwen", "gateB_zh_v2_oher_prompt_qwen.txt", "gateB_zh_v2_oher_qwen36_raw.json", "qwen36"),
]
meta = {}
for tag, pf, rf, ltag in MODELS:
    p = os.path.join(D3, pf)
    r = os.path.join(D3, rf)
    pb = open(p, "rb").read()
    rb = open(r, "rb").read()
    j = json.loads(rb.decode("utf-8"))
    log = os.path.join(SRC, "gateB_zh_v2_oher_%s_run.log" % ltag)
    entry = {
        "prompt_file": pf, "prompt_chars": len(pb.decode("utf-8")), "prompt_bytes": len(pb),
        "prompt_sha256": hashlib.sha256(pb).hexdigest(),
        "raw_file": rf, "raw_bytes": len(rb), "raw_sha256": hashlib.sha256(rb).hexdigest(),
        "provider": j.get("provider"), "model": j.get("model"), "ok": j.get("ok"),
        "elapsed_sec": j.get("elapsed_sec"), "usage": j.get("usage"),
        "finish_reason": j.get("finish_reason"),
        "text_chars": len(j.get("text", "")),
    }
    meta[tag] = entry
    print(tag, json.dumps(entry, ensure_ascii=False))
out = os.path.join(SRC, "gateB_zh_v2_oher_meta.json")
json.dump(meta, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("saved", out)
