# -*- coding: utf-8 -*-
"""Build the Gate B v2 RE-REVIEW prompts (4 vendors, 4 roles) for the Chinese
submission manuscript v2 of round-013 candidate 3 (Eurostat ESAW hsw_n2_06
industry x part of body injured, 2014 and 2024), retargeted to 职业卫生与应急救援
(OHER). v2 is the revision answering the v1 Gate B P1 (6 items, all accepted) and
P2 items; re-review must confirm whether P0 is cleared and each v1 P1 is fixed,
with at least one vendor new relative to the v1 panel (DeepSeek, Zhipu GLM, Kimi;
new vendor in this re-review: Qwen3.6-27B on SiliconFlow)."""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业"
MS = os.path.join(STAGE3, "Manuscript_zh_v2_职业卫生与应急救援.md")
V1_PROMPT = os.path.join(STAGE3, "gateB_zh_v1_oher_prompt_deepseek.txt")
OUT_DIR = STAGE3

v1p = open(V1_PROMPT, encoding="utf-8").read()
start = v1p.index("STUDY SUMMARY:")
end = v1p.index("OHER V1 MANUSCRIPT METADATA:")
STUDY_SUMMARY = v1p[start:end].strip()

COMMON = """You are a peer reviewer conducting a Gate B RE-REVIEW (adversarial, independent) for 职业卫生与应急救援 \
(Occupational Health and Emergency Rescue, OHER; Chinese journal, 中国科技核心期刊, bimonthly, ISSN 1007-1326, \
CN 31-1719/R, sponsored by 上海市化工职业病防治院 and 上海市职业安全健康研究院; scope per its 投稿指南: 聚焦职业安全与健康、卫生应急、医学救援、\
化学品管理; sections include 职业安全健康、职业病防治的专题研究与述评, 各类中毒事故与安全事故的现场抢险、医疗急救、分析预测、防护技术, 职业卫生学调查与评价、\
检测与分析技术). The manuscript below is the REVISED Chinese Original Article (论著) submission manuscript v2 prepared for \
OHER under its Guide for Authors: title 25 Chinese characters (limit <=25), structured Chinese abstract 315 word-like \
(281 Chinese characters + 34 tokens, 429 characters total) within the required 300-500 characters, English abstract \
211 words corresponding to the Chinese, 6 keywords, full text 6,983 word-like (4,726 Chinese characters + 2,257 tokens) \
within the journal's 7,000-character cap for 论著, 15 references in sequential bracket numbering by order of first \
citation following GB/T 7714-2025 (>=10 required; 11/15 = 73.3% from the last 5 years), including 3 journal \
self-citations [12] Yuan et al. 2023, [13] Mai et al. 2023, [14] Yang et al. 2025 (three real OHER papers, verified) \
and the STROBE statement [15], plus three Chinese accident-statistics papers [9]-[11] from 安全与环境工程 kept for \
the China-linkage discussion; 3 main tables and 3 figures; display fraction formula (1); anonymous review version (no \
author name, affiliation, email, ORCID, ID or repository link in the manuscript; author information page separate). \
Be concrete, terse, and evidence-grounded; do not invent literature or numbers. Respond in English; quote short Chinese \
phrases from the manuscript where useful.

""" + STUDY_SUMMARY + """

OHER V2 MANUSCRIPT METADATA: 228 lines, 28,158 bytes, 17,286 characters (15,522 non-space), word-like 6,983 (4,726 \
Chinese characters + 2,257 tokens); Chinese abstract 315 word-like (281 Chinese characters + 34 tokens, 429 \
characters) in the required 300-500 range; English abstract 211 words; title 25 Chinese characters <= 25; 6 keywords \
(first 安全工程); 15 references [1]-[15] in order of first citation (3 OHER journal self-citations [12]-[14], STROBE \
[15]); 3 main tables (Table 1 sample flow and completeness 11 data rows, Table 2 2024 industry D_GE4 body-part median \
shares for 21 NACE sections, Table 3 2024 within-country-year fatal minus non-fatal paired differences national and \
11 reportable industries with † marking six industries with FAT median count 1-4), 3 main figures (completeness, 2024 \
industry composition, paired differences), supplementary S1-S7 and Figure S1 (STROBE checklist). Anonymous review \
version: data and code availability says the repository link is hidden in the anonymous version and is in the author \
information page. Declarations: 6 items (ethics not applicable; data and code availability; competing interests and \
funding none; author contribution; AI-use disclosure; STROBE pointer). This v2 is the revision of the OHER v1 \
manuscript (v1: 226 lines, 27,885 bytes, 17,121 characters, word-like 6,915, SHA-256 b0058fbe...d3514d; v2 adds 2 \
lines by adding one method-reference paragraph at the end of the Discussion and rewriting one 3.2 sentence; word-like \
+68, still within 7,000; Tables 1-3 data rows, references, figure legends and declarations are byte-identical to v1).

PRIOR GATE B v1 REVIEW AND REVISION CLAIMS (verify these independently; do NOT assume they are fixed):
- Prior v1 panel (3 independent vendors, same data/results): DeepSeek deepseek-v4-pro (adversarial) Verdict = Major \
revision, No P0; Kimi-K2.6 (independent third) Verdict = Minor revision, No P0; Zhipu glm-4-flash (verification) \
Verdict = Accept, No P0. All 3 explicitly had no P0; six P1 items were accepted; one Zhipu P1 (ecological fallacy not \
discussed) was checked and rejected as a misreading because v1 already stated it (lines 27, 51, 158).
- v1 P1-1 (3.2 "其余15个行业中位计数1至4起，只列补充材料" was inaccurate/ambiguous: in 2024 FAT has data for 20 industries \
(U has no FAT data); excluding the 5 counting-sufficient A, C, F, G, H leaves 15; among them E, I, M, N, O, P are \
already listed in Table 3 with † as exploratory only, and only B, D, J, K, L, Q, R, S, T are supplement-only). Claimed \
v2 fix: 3.2 now states this split explicitly (2024 FAT 有数据 20 行业中 A/C/F/G/H 五行业计数充足，E/I/M/N/O/P 六行业已在表3 \
以 † 列示只作探索性参考，B/D/J/K/L/Q/R/S/T 九行业只列补充材料，U 无 FAT 数据).
- v1 P1-2 (2014 flagged-country sensitivity not defined by severity). Claimed v2 fix: 3.4 now says by severity: D_GE4 \
includes BE, EL, FR (25 -> 28 countries; BP5 42.75% -> 42.71%), FAT includes BE, EL, NL (12 -> 15 countries; BP7 \
42.65% -> 41.67%), and NL and NO non-fatal completeness below 0.90 so not included.
- v1 P1-3 (OHER readership/practice linkage weak; two reviewers noted no China data and asked for a concrete \
transferable point). Claimed v2 fix: a non-inferential method-reference paragraph added at the end of the Discussion \
on uniform body-part definitions and separately reporting unspecified parts, denominators/valid reporting units/\
completeness, and within-reporting-unit paired comparisons with interval estimates [9-11], explicitly stating no \
inference about Chinese accident data; no new China data and European estimates unchanged; an old parallel sentence \
deleted to avoid duplication.
- v1 P1-4 (the Mai et al. single-case sentence overstrong). Claimed v2 fix: Discussion now says the reported \
blind-rescue accident [13] 提示关注有限空间等高风险作业与救援场景的致死风险.
- v1 P1-5 (English abstract lacked small-sample qualifier). Claimed v2 fix: English abstract adds "small paired \
sample" after 12/12 positive.
- v1 P1-6 (exploratory BH qualifier inconsistent). Claimed v2 fix: Chinese abstract, 3.4, Discussion and Conclusions \
all write 探索性 BH 校正 or 探索性 BH 校正通过; all q values kept.
- v1 P2 items claimed implemented in v2: Table 3 note explains that of the 14 FAT main-sample countries Switzerland and \
the Netherlands did not enter the D_GE4 main sample because non-fatal completeness was 4.9% and 73.4%, so the main \
pairing is 12 pairs; English abstract adds -31.99 for lower limbs and -2.94 for back; 3.2 splits the all-valid \
30-country sentence and the 2014 reference-year sentence; Discussion limitations adds that country coding tendency \
differences for categories such as whole body and multiple sites cannot be corrected. Not adopted: separator row in \
Table 3; the claimed completeness >1 issue was rejected after check (national-level max 1.0).
- Claimed v2 gate evidence (not a substitute for your own check): number reconciliation script 517 checks 0 failures; \
independent verification script 44 checks 0 failures; writing_check passed (0 straight quotes, 0 em dashes, 0 \
semicolons, 0 ellipses); gate_text FAIL 0 / WARN 0; writing-gate PASS (AI rate 49.3 low); paper_quality_gate PASS \
100/100; STROBE v2: 34 subitems, 33 Reported, 0 Partial, 1 N/A (6b), non-N/A coverage 100%.

INSTRUCTIONS:
1. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., a plain table of national/industry \
body-part shares by severity and year, or the existing Eurostat published tables / Statistics Explained products), and \
does the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", "stable", \
"consistent", "prevention priority", or trend claim)?
   4. Would 职业卫生与应急救援 send it for review / accept its scope, and what would reviewers demand? Consider that \
the journal is a Chinese occupational health and emergency rescue journal with a readership of occupational health \
practitioners, and the manuscript is a European multi-country ecological description of industry x body-part \
composition with no China data, three OHER self-citations, and a discussion linking to Chinese studies.
2. Verify EACH prior v1 P1 item independently (P1-1 to P1-6): for each, state FIXED / PARTIAL / NOT FIXED with quoted \
evidence from v2 (do not assume the claimed fix was applied correctly). Also check whether the v1 P2 items claimed \
implemented were indeed done. Verify that the v1 -> v2 edits dropped no necessary number, qualifier, limitation or \
sample definition (no trend inference, exploratory BH q, non-fatal qualifier, small paired sample, counting-sufficient \
industries), and check internal consistency: Chinese abstract vs English abstract vs text vs Tables 1-3; 2014 vs 2024 \
sample sizes and exclusion rules (stepwise 2014 flow, analysis-unit selection, national main 27/14 vs industry n \
28/25/26/12/14, pairing rule); denominator choice (sum_cls vs official TOTAL); zero-value country treatment; \
multiple testing and compositional constraint; reference numbering and whether cited studies are used accurately; \
anonymity (no name, affiliation, email, ORCID, ID or repository link); declarations and STROBE pointer.
3. List any remaining problems as P0 (must fix before submission; fatal to credibility or journal acceptance), P1 \
(should fix; material weakness), P2 (optional improvement), each item tight and concrete. If there is no P0, say so \
explicitly.
4. Check journal fit for 职业卫生与应急救援: scope (职业安全健康、职业卫生学调查与评价、安全事故分析与预测), 7,000-character \
limit, 300-500 character structured abstract, title <=25 characters, >=10 references GB/T 7714-2025, 3 self-citations \
adequate and substantively used, anonymized manuscript; whether the topic and framing fit a Chinese occupational \
health readership or whether a Chinese-practice linkage is needed.
5. Do NOT invent literature or numbers. Quote short Chinese phrases where useful.
6. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 \
concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1500 words. Required structure:
## Answers to four gate questions
## Prior v1 P1 verification
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (Chinese submission manuscript v2, 职业卫生与应急救援) ---

"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL reviewer (re-review round). Your primary job is to attack \
the revised OHER v2 manuscript: try to refute its main claim, test whether each v1 P1 fix is real and complete, check \
whether the added discussion paragraph introduced duplication, overstatement or a dropped qualifier, and identify any \
remaining fatal flaw or overclaim; test whether it now deserves publication in 职业卫生与应急救援. Be skeptical but \
fair; every objection must cite the manuscript text or numbers.\n\n""",
    "kimi": """ROLE ASSIGNMENT: You are an INDEPENDENT third-vendor reviewer (re-review round, original panel member). \
Give a fresh, balanced assessment of the revised OHER v2 study's contribution, validity, and fit to 职业卫生与应急救援, \
focusing on whether the main comparison (industry-level body-part composition and within-country-year \
fatal-minus-nonfatal paired difference) is a genuine, non-trivial addition over Eurostat published tables, whether the \
v1 P1 issues are truly resolved, and whether the study meets the journal's scope and quality expectations.\n\n""",
    "zhipu": """ROLE ASSIGNMENT: You are the VERIFICATION reviewer (re-review round, original panel member). Your primary \
job is to audit internal coherence of v2: check Chinese and English abstract numbers against each other and against \
the text and Tables 1-3, the stepwise 2014 and 2024 sample-flow arithmetic, analysis-unit selection versus national \
main sample, pairing rule, denominator and completeness arithmetic, wording of conclusions against the statistics, \
reference numbering and self-citations, anonymity of the manuscript, and whether the STROBE/declaration requirements \
are met. Verify each prior v1 P1 item from the v2 text itself. Report any mismatch you can verify; do not invent \
numbers.\n\n""",
    "qwen": """ROLE ASSIGNMENT: You are the NEW-VENDOR independent reviewer in this re-review panel (first independent \
read of the revised v2 manuscript; you did not see v1). Your primary job is to give a fresh, impartial evaluation of \
whether the revised manuscript is internally consistent, whether its conclusions stay within its descriptive evidence, \
whether the China-linkage paragraph and OHER self-citations are substantive rather than decorative, and whether \
v1 problems (listed above) are genuinely fixed. Audit the abstract-text-table consistency and the sample-flow \
arithmetic from the text yourself; report any mismatch you can verify and do not invent numbers.\n\n""",
}


def build():
    ms_bytes = open(MS, "rb").read()
    ms = ms_bytes.decode("utf-8")
    print("manuscript", len(ms), "chars", len(ms_bytes), "bytes",
          "sha256", hashlib.sha256(ms_bytes).hexdigest())
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + ms
        out = os.path.join(OUT_DIR, "gateB_zh_v2_oher_prompt_%s.txt" % role)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(prompt)
        print(role, "prompt chars", len(prompt),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "->", os.path.basename(out))


if __name__ == "__main__":
    build()
