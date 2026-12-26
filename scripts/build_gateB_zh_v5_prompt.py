# -*- coding: utf-8 -*-
"""Build the Gate B v5 RE-REVIEW prompts (3 vendors, 3 roles) for the Chinese
submission manuscript v5 of round-013 candidate 3 (Eurostat ESAW hsw_n2_06
industry x part of body injured, 2014 and 2024). Target journal: 安全与环境工程.
v5 answers the v4 Gate B re-review P1-1 to P1-5 and the mergeable P2-1, P2-2,
P2-4 items. This re-review must confirm whether the v4 P1 items are resolved and
whether any P0 remains, with at least one vendor new relative to the original
v1 panel (DeepSeek, Zhipu GLM, Kimi)."""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业"
MS = os.path.join(STAGE3, "Manuscript_zh_v5_安全与环境工程.md")
OUT_DIR = STAGE3

COMMON = """You are a peer reviewer conducting a Gate B RE-REVIEW (adversarial, independent) for 安全与环境工程 \
(Safety and Environmental Engineering; Chinese journal: 北大中文核心 2023, CSCD 来源期刊 2025-2026 扩展版, \
中国科技核心 CSTPCD 2025, RCCSE A, 中国科协安全科学领域高质量科技期刊 T1; scope includes safety science and \
engineering, safety management, occupational health engineering and disaster prevention). The manuscript below is the \
REVISED Chinese submission manuscript v5 prepared for 安全与环境工程 under its Guide for Authors: Chinese abstract \
250-300 characters (here 300 word-like, 267 Chinese characters), English abstract corresponding to the Chinese \
(here 395 words), title <=25 characters (here 25), 4-7 keywords (here 6, first keyword 安全工程 / Safety engineering), \
>=15 references with >=30% from the last 5 years (here 11/16 = 68.8%) and >30% English (here 13/16 = 81.2%), \
sequential bracket numbering in order of first citation, bilingual entries for Chinese references (here 16 references \
including 3 journal self-citations [13]-[15] and the STROBE statement [16]), tables and figures with bilingual titles \
placed in the text, anonymous review version (no author identity in the manuscript). The journal sets no explicit word \
limit but asks for concise writing (here word-like 10,923). Be concrete, terse, and evidence-grounded; do not invent \
literature or numbers. Respond in English; quote short Chinese phrases from the manuscript where useful.

STUDY SUMMARY: A descriptive ecological analysis of the joint distribution of 8 body-part categories across 21 NACE \
Rev. 2 industries and the fatal versus non-fatal severity gradient in recorded occupational accidents across European \
countries, using Eurostat ESAW table hsw_n2_06 (Accidents at work by NACE Rev. 2 activity and part of body injured, \
DOI 10.2908/HSW_N2_06, API metadata updated 2026-09-25; data downloaded from the Eurostat API on 2026-12-26, 31 \
countries, 2008-2024, 17 years; main comparison year 2024, secondary comparison 2014; unit NR counts; activity \
TOTAL/A-U, severities D_GE4 non-fatal 4+ days absence and FAT fatal). Body parts: BP1 head, BP2 neck, BP3 back, BP4 \
trunk and viscera, BP5 upper limbs, BP6 lower limbs, BP7 whole body and multiple sites, OTH other, UNK unspecified. \
Category shares use the sum of the eight categories (sum_cls, BP1-BP7 plus OTH) as denominator (Eq. 1); completeness C \
= sum_cls / TOTAL; UNK is the residual TOTAL - sum_cls and official TOTAL is used only as a sensitivity denominator. \
A country-year is valid when TOTAL > 0, sum_cls > 0 and all 8 categories have values; total-class sums exceed TOTAL by \
rounding in some cells (max absolute difference 3 in 2014 and 2024, 12 in 2008). Zero-value countries (TOTAL present \
but categories all 0) are treated as not reporting, not as zero shares. Main-sample selection is at the analysis-unit \
level (country x year x industry x severity): completeness is evaluated on the TOTAL row for national estimates and on \
the specific industry row for industry estimates, so industry-level analysis samples need not equal the national main \
sample. A unit enters the non-fatal main sample when it has no status flag and completeness >= 0.90; a fatal unit \
additionally requires the country-level FAT total >= 20 cases (rationale: reduce dominance of small-count countries in \
medians and rank tests; 0.90 corresponds to unspecified-part residual <= 10%). In 2014, BE, EL, FR, NL, NO carry b \
flags and are excluded (included only in sensitivity). Within-year pairs require both severities in the main sample that \
year; cross-year pairs require the same severity main sample in both 2014 and 2024. Industry-level results: reportable \
industries have >=10 main pairs; counting-sufficient industries have >=10 main-sample countries and median industry FAT \
count >=5. Summary measures are cross-country medians, IQR (inclusive method) and contributing country count n. \
Inference: within-country-year paired difference (FAT share minus D_GE4 share) with country bootstrap 95% CI (2,000 \
resamples, seed 20261226), two-sided Wilcoxon signed-rank test (tie-corrected normal approximation) and \
Benjamini-Hochberg q across the 8 categories (shares sum to 100% and paired differences sum to 0, a 7-dimensional \
simplex, so categories are not independent and q is exploratory). Exact sign tests, 20,000-permutation tests and an \
8-category sign-flip multivariate permutation test are added as small-sample/compositional sensitivity checks. The \
2014-2024 within-country paired change is an exploratory secondary outcome. Sensitivity analyses: completeness \
thresholds 0.80/0.85/0.90/0.95; FAT count thresholds 0-50; official TOTAL denominator; EU27_2020 aggregate reference; \
inclusion of 2014 flagged countries; merged NACE groups. Key samples: 2014 D_GE4 national main 25 countries, FAT \
national main 12; 2024 D_GE4 national main 27, FAT national main 14; within-country-year main pairs 11 (2014: AT, BG, \
DE, ES, FI, IE, LT, PL, PT, RO, SI) and 12 (2024: AT, BG, DE, EL, ES, FI, HU, LT, PL, PT, RO, SK); 2024 FAT valid 29 \
countries (IE zero row; UK missing). 2014 sample flow: 31 countries all valid; completeness >= 0.90 for D_GE4 28 \
countries and FAT 18; flagged countries BE, EL, FR, NL, NO; among the D_GE4 >=0.90 set BE, EL, FR are flagged while NL \
(0.7419) and NO (0.4401) are already below 0.90, leaving 25; among the FAT >=0.90 set BE, EL, NL are flagged, leaving \
15, after which CY (5 cases), IS (2) and MT (4) fall below the 20-case threshold, leaving 12. 2024 sample flow: UK \
missing; D_GE4 valid 30, >=0.90 27, main 27; FAT has TOTAL rows for 30 countries, IE is an all-zero row, valid 29, \
>=0.90 19, after country-level FAT >=20 main 14. Industry-level examples: in 2024 D_GE4 industries A (agriculture), F \
(construction) and R (arts/recreation) have n=28 countries because the Netherlands has national completeness 0.7340 \
but industry completeness 1.0000, 0.9352 and 1.0000; 2024 FAT industry A has 16 countries (adds DK and LV; national \
FAT completeness 0.6563 and 0.7600, industry A completeness 1.0000, country FAT counts 32 and 25), industry O has 16 \
countries (adds CZ, DK and IT; O completeness 1.0000, country FAT counts 70, 32 and 482), while LT in the national main \
sample has no valid O row. Paired n can be smaller than the single-severity analysis-sample country count: 2024 FAT \
industries A and O have 16 analysis-sample countries each but paired n of 15 and 14, because CH has no valid D_GE4 \
industry A row (completeness 0.0460) and for industry O CH (0.0554) and NL (0.6602) fall below 0.90. Key 2024 national \
results: D_GE4 national main 27 countries BP5 41.15% (IQR 37.48-43.92), BP6 32.03% (29.70-34.03), BP1 8.51% \
(6.96-10.05), BP3 5.92%, BP4 4.47%, BP7 3.13%, BP2 1.23%; all-valid 30 countries BP5 40.63%, BP6 31.71%, BP1 8.71%, \
BP3 6.14%. FAT national main 14 countries BP7 53.16% (42.65-59.96), BP1 23.32% (20.93-28.78), BP4 12.08% \
(7.94-16.84), BP6 1.76%; all-valid 29 countries BP7 50.00%, BP1 22.86%, BP4 12.50%, BP2 0.00%. 2024 industry-level \
D_GE4: 13 of 21 industries have BP5 as sole median leader, 7 have BP6 as sole leader, and D (electricity and gas) is \
tied 33.33% for BP5 and BP6; BP5 median share ranges from 27.89% (R arts and recreation) to 53.38% (C manufacturing); \
BP6 from 25.47% (C) to 46.21% (R); BP7 median share across D_GE4 industries 0.00%-7.37%. 2024 FAT industry-level counts: \
only 5 industries counting sufficient (A, C, F, G, H; median FAT count 7-17), their BP7 median 48.32%-65.52% and BP1 \
15.38%-25.71%, BP5/BP6 0.00%; six reportable industries E, I, M, N, O, P have median FAT count 1-4 and are marked † as \
exploratory only; the other industries without FAT data / reportable pairs are supplement-only. Paired differences 2024 \
(12 pairs): BP7 +50.62 pp (12/12 positive, p=0.0025, q=0.0040, bootstrap 95% CI 38.91 to 57.78), BP1 +16.02 (12/12, \
q=0.0040), BP4 +8.68 (12/12, q=0.0040), BP5 -40.14 (0/12, q=0.0040, CI -43.48 to -38.08), BP6 -31.99 (0/12, \
q=0.0040), BP3 -2.94 (1/12, q=0.0180), BP2 -0.08 (6/12, q=0.4101), OTH 0.00 (5/12, q=0.1773). Exact sign test p for the \
five 12/12 categories = 0.0005; 20,000-permutation p < 0.001; 8-category multivariate sign-flip exact p = 0.0005 \
(sum of squared mean differences 5,489.28, 4,096 sign patterns); Hotelling T2 and CLR results also p=0.0005. With \
completeness >=0.90 only (17 pairs): BP7 50.77, BP5 -40.06, BP1 14.11, BP4 9.00; all-valid 29 pairs: 46.31, -39.72, \
14.91, 8.36. 2014 (11 pairs): BP7 +39.69, BP5 -40.03, BP1 +17.51, BP4 +14.80. Industry paired differences in 11 \
reportable industries: BP5 negative in all 11 (-54.24 to -28.27); BP7 positive in 10 (I 0.00; range 0.00% to 73.78% \
in M); BP1 from -6.11% (M) to 30.33% (I). 2014-2024 paired change: D_GE4 24 pairs, BP6 +1.47 pp (18 up 6 down, \
p=0.0041, q=0.0302) and BP2 -0.20 (5 up 19 down, p=0.0076, q=0.0302) pass BH; BP7 +0.69 (q=0.0533), BP5 -0.94 \
(q=0.1393), BP1 -0.37 (q=0.6599), BP4 +0.11 (q=0.9431) do not; FAT 10 pairs none pass BH (largest BP4 -6.23, BP7 \
+5.00). Sensitivity: completeness thresholds 0.80/0.85/0.90 all 27 countries BP5 41.15%, 0.95 25 countries BP6 32.45%; \
all-valid 30 BP5 40.63%; FAT fixed count >=20 with completeness 0.80/0.85 15 countries BP7 52.73%, 0.90 14 BP7 53.16%, \
0.95 12 BP7 54.30%; FAT count thresholds 0/10/20/30/50 give 17/13/12/11/9 pairs with BP7 median 50.47-50.77 and BP5 \
-40.74 to -39.54; official TOTAL denominator maximum absolute difference 2.27 pp (national BP5 40.17%); EU27_2020 2024 \
D_GE4 completeness 0.9728 and BP5 40.75%, BP6 30.80%, FAT completeness only 0.7336 and BP7 43.97% (reference only); \
including 2014 flagged countries changes D_GE4 BP5 from 42.75% to 42.71% and FAT BP7 from 42.65% to 41.67%; industry \
FAT count >=10 leaves A 7, C 7, F 9, G 6, H 8 countries and I/P 0; merged groups 2024 D_GE4 goods 27 countries BP5 \
46.93%/BP6 29.20%, services 25 countries BP5 35.96%/BP6 34.45%, FAT merged groups only 5 and 1 countries and not \
reportable.

V5 MANUSCRIPT METADATA: 242 lines, 42,390 bytes, 24,211 characters (22,144 non-space), word-like 10,923 (trimmed from \
11,151 in v4, -228); Chinese abstract 300 word-like (267 Chinese characters, 33 tokens) <= 300; English abstract 395 \
words; title 25 Chinese characters <= 25; 6 keywords (first 安全工程); 16 references including 3 journal self-citations \
[13]-[15] and the STROBE statement [16]; 3 main tables (Table 1 sample flow and completeness, Table 2 2024 industry \
D_GE4 body-part median shares, Table 3 2024 paired differences national and 11 reportable industries with † marking six \
non-count-sufficient industries E, I, M, N, O, P), 3 main figures (completeness, 2024 industry composition heatmap, \
paired differences), supplementary Tables S1-S7 and Figure S1 (S7 now synced byte-for-byte to STROBE_checklist_zh_v5.md; \
STROBE v5: 34 subitems, 33 Reported, 0 Partial, 1 N/A item 6b, non-N/A coverage 100%). Formula (1) for Share_m is a \
display fraction. Single author, School of Safety Engineering, China University of Mining and Technology (author identity \
kept in a separate author information page v3 for anonymous review; the full public repository link is in that author \
page, NOT in the anonymous manuscript). Declarations: ethics not applicable (public aggregate statistics); data and code \
availability statement omits the repository link/username for anonymous review and points to the separate author \
information page and submission system, naming the main analysis script scripts/build_injury_industry_stage2.py; \
competing interests none; funding none; AI-use disclosure; STROBE checklist in supplement. Gate evidence for v5: number \
reconciliation script 690 checks 0 failures; writing_check passed (0 straight quotes, 0 em dashes, 0 semicolons, 0 \
ellipses, no AI-tone words); gate_text FAIL 0 / WARN 0; writing-gate PASS (AI rate 50.5 low); paper_quality_gate PASS \
100/100 (innovation 40/40, academic 30/30, quality 30/30; note this score uses the v1 Gate B record and this re-review \
is the remaining check); 4 figures generated at 600 dpi (PNG and TIF, 15 cm width) with independent verification 2028 \
assertions 0 failures; public repository v5 sync, single-column Word layout, Gate A page-by-page render inspection and \
Gate C mechanical check are pending after this re-review (to be redone on v5).

PRIOR GATE B v4 REVIEW AND REVISION CLAIMS (verify these independently; do NOT assume they are fixed):
- v4 Gate B panel: DeepSeek = Minor revision, Qwen = Minor revision (vendor new relative to the original v1 panel of \
DeepSeek, Zhipu GLM, Kimi), Kimi = Minor revision. v4 P0 was CLEARED (no P0 found; v3 P0-4 stepwise 2014 sample-flow \
arithmetic and P0-5 anonymous-manuscript identity leak were both judged CLEARED by all three vendors). The remaining v4 \
items were five P1 and five P2.
- v4 P1-1 (NOT FIXED in v4): the Chinese abstract wrote 跨年变化经BH校正的为下肢1.47与颈部−0.20个百分点 without the \
non-fatal qualifier, while the English abstract says "Two non-fatal changes passed Benjamini-Hochberg correction, lower \
limbs +1.47 and neck -0.20 percentage points" and section 3.4 specifies D_GE4 24 pairs and FAT 10 pairs. Claimed v5 fix: \
Chinese abstract now reads 非致死跨年变化经BH校正的为下肢1.47与颈部−0.20个百分点 and 另1个上下肢并列居首 becomes \
1个上下肢并列居首; Chinese abstract 298 -> 300 word-like (still <= 300), all numbers retained.
- v4 P1-2 (NOT FIXED in v4): section 2.4 said the UNK unspecified-part residual "占多数" for all three below-threshold \
countries (CH 4.9%, NL 73.4%, NO 16.9% completeness), which is false for the Netherlands. Claimed v5 fix: section 2.4 \
now gives the UNK residual as a share of official TOTAL for the three countries (95.1%, 26.6%, 83.1%), states only \
Switzerland and Norway are majority and the Netherlands is not, deletes the original 其UNK未指明部位占多数 phrase, and \
the discussion (section 4) is updated to the same numbers.
- v4 P1-3 (NOT FIXED in v4): Table 3 industry columns show only BP7, BP5, BP1 and BP4 without explaining the omission. \
Claimed v5 fix: Table 3 note adds 表3行业列选BP7、BP5、BP1与BP4四类，其余BP6、BP3、BP2与OTH的全国层与行业层结果见补充表S4, \
and retains the S4 pointer for the full 8-category results.
- v4 P1-4 (NOT FIXED in v4): full text 11,151 word-like (up from 10,682 in v3) with repeated numbers and qualifiers in \
Results, Discussion and Conclusions; the journal asks for concise writing but has no explicit word limit. Claimed v5 \
fix: selective de-duplication — Discussion opening 284->236, composition paragraph 634->539, severity paragraph 268->254, \
completeness paragraph 820->649, limitations 382->365, conclusion 287->272 (seven paragraphs 2,803->2,443, -360); full \
text 11,151->10,923 word-like (-228), all main result numbers and limits retained.
- v4 P1-5 (NOT FIXED in v4): China relevance mapping still generic in the three practice suggestions. Claimed v5 fix: \
the three suggestions are tied specifically to the three cited Chinese studies [13] Li Yue (accident disaster mortality \
spatial-temporal statistics and statistical system), [14] Jin Lianghai (construction accident investigation report \
text), [15] Zhong Huayu (process industry accident causes by grade, type and industry); no new China data; the \
manuscript states its position as a methodological reference on statistical definitions and reporting structure and \
does not change European estimates.
- v4 P2-1: the A/O pairing example lacked the CH/NL completeness details; claimed v5 fix: section 3.1 adds CH industry \
A D_GE4 completeness 0.0460 and industry O CH 0.0554 / NL 0.6602.
- v4 P2-2: add a search-scope qualifier; claimed v5 fix: Introduction adds 据本文检索所及 before the gap statement.
- v4 P2-4: merge repeated ecological disclaimers; claimed v5 fix: repeated ecological/individual-risk disclaimers are \
reduced to one methodological positioning and one conclusion boundary (e.g., sentence "但不能识别个体风险或因果效应" \
removed from the severity-gradient paragraph; "份额不等同于风险" removed from Limitations). Figures 2 and 3/Table 2 and 3 \
kept (complementary).
- Other v4 P2 items (optional, not required): further English abstract compression; Qwen's remarks on Europe practice \
implications and early main results in the introduction; DeepSeek P2 on text repetition. v5 did not add new China data \
or new results.

INSTRUCTIONS:
1. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., a plain table of national/industry \
body-part shares by severity and year, or the existing Eurostat published tables / Statistics Explained products), and \
does the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", "stable", \
"consistent", "prevention priority", or trend claim)?
   4. Would 安全与环境工程 send it for review / accept its scope, and what would reviewers demand? Consider that the \
journal is a Chinese safety and environment journal and the manuscript is a European multi-country ecological \
description of industry x body-part composition with no China data, only three journal self-citations and a discussion \
linking to Chinese accident studies.
2. Verify EACH prior v4 P1 item independently: for P1-1 to P1-5 state FIXED or NOT FIXED with quoted evidence from \
v5 (do not assume the claimed fix was applied correctly). Also check whether the v4 P2 items that v5 claims to have \
addressed (P2-1, P2-2, P2-4) were adequately handled, and whether the v5 condensation introduced any numerical \
inconsistency or dropped a necessary qualifier.
3. List any remaining problems as P0 (must fix before submission; fatal to credibility or journal acceptance), P1 \
(should fix; material weakness), P2 (optional improvement), each item tight and concrete. If there is no P0, say so \
explicitly.
4. Check the manuscript against its own reported evidence: abstract numbers vs text vs Tables 1-3 (Chinese and \
English abstracts must agree with each other and with the text/tables); sample sizes and exclusion rules 2014 vs 2024 \
(including the stepwise 2014 flow, analysis-unit definition and national vs industry sample discrepancies, pairing \
rule); wording of conclusions vs the reported statistics; denominator choice (sum_cls vs official TOTAL); zero-value \
country treatment; multiple testing; small-sample inference; compositional constraint (shares sum to 100%, paired \
differences sum to 0); representativeness given countries excluded from the main samples (e.g., DE, FR, IT, NL, SE, \
DK, NO and others) and countries with missing/zero data (UK, IE); anonymity of the manuscript text (check for any \
author-identifying link, username, name, email, ORCID or ID); whether cited evidence is used accurately; whether the \
Chinese journal fit is adequate; conciseness given word-like 10,923 and no explicit word limit.
5. Do NOT invent literature or numbers. Quote short Chinese phrases where useful.
6. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 \
concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1500 words. Required structure:
## Answers to four gate questions
## Prior v4 P1 verification
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (Chinese submission manuscript v5, 安全与环境工程) ---

"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL reviewer (v5 re-review round). Your primary job is to \
attack the revised manuscript: try to refute its main claim, question the data and definitions, test whether the v4 \
P1-1 to P1-5 fixes are real and complete (non-fatal qualifier in the Chinese abstract, Netherlands UNK statement, \
Table 3 column note, condensation without losing numbers/limits, China-linkage specificity), check the claimed v4 P2 \
fixes, and identify any remaining fatal flaws or overclaims; test whether it now deserves publication in \
安全与环境工程. Be skeptical but fair; every objection must cite the manuscript text or numbers.\n\n""",
    "qwen": """ROLE ASSIGNMENT: You are the VERIFICATION reviewer (vendor new relative to the original v1 panel, \
independent read of the v5 revision). Your primary job is to audit internal coherence: check Chinese and English \
abstract numbers against each other and against the text and Tables 1-3, the stepwise 2014 and 2024 sample-flow \
arithmetic, analysis-unit selection versus national main sample (27/14 vs industry 28/16 and paired 15/14), pairing \
rule, denominator and completeness arithmetic, the Netherlands 26.6% UNK residual and Swiss/Norwegian 95.1%/83.1% \
figures, wording of conclusions against the statistics, reference numbering and self-citations, the supplementary S7 \
sync claim, anonymity of the manuscript, and whether the STROBE/declaration requirements are met. Verify the prior v4 \
P1-1 to P1-5 and the claimed P2 fixes from the manuscript text itself. Report any mismatch you can verify from the \
text; do not invent numbers.\n\n""",
    "kimi": """ROLE ASSIGNMENT: You are an INDEPENDENT third-vendor reviewer. Give a fresh, balanced assessment of the \
v5 revised study's contribution, validity, and fit to 安全与环境工程, focusing on whether the main comparison \
(industry-level body-part composition and within-country-year fatal-minus-nonfatal paired difference) is a genuine, \
non-trivial addition over Eurostat published tables, whether the v4 P1-1 to P1-5 issues are truly resolved, whether the \
shortened v5 text remains internally consistent and complete (no dropped qualifiers or numbers), and whether the study \
meets the journal's scope and quality expectations. Also check for any new inconsistency introduced by the v5 edits.\
\n\n""",
}


def build():
    ms_bytes = open(MS, "rb").read()
    ms = ms_bytes.decode("utf-8")
    print("manuscript", len(ms), "chars", len(ms_bytes), "bytes",
          "sha256", hashlib.sha256(ms_bytes).hexdigest())
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + ms
        out = os.path.join(OUT_DIR, "gateB_zh_v5_prompt_%s.txt" % role)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(prompt)
        print(role, "prompt chars", len(prompt),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "->", out)


if __name__ == "__main__":
    build()
