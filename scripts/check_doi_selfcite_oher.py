# -*- coding: utf-8 -*-
"""Check target-journal self-citation DOIs via doi.org handle API.
Target journal: 职业卫生与应急救援 (Occupational Health and Emergency Rescue, OHER).
Run: python check_doi_selfcite_oher.py
"""
import json
import sys
import urllib.request
import urllib.error

DOIS = {
    "yuanyuan2023": "10.16369/j.oher.issn.1007-1326.2023.01.009",
    "maiqiuyuan2023": "10.16369/j.oher.issn.1007-1326.2023.03.023",
    "yangchunli2025": "10.16369/j.oher.issn.1007-1326.2025.250134",
    "denghuaxin2024_alt": "10.16369/j.oher.issn.1007-1326.2024.04.003",
}


def check(doi):
    url = "https://doi.org/api/handles/" + doi
    out = {"doi": doi, "url": url}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "dsh-paper-pipeline-selfcite-check/1.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read().decode("utf-8", errors="replace")
            data = json.loads(body)
            out["http_status"] = r.status
            out["responseCode"] = data.get("responseCode")
            vals = data.get("values", [])
            urls = []
            for v in vals:
                if v.get("type") == "URL":
                    urls.append(v.get("data", {}).get("value"))
            out["handle_urls"] = urls
    except urllib.error.HTTPError as e:
        out["http_status"] = e.code
        out["error"] = "HTTPError"
    except Exception as e:  # noqa: BLE001
        out["error"] = repr(e)
    return out


def main():
    res = {k: check(v) for k, v in DOIS.items()}
    out_path = "selfcite_oher_doi_check.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
    for k, v in res.items():
        print(k, v.get("doi"), "HTTP", v.get("http_status"), "responseCode", v.get("responseCode"), v.get("handle_urls") or v.get("error"))
    sys.exit(0)


if __name__ == "__main__":
    main()
