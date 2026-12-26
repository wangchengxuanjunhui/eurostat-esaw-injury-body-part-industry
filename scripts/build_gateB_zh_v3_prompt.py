# -*- coding: utf-8 -*-
"""Build the Gate B v3 RE-REVIEW prompts (3 vendors, 3 roles) for the Chinese
submission manuscript v3 of round-013 candidate 3 (Eurostat ESAW hsw_n2_06
industry x part of body injured, 2014 and 2024). Target journal: 安全与环境工程.
v3 answers the v2 Gate B re-review P0-3, five P1 and two P2 items. This
re-review must confirm whether P0 is cleared, with at least one vendor new
relative to the original v1 panel (DeepSeek, Zhipu GLM, Kimi)."""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害部位行业"
MS = os.path.join(STAGE3, "Manuscript_zh_v3_安全与环境工程.md")
OUT_DIR = STAGE3

COMMON = """You are a peer reviewer conducting a Gate B RE-REVIEW (adversarial, independent) for 安全与环境工程 \
(Safety and Environmental Engineering; Chinese journal: 北大中文核心 2023, CSCD 来源期刊 2025-2026 扩展版, \
中国科技核心 CSTPCD 2025, RCCSE A, 中国科协安全科学领域高质量科技期刊 T1; scope includes safety science and \
engineering, safety management, occupational health engineering and disaster prevention). The manuscript below is the \
REVISED Chinese submission manuscript v3 prepared for 安全与环境工程 under its Guide for Authors: Chinese abstract \
250-300 characters (here 298 word-like, 265 Chinese characters), English abstract corresponding to the Chinese \
(here 441 words), title <=25 characters (here 25), 4-7 keywords (here 6, first keyword 安全工程 / Safety engineering), \
>=15 references with >=30% from the last 5 years (here 11/16 = 68.8%) and >30% English (here 13/16 = 81.2%), \
sequential bracket numbering in order of first citation, bilingual entries for Chinese references (here 16 references \
including 3 journal self-citations [13]-[15] and the STROBE statement [16]), tables and figures with bilingual titles \
placed in the text, anonymous review version (no author identity in the manuscript). The journal sets no explicit word \
limit but asks for concise writing (here word-like 10,682). Be concrete, terse, and evidence-grounded; do not invent \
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
national main 12; 2024 D_GE4 national main 27, FAT national main 14; within-country-year main pairs 11 (2014) and 12 \
(2024: AT, BG, DE, EL, ES, FI, HU, LT, PL, PT, RO, SK); 2024 FAT valid 29 countries (IE zero row; UK missing). \
Industry-level examples: in 2024 D_GE4 industries A (agriculture), F (construction) and R (arts/recreation) have n=28 \
countries because the Netherlands has national completeness 0.7340 but industry completeness 1.0000, 0.9352 and 1.0000; \
2024 FAT industry A has 16 countries (adds DK and LV; national FAT completeness 0.6563 and 0.7600, industry A \
completeness 1.0000, country FAT counts 32 and 25), industry O has 16 countries (adds CZ, DK and IT; O completeness \
1.0000, country FAT counts 70, 32 and 482), while LT in the national main sample has no valid O row. Key 2024 national \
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

V3 MANUSCRIPT METADATA: 242 lines, 41,828 bytes, 24,213 characters (22,098 non-space), word-like 10,682; Chinese \
abstract 298 word-like (265 Chinese characters, 33 tokens) <= 300; English abstract 441 words; title 25 Chinese \
characters <= 25; 6 keywords (first 安全工程); 16 references including 3 journal self-citations [13]-[15]; 3 main \
tables (Table 1 sample flow and completeness, Table 2 2024 industry D_GE4 body-part median shares, Table 3 2024 paired \
differences national and 11 reportable industries with † marking six non-count-sufficient industries E, I, M, N, O, P), \
3 main figures (completeness, 2024 industry composition heatmap, paired differences), supplementary Tables S1-S7 and \
Figure S1 (12 files, 414,594 bytes; S7 still reflects STROBE v2 and is to be synced to v3). Formula (1) for Share_m is \
a display fraction. Single author, School of Safety Engineering, China University of Mining and Technology (author \
identity kept in a separate author information page for anonymous review). Declarations: ethics not applicable (public \
aggregate statistics); data and code availability statement includes the public repository link \
https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-body-part-industry and the main analysis script \
scripts/build_injury_industry_stage2.py; competing interests none; funding none; AI-use disclosure; STROBE checklist in \
supplement (v3: 34 subitems, 33 Reported, 0 Partial, 1 N/A item 6b, non-N/A coverage 100%). Gate evidence for v3: \
number reconciliation script 637 checks 0 failures; writing_check passed (0 straight quotes, 0 em dashes, 0 semicolons, \
0 ellipses, no AI-tone words); gate_text FAIL 0 / WARN 0; writing-gate PASS (AI rate 52.0 low); paper_quality_gate \
PASS 100/100 (innovation 40/40, academic 30/30, quality 30/30; note this score uses the v1 Gate B record and this \
re-review is the remaining check); 4 figures generated at 600 dpi (PNG and TIF, 15 cm width) with independent \
verification 2028 assertions 0 failures; single-column Word layout, Gate A page-by-page render inspection and Gate C \
mechanical check are pending after this re-review (to be redone on v3).

PRIOR GATE B v2 REVIEW AND REVISION CLAIMS (verify these independently; do NOT assume they are fixed):
- v2 Gate B panel: DeepSeek = Major revision (before submission), Qwen = Minor revision, Kimi = Minor revision. \
v2 P0-3 (NOT CLEARED): industry-level sample country counts exceeded the national main sample — Table 1 reported 2024 \
D_GE4 national main 27 countries and FAT national main 14, while Table 2 industries A, F, R gave n=28 and section 3.1 \
said 17 industries had 27-28 countries and FAT industries A and O had 16 countries; v2 section 2.2 described only \
country-year completeness, making the apparent conflict unexplained. Claimed v3 fix: sections 2.1, 2.2, Table 1/2/3 \
notes and 3.1 now state that main-sample selection operates at the analysis-unit level (country x year x industry x \
severity), with national TOTAL rows used for national estimates and the specific industry row used for industry \
estimates, so industry-level analysis samples may differ from the national main sample; concrete examples are added \
(NL in A/F/R D_GE4; DK/LV in A FAT; CZ/DK/IT in O FAT; LT has no valid O row), all verified from the panel CSV.
- v2 P1-1: abstract and text counted BP5 leader as 14 and BP6 leader as 7, double-counting the tied industry D; \
claimed v3 fix: 13 industries BP5 sole leader, 7 BP6 sole leader, and D tied 33.33% for BP5 and BP6, with the two \
lists given in 3.2.
- v2 P1-2: introduction still wrote 2024 "30 countries, 21 industries"; claimed v3 fix: introduction now states the \
table covers 31 countries in 2014 and 30 reporting countries in 2024, and the paper reports national main samples of \
25/12 (2014) and 27/14 (2024).
- v2 P1-3: China relevance and statistical-system comparison shallow; claimed v3 fix: discussion rewrites transferable \
statistical practices as a three-point checklist, each citing existing Chinese references [13]-[15], with no new China \
data and an explicit statement that suggestions do not change the European estimates.
- v2 P1-4: small-sample inference and compositional constraint; claimed v3 fix: section 3.3 adds exact sign-test \
p=0.0005, 20,000-permutation p<0.001, 8-category multivariate sign-flip exact p=0.0005 (sum of squared mean \
differences 5,489.28, 4,096 sign patterns), n=12 small-sample caveat, and simplex/compositional constraint; q values \
are exploratory.
- v2 P1-5: ecological fallacy risk and 0.90 threshold rationale; claimed v3 fix: section 2.2 states 0.90 corresponds \
to unspecified-part residual <=10%, and limitations add ecological fallacy risk and small-sample/compositional \
boundaries.
- v2 P2-1: Table 3 note referred to 95% interval without an interval column; claimed v3 fix: Table 3 note points to \
section 3.3 and Figure 3 for 95% CI and Wilcoxon p, and states q is exploratory BH across 8 categories.
- v2 P2-2: data/code availability lacked the main analysis script; claimed v3 fix: the main analysis script path \
scripts/build_injury_industry_stage2.py is added to the data and code availability statement.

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
2. Verify EACH prior v2 P0 item independently: for P0-3 state CLEARED or NOT CLEARED with quoted evidence from v3 \
(do not assume the claimed fix was applied correctly). Also check whether the five v2 P1 items and two P2 items were \
adequately addressed.
3. List any remaining problems as P0 (must fix before submission; fatal to credibility or journal acceptance), P1 \
(should fix; material weakness), P2 (optional improvement), each item tight and concrete. If there is no P0, say so \
explicitly.
4. Check the manuscript against its own reported evidence: abstract numbers vs text vs Tables 1-3 (Chinese and \
English abstracts must agree with each other and with the text/tables); sample sizes and exclusion rules 2014 vs 2024 \
(including the analysis-unit definition and national vs industry sample discrepancies); wording of conclusions vs the \
reported statistics; denominator choice (sum_cls vs official TOTAL); zero-value country treatment; multiple testing; \
small-sample inference; compositional constraint (shares sum to 100%, paired differences sum to 0); representativeness \
given countries excluded from the main samples (e.g., DE, FR, IT, NL, SE, DK, NO and others) and countries with \
missing/zero data (UK, IE); whether cited evidence is used accurately; whether the Chinese journal fit is adequate; \
conciseness given word-like 10,682 and no explicit word limit.
5. Do NOT invent literature or numbers. Quote short Chinese phrases where useful.
6. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 \
concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1500 words. Required structure:
## Answers to four gate questions
## Prior P0 verification
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (Chinese submission manuscript v3, 安全与环境工程) ---
"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL reviewer (v3 re-review round). Your primary job is to \
attack the revised manuscript: try to refute its main claim, question the data and definitions, test whether the v2 \
P0-3 fix is real and complete (especially the analysis-unit sample definitions and the 27/14 national vs 28/16 \
industry apparent discrepancies), identify remaining fatal flaws and overclaims, and test whether it now deserves \
publication in 安全与环境工程. Be skeptical but fair; every objection must cite the manuscript text or numbers.\n\n""",
    "qwen": """ROLE ASSIGNMENT: You are the VERIFICATION reviewer (new vendor relative to the original v1 panel, first \
independent read of the v3 revision). Your primary job is to audit internal coherence: check Chinese and English \
abstract numbers against each other and against the text and Tables 1-3, sample counts and exclusion rules across \
2014 and 2024, the analysis-unit selection versus national main sample (27/14 vs industry 28/16), denominator and \
completeness arithmetic, wording of conclusions against the statistics, reference numbering and self-citations, and \
whether the STROBE/declaration requirements are met. Verify the prior v2 P0-3 and P1 items from the manuscript text \
itself. Report any mismatch you can verify from the text; do not invent numbers.\n\n""",
    "kimi": """ROLE ASSIGNMENT: You are an INDEPENDENT third-vendor reviewer. Give a fresh, balanced assessment of the \
v3 revised study's contribution, validity, and fit to 安全与环境工程, focusing on whether the main comparison \
(industry-level body-part composition and within-country-year fatal-minus-nonfatal paired difference) is a genuine, \
non-trivial addition over Eurostat published tables, whether the v2 P0-3 and P1 issues are truly resolved, and whether \
the study meets the journal's scope and quality expectations. Also check whether the expanded v3 text remains \
concise and internally consistent.\n\n""",
}


def build():
    ms = open(MS, encoding="utf-8").read()
    ms_bytes = open(MS, "rb").read()
    print("manuscript", len(ms), "chars", len(ms_bytes), "bytes",
          "sha256", hashlib.sha256(ms_bytes).hexdigest())
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + ms
        out = os.path.join(OUT_DIR, "gateB_zh_v3_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "prompt chars", len(prompt),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "->", out)


if __name__ == "__main__":
    build()
