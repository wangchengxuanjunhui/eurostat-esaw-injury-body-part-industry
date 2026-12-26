# -*- coding: utf-8 -*-
"""Build the Gate B v1 prompts (3 vendors, 3 roles) for the Chinese submission
manuscript v1 of round-013 candidate 3 (Eurostat ESAW hsw_n2_06 industry x part
of body injured, 2014 and 2024) retargeted to 职业卫生与应急救援 (OHER).
The study summary is reused verbatim from the v5 prompt of the same candidate
(same data and results); the manuscript text is the OHER v1."""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业"
MS = os.path.join(STAGE3, "Manuscript_zh_v1_职业卫生与应急救援.md")
V5_PROMPT = os.path.join(STAGE3, "gateB_zh_v5_prompt_deepseek.txt")
OUT_DIR = STAGE3

v5 = open(V5_PROMPT, encoding="utf-8").read()
start = v5.index("STUDY SUMMARY:")
end = v5.index("V5 MANUSCRIPT METADATA:")
STUDY_SUMMARY = v5[start:end].strip()

COMMON = """You are a peer reviewer conducting a Gate B independent adversarial \
review for 职业卫生与应急救援 (Occupational Health and Emergency Rescue, OHER; Chinese journal, 中国科技核心期刊, \
bimonthly, ISSN 1007-1326, CN 31-1719/R, sponsored by 上海市化工职业病防治院 and 上海市职业安全健康研究院; scope per \
its 投稿指南: 聚焦职业安全与健康、卫生应急、医学救援、化学品管理; sections include 职业安全健康、职业病防治的专题研究与述评, \
各类中毒事故与安全事故的现场抢险、医疗急救、分析预测、防护技术, 职业卫生学调查与评价、检测与分析技术). The manuscript below is \
the Chinese Original Article (论著) submission manuscript v1 prepared for OHER under its Guide for Authors: title 25 \
Chinese characters (limit <=25), structured Chinese abstract 312 word-like (278 Chinese characters + 34 tokens, 426 \
characters total) within the required 300-500 characters, English abstract 200 words corresponding to the Chinese, 6 \
keywords, full text 6,915 word-like (4,696 Chinese characters + 2,219 tokens) within the journal's 7,000-character cap \
for 论著, 15 references in sequential bracket numbering by order of first citation following GB/T 7714-2025 (>=10 \
required; 11/15 = 73.3% from the last 5 years, 9/15 = 60.0% English-only entries, Chinese references with English \
parallel entries), including 3 journal self-citations [12] Yuan et al. 2023, [13] Mai et al. 2023, [14] Yang et al. 2025 \
(three real OHER papers, verified) and the STROBE statement [15]; 3 main tables and 3 figures; display fraction formula \
(1); anonymous review version (no author name, affiliation, email, ORCID, ID or repository link in the manuscript; \
author information page separate). Be concrete, terse, and evidence-grounded; do not invent literature or numbers. \
Respond in English; quote short Chinese phrases from the manuscript where useful.

STUDY SUMMARY: """ + STUDY_SUMMARY + """

OHER V1 MANUSCRIPT METADATA: 226 lines, 27,885 bytes, 17,121 characters (15,370 non-space), word-like 6,915 (Chinese \
characters 4,696 + tokens 2,219); Chinese abstract 312 word-like (278 Chinese characters + 34 tokens, 426 characters) \
in the required 300-500 range; English abstract 200 words; title 25 Chinese characters <= 25; 6 keywords (first 安全工程); \
15 references [1]-[15] in order of first citation (3 OHER journal self-citations [12]-[14], STROBE [15]); 3 main tables \
(Table 1 sample flow and completeness, Table 2 2024 industry D_GE4 body-part median shares for 21 NACE sections, Table 3 \
2024 within-country-year fatal minus non-fatal paired differences national and 11 reportable industries with † marking \
six industries with FAT median count 1-4), 3 main figures (completeness, 2024 industry composition, paired differences), \
supplementary S1-S7 and Figure S1 (STROBE checklist). Declarations: ethics not applicable (public aggregate \
statistics); data and code availability omits repository link for anonymity and points to author information page; \
competing interests and funding none; author contribution; AI-use disclosure. This v1 is a RE-TARGETED, COMPRESSED \
version of the Chinese v5 submission manuscript prepared for 安全与环境工程 (v5: 242 lines, 42,390 bytes, 24,211 \
characters, word-like 10,923; abstract 300 word-like; English abstract 395 words; 16 references including 3 安全与环境 \
工程 self-citations and the STROBE statement). Changes v5 -> OHER v1: full text 10,923 -> 6,915 word-like (-4,008, \
-36.7%); English abstract 395 -> 200 words; Chinese abstract 300 -> 312 word-like (still within 300-500); references 16 \
-> 15 (removed Lombardi 2019, Martarinza 2026, Aydogan 2026, Rađenović 2023 and the 3 安全与环境工程 self-citations; \
added 3 OHER self-citations [12]-[14] and STROBE [15]); title changed to 欧洲主样本国家职业事故行业伤害部位构成与严重度 \
梯度; Results and Discussion selectively condensed, main result numbers and boundaries retained (claim by the authors). \
Prior Gate B v5 on 安全与环境工程 (NOT this OHER text): DeepSeek = Accept, Qwen = Minor revision, Kimi = Minor \
revision; no P0; v4 P1-1 to P1-5 judged FIXED; remaining P2 items were China-linkage depth, stability wording, and \
emphasis on single-variable exploratory q values. Do not assume those conclusions transfer to this compressed OHER \
v1: verify the present text independently, especially that the condensation dropped no necessary qualifier or number. \
Gate evidence for v1 claimed by the authors: number reconciliation script 501 checks 0 failures; writing_check passed \
(0 straight quotes, 0 em dashes, 0 semicolons, 0 ellipses); gate_text FAIL 0 / WARN 0; writing-gate PASS (AI rate \
49.5 low); paper_quality_gate PASS 100/100 (innovation 40/40, academic 30/30, quality 30/30); STROBE v1 34 subitems \
33 Reported / 1 N/A (6b), non-N/A coverage 100%.

INSTRUCTIONS:
1. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., a plain table of national/industry \
body-part shares by severity and year, or the existing Eurostat published tables / Statistics Explained products), and \
does the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", "stable", \
"consistent", "prevention priority", or trend claim)?
   4. Would 职业卫生与应急救援 send it for review / accept its scope, and what would reviewers demand? Consider that \
the journal is a Chinese occupational health and emergency rescue journal (中国科技核心) with a readership of \
occupational health practitioners, and the manuscript is a European multi-country ecological description of industry x \
body-part composition with no China data, three OHER self-citations, and a preface linking to three Chinese studies.
2. Verify the compression and internal consistency independently: Chinese abstract vs English abstract vs text vs \
Tables 1-3; sample sizes and exclusion rules 2014 vs 2024 (stepwise 2014 flow, analysis-unit selection, national main \
27/14 vs industry n 28/25/26/12/14, pairing rule); whether any main result number, qualifier (e.g., exploratory BH q, \
non-fatal qualifier, no trend inference / no extrapolation, small-sample caveat, counting-sufficient industries), \
limitation or sample definition was dropped or altered by the condensation; denominator choice (sum_cls vs official \
TOTAL); zero-value country treatment; multiple testing and compositional constraint; reference numbering and whether \
the cited studies are used accurately; anonymity (no name, affiliation, email, ORCID, ID or repository link); \
declarations and STROBE pointer.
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
## Compression and internal-consistency verification
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (Chinese submission manuscript v1, 职业卫生与应急救援) ---

"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL reviewer. Your primary job is to attack the manuscript: \
try to refute its main claim, question the data and definitions, test whether the compression from the 安全与环境工程 v5 \
text dropped numbers, qualifiers or sample definitions, check whether the conclusions are overstated, and identify \
any fatal flaw or overclaim; test whether it now deserves publication in 职业卫生与应急救援. Be skeptical but fair; \
every objection must cite the manuscript text or numbers.\n\n""",
    "kimi": """ROLE ASSIGNMENT: You are an INDEPENDENT third-vendor reviewer. Give a fresh, balanced assessment of the \
OHER v1 study's contribution, validity, and fit to 职业卫生与应急救援, focusing on whether the main comparison \
(industry-level body-part composition and within-country-year fatal-minus-nonfatal paired difference) is a genuine, \
non-trivial addition over Eurostat published tables, whether the compressed text remains internally consistent and \
complete (no dropped qualifiers or numbers), whether the three OHER self-citations are substantively used, and whether \
the study meets the journal's scope and quality expectations.\n\n""",
    "zhipu": """ROLE ASSIGNMENT: You are the VERIFICATION reviewer. Your primary job is to audit internal coherence: check \
Chinese and English abstract numbers against each other and against the text and Tables 1-3, the stepwise 2014 and \
2024 sample-flow arithmetic, analysis-unit selection versus national main sample, pairing rule, denominator and \
completeness arithmetic, wording of conclusions against the statistics, reference numbering and self-citations, \
anonymity of the manuscript, and whether the STROBE/declaration requirements are met. Report any mismatch you can \
verify from the text; do not invent numbers.\n\n""",
}


def build():
    ms_bytes = open(MS, "rb").read()
    ms = ms_bytes.decode("utf-8")
    print("manuscript", len(ms), "chars", len(ms_bytes), "bytes",
          "sha256", hashlib.sha256(ms_bytes).hexdigest())
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + ms
        out = os.path.join(OUT_DIR, "gateB_zh_v1_oher_prompt_%s.txt" % role)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(prompt)
        print(role, "prompt chars", len(prompt),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "->", out)


if __name__ == "__main__":
    build()
