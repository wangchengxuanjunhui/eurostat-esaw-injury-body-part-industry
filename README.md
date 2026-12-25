# eurostat-esaw-injury-body-part-industry

Industry-by-body-part composition and fatal versus non-fatal severity gradient of European occupational accidents, based on the Eurostat ESAW table hsw_n2_06 (DOI: 10.2908/HSW_N2_06). Main analysis year 2024, with 2014 as a secondary comparison.

- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China (ORCID 0009-0002-9609-2968).
- Target journal: Safety and Environmental Engineering (安全与环境工程).
- Status: submission package v2 complete. Quality gates: paper_quality_gate 100/100; gate B three-vendor adversarial review v1 completed, P0 issues addressed in v2; re-review and Word/PDF layout pending.

## Repository contents

| Path | Content |
|---|---|
| `manuscript/` | Chinese submission manuscript v2 in Markdown (anonymized for double-blind review) and STROBE checklist v2 |
| `supplementary/` | Supplementary tables S1 to S7 (sample flow and country coverage, 2024 industry coverage and FAT medians, national and counted industries FAT composition, all-industry paired differences, sensitivity analyses, annual series and flags, STROBE checklist), Supplementary Figure S1 (PNG, 600 dpi), source CSV, bilingual caption and manifest |
| `figures/` | Main figures 1 to 3 and Supplementary Figure S1 (PNG, 600 dpi) with source CSVs and `figure_sources.json` |
| `data/` | Derived aggregate tables from the public ESAW table: country-year panel, composition, paired difference and change tables, `results_stage2.json`, analysis plan, data dictionary and results summary, plus Stage 1 coverage tables |
| `scripts/` | Stage 1 data fetch and check, Stage 2 build and verification scripts, figure scripts, manuscript and number traceability scripts, STROBE and supplementary build and verification scripts, gate B prompt builder and vendor runner, self-citation DOI check |
| `docs/` | Innovation assessment, journal selection and scope alignment, journal self-citation verification, number traceability record, adversarial review record, revision records, figure record, supplementary record, author information page, quality gate report |

Print-ready 600 dpi TIFF copies of the figures and of Supplementary Figure S1 are kept in the submission package and omitted here to keep the repository small. The PNG files carry the same 600 dpi content.

## Data source

Eurostat table hsw_n2_06 (accidents at work by sex, age, severity, economic activity and body part injured), DOI: 10.2908/HSW_N2_06. The downloaded JSON files are not redistributed here. All files under `data/` are derived aggregate tables and results computed from the public table. No individual-level or micro data are included.

## Key data rules

- Category shares use the sum of the eight body-part categories (BP1 to BP7 plus OTH) as denominator (`sum_cls`). The official TOTAL column is used as a sensitivity comparison.
- A country-year enters the main sample when completeness (`sum_cls / TOTAL`) is at least 0.90 and the row carries no status flag; the 2024 cross-section has 30 countries with data and the United Kingdom is absent. Fatal accidents (FAT) additionally require a national total of at least 20 cases.
- Within-country-year paired differences (FAT minus D_GE4 shares) use a country bootstrap of 2,000 resamples, Wilcoxon signed-rank tests, count of positive pairs and Benjamini-Hochberg correction across the eight body-part categories.
- Industry-level FAT results are reported only for industries with adequate FAT counts; industries with fewer counts are shown as exploratory reference only.

## Reproducibility note

The scripts were run in the author's local pipeline. They use absolute paths rooted at the local project directory and read inputs from the Stage 1 and Stage 2 directories; corresponding files are collected here under `data/`, `figures/` and `manuscript/`. The reported tables, figures and numbers match `data/results_stage2.json` and `data/injury_industry_panel.csv`, as documented in `docs/数字对账_zh_v2.md`.
