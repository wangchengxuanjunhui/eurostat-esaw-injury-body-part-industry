# eurostat-esaw-injury-body-part-industry

Industry-by-body-part composition and fatal versus non-fatal severity gradient of European occupational accidents, based on the Eurostat ESAW table hsw_n2_06 (DOI: 10.2908/HSW_N2_06). Main analysis year 2024, with 2014 as a secondary comparison.

- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China (ORCID 0009-0002-9609-2968).
- Target journal: Safety and Environmental Engineering (安全与环境工程).
- Status: submission package v5 complete. Quality gates: paper_quality_gate 100/100; gate B three-vendor adversarial reviews v1 to v4 addressed through v5; v5 re-review by three vendors (DeepSeek, Qwen2.5-72B, Kimi-K2.6) found no P0 issues; single-column Word/PDF submission layout (12 pages, anonymized), gate A page-by-page review PASS, gate C mechanical check FAIL 0 / WARN 0.

## Repository contents

| Path | Content |
|---|---|
| `manuscript/` | Chinese submission manuscript v5 in Markdown (anonymized for double-blind review), its single-column Word/PDF submission layout (12 pages, anonymized), and STROBE checklist v5 |
| `supplementary/` | Supplementary tables S1 to S7 (sample flow and country coverage, 2024 industry coverage and FAT medians, national and counted industries FAT composition, all-industry paired differences, sensitivity analyses, annual series and flags, STROBE checklist v5), Supplementary Figure S1 (PNG, 600 dpi), source CSV, bilingual caption and manifest |
| `figures/` | Main figures 1 to 3 and Supplementary Figure S1 (PNG, 600 dpi) with source CSVs and `figure_sources.json` |
| `data/` | Derived aggregate tables from the public ESAW table: country-year panel, composition, paired difference and change tables, `results_stage2.json`, analysis plan, data dictionary and results summary, plus Stage 1 coverage tables |
| `scripts/` | Stage 1 data fetch and check, Stage 2 build and verification scripts, figure scripts, manuscript build and number traceability scripts for versions 1 to 5, STROBE and supplementary build and verification scripts, gate B prompt builders and vendor runner, self-citation DOI check, single-column Word layout and PDF conversion, layout verification and measurement, gate C extra checks |
| `docs/` | Innovation assessment, journal selection and scope alignment, journal self-citation verification, number traceability record v5, adversarial review records v1 to v5, revision records v1 to v5, single-column layout verification record, gate A page-by-page records, gate C mechanical check records with JSON outputs, figure record, supplementary record, compositional constraint multivariate test, author information page, quality gate report |

Print-ready 600 dpi TIFF copies of the figures and of Supplementary Figure S1 are kept in the submission package and omitted here to keep the repository small. The PNG files carry the same 600 dpi content.

## Data source

Eurostat table hsw_n2_06 (accidents at work by sex, age, severity, economic activity and body part injured), DOI: 10.2908/HSW_N2_06. The downloaded JSON files are not redistributed here. All files under `data/` are derived aggregate tables and results computed from the public table. No individual-level or micro data are included.

## Key data rules

- Category shares use the sum of the eight body-part categories (BP1 to BP7 plus OTH) as denominator (`sum_cls`). The official TOTAL column is used as a sensitivity comparison.
- The main-sample filter is applied per analysis unit (country x year x industry x severity): a unit enters when completeness (`sum_cls / TOTAL`) is at least 0.90 and the row carries no status flag. The national-level main sample uses the TOTAL row; the industry-level analysis sample of an industry may therefore differ from the national-level main sample. In 2024 there are 30 countries with data and the United Kingdom is absent. Fatal accidents (FAT) additionally require a national total of at least 20 cases.
- Within-country-year paired differences (FAT minus D_GE4 shares) use a country bootstrap of 2,000 resamples, Wilcoxon signed-rank tests, count of positive pairs and Benjamini-Hochberg correction across the eight body-part categories.
- Industry-level FAT results are reported only for industries with adequate FAT counts; industries with fewer counts are shown as exploratory reference only.

## Reproducibility note

The scripts were run in the author's local pipeline. They use absolute paths rooted at the local project directory and read inputs from the Stage 1 and Stage 2 directories; corresponding files are collected here under `data/`, `figures/` and `manuscript/`. The reported tables, figures and numbers match `data/results_stage2.json` and `data/injury_industry_panel.csv`, as documented in `docs/数字对账_zh_v5.md`.
