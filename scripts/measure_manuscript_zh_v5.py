# -*- coding: utf-8 -*-
"""Measure Manuscript_zh_v5_安全与环境工程.md against journal limits and check numbers."""
import re, json, hashlib, sys
sys.stdout.reconfigure(encoding="utf-8")

p = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业\Manuscript_zh_v5_安全与环境工程.md"
t = open(p, encoding="utf-8").read()
raw_bytes = open(p, "rb").read()
han = len(re.findall(r"[\u4e00-\u9fff]", t))
tokens = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", t))
nonws = len(re.sub(r"\s", "", t))
print("bytes", len(raw_bytes), "chars", len(t), "nonws", nonws)
print("sha256", hashlib.sha256(raw_bytes).hexdigest())
print("lines", len(t.splitlines()))
print("wordlike han+tokens", han + tokens, "han", han, "tokens", tokens)

# title
m = re.search(r"^# (.+)$", t, re.M)
title = m.group(1)
print("title", title, "han_chars", len(re.findall(r"[\u4e00-\u9fff]", title)))

# Chinese abstract
m = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", t, re.S)
ab = m.group(1)
ab_han = len(re.findall(r"[\u4e00-\u9fff]", ab))
ab_tokens = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab))
print("zh_abstract han", ab_han, "tokens", ab_tokens, "wordlike", ab_han + ab_tokens, "chars", len(ab))

# English abstract
m = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", t, re.S)
en = m.group(1)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", en)))
print("en_abstract words", en_words)

# keywords
kw = re.search(r"\*\*关键词：\*\* (.+)", t).group(1)
kws = [x.strip() for x in re.split(r"[，,]", kw) if x.strip()]
print("keywords", len(kws), kws)

# references
refs = re.findall(r"^\[(\d+)\] ", t, re.M)
print("refs count", len(refs), "seq ok", refs == [str(i) for i in range(1, len(refs) + 1)])
body = t.split("## 参考文献")[0]
cited = []
for mm in re.finditer(r"\[(\d+)(?:-(\d+))?\]", body):
    a = int(mm.group(1)); b = int(mm.group(2)) if mm.group(2) else a
    cited += list(range(a, b + 1))
first_order = []
for c in cited:
    if c not in first_order:
        first_order.append(c)
print("first appearance order ok", first_order == list(range(1, len(refs) + 1)), first_order)

# abstract numbers present in body
ab_nums = [x for x in re.findall(r"-?\d+(?:\.\d+)?%?", ab) if len(x.replace("-", "").replace(".", "").replace("%", "")) >= 3]
body_only = t.replace(ab, "", 1)
missing = [x for x in dict.fromkeys(ab_nums) if x not in body_only]
print("abstract numbers", len(dict.fromkeys(ab_nums)), "missing in body", missing)

# punctuation
print("quotes", t.count("“"), "dash", t.count("——"), "semi", t.count("；"), "ell", t.count("……"), "ascii_semi", t.count(";"))

# self cites
for name in ["李悦", "晋良海", "钟化雨"]:
    print(name, "occurrences", len(re.findall(name, re.sub(r"\s", "", t))))
print("刊名《安全与环境工程》", t.count("《安全与环境工程》"))
for tag in ["表1", "表2", "表3", "图1", "图2", "图3"]:
    print(tag, t.count(tag))

# journal structure checks: reference years and language
ref_text = t.split("## 参考文献")[1].split("## 图注")[0]
entries = re.findall(r"^\[(\d+)\] (.+)$", ref_text, re.M)
recent = 0
eng = 0
for n, e in entries:
    yrs = re.findall(r"(?<!\d)(?:19|20)\d{2}(?!\d)", e)
    if any(int(y) >= 2021 for y in yrs):
        recent += 1
    if not re.search(r"[\u4e00-\u9fff]", e):
        eng += 1
print("recent_5y", recent, "/", len(entries), "=", round(100 * recent / len(entries), 1), "%")
print("english_only", eng, "/", len(entries), "=", round(100 * eng / len(entries), 1), "%")


