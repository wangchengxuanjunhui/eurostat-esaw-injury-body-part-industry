# -*- coding: utf-8 -*-
"""round-013 候选 3（行业 × 伤害部位，hsw_n2_06）阶段 1 数据抓取脚本。

只读 Eurostat dissemination API，缓存落盘到 阶段1-Eurostat伤害部位行业/_cache/，
并抓取 DataCite 元数据核对 DOI 10.2908/HSW_N2_06。不改任何稿件、台账或锁。
"""
import json
import urllib.request
import urllib.parse
import time as _time
from pathlib import Path

S1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-Eurostat伤害部位行业")
CACHE = S1 / "_cache"
CACHE.mkdir(parents=True, exist_ok=True)

SECTIONS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
            "N", "O", "P", "Q", "R", "S", "T", "U"]

params = {
    "unit": "NR",
    "severity": ["D_GE4", "FAT"],
    "nace_r2": ["TOTAL"] + SECTIONS,
    "format": "JSON",
    "lang": "EN",
}
key = "hsw_n2_06_NR_sections_DGE4_FAT_all_years.json"
fp = CACHE / key

if not fp.exists():
    q = urllib.parse.urlencode(params, doseq=True)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_n2_06?" + q
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=300) as r:
                d = json.load(r)
            fp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            print("fetched", len(fp.read_bytes()), "bytes")
            last = None
            break
        except Exception as e:  # noqa: BLE001
            last = e
            _time.sleep(3 * (attempt + 1))
    if last is not None:
        raise last
else:
    print("cache exists", fp.stat().st_size)

# DataCite DOI 核对
doi_fp = CACHE / "datacite_hsw_n2_06.json"
if not doi_fp.exists():
    try:
        url = "https://api.datacite.org/dois/10.2908/HSW_N2_06"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            dd = json.load(r)
        doi_fp.write_text(json.dumps(dd, ensure_ascii=False), encoding="utf-8")
        attrs = dd.get("data", {}).get("attributes", {})
        print("DOI", dd.get("data", {}).get("id"), "| publisher:", attrs.get("publisher"),
              "| title:", (attrs.get("titles") or [{}])[0].get("title"))
    except Exception as e:  # noqa: BLE001
        print("datacite failed:", repr(e))
else:
    print("datacite cache exists")

d = json.loads(fp.read_text(encoding="utf-8"))
print("label:", d.get("label"))
print("updated:", d.get("updated"))
print("id:", d["id"], "size:", d["size"])
for dim in d["id"]:
    cats = d["dimension"][dim]["category"]
    print(dim, len(cats.get("index", {})), list(cats.get("index", {}).keys())[:30])
