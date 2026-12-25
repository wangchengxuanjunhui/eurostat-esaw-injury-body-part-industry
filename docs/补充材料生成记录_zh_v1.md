# 补充材料生成记录 · round-013 候选 3 中文投稿稿 v2（拟投《安全与环境工程》）

> 2026-12-26 ｜ 目录：`阶段3-Eurostat伤害部位行业/补充材料/` ｜ 生成脚本：`_src/round013_injury_industry/stage3/build_supplementary_zh_v1.py` ｜ 独立校验脚本：`_src/round013_injury_industry/stage3/verify_supplementary_zh_v1.py` ｜ 数据来源：阶段2 `results_stage2.json` 与 `injury_industry_panel.csv`

## 1. 生成清单

本目录共 12 个文件，对应 `Manuscript_zh_v2_安全与环境工程.md` 补充材料列表 8 项。

| 编号 | 文件 | 字节 | SHA-256 |
|---|---|---:|---|
| 补充表S1 | `补充表S1_样本流_国家名单与各国完整度_2014_2024.md` | 17,351 | 5a8a06b8fb81ff0e3af61ef0b8e1e4b7ab064f0c66eb77d46f2abcb262b1fca8 |
| 补充表S2 | `补充表S2_2024年21个行业样本覆盖与FAT计数中位.md` | 4,300 | 82ab5c44a22e103042bd7566248650b248eb29648f6b936f7bb40680a2f84420 |
| 补充表S3 | `补充表S3_2014年与2024年全国层及计数充足行业FAT构成.md` | 3,858 | 6e29fdbefe551d5e05b5fa862d264d4c88d158b8791e3fb30bbe6312384f7952 |
| 补充表S4 | `补充表S4_全部行业配对差与2014年对照.md` | 35,934 | 6a68f820e5ab10b6fbb0de36500d559fd15771052a7a8d5660c3b1ff3297b61b |
| 补充表S5 | `补充表S5_敏感性_完整度门槛_FAT计数门槛_分母_EU27_旗标国_合并大类.md` | 34,552 | e53beca750ee0e26d101f2e3288bae7f3590f5b4f4628b2b4900fa0e061035f2 |
| 补充表S6 | `补充表S6_年度描述序列与旗标_2014_2024.md` | 4,090 | 3383d323391f6443ee3773c64ffcb5b15b4aae0bec98acd81a3b39ef9d41668e |
| 补充表S7 | `补充表S7_STROBE报告清单.md` | 23,703 | 36f7ecbe1b750fe3dd6c9d919c725386b9d5449266891ee098355da13f86b7a4 |
| 补充图S1 | `补充图S1_完整度与FAT计数门槛敏感性.png` | 285,113 | 61202533649fd662e8da7a0f0206b57312946a39be29b87f01aeeb4433216d8f |
| 补充图S1 | `补充图S1_完整度与FAT计数门槛敏感性.tif` | 29,469,774 | ecb92376e72cdf66eee39e853f1c53cb43cd7f055ff19068d15ebb4653b3d775 |
| 补充图S1源数据 | `补充图S1_source.csv` | 1,438 | a59267d2ab35081d9f55463e86b8343081d32792ff14f4c0036bc347a51d0759 |
| 图注 | `补充图注.md` | 1,091 | a660491fea9283b4110254a75d58f0b33391efa299779191f1c52440b3848e0e |
| 清单 | `补充材料清单.md` | 3,164 | f2fca31e899769336b917f563c51edb14485dffd489614cc7903777acb7f7f90 |

## 2. 内容口径

- 补充表S1：S1A 为 2014 与 2024 年全国层 TOTAL 样本流共 4 行，含网格国家数、有TOTAL数据国家数、零值上报、valid、原表缺失、带旗标、完整度中位与最小与最大、四档门槛国家数与主样本国家数。S1B 为两年两严重度的完整度不低于0.90筛选名单、主样本名单、零值上报名单、原表缺失名单、全表带旗标名单与同国同年主配对名单。S1C 为 31 国×2 年×2 严重度共 124 行完整度明细，含 TOTAL、sum_cls、完整度、valid、零值上报、主样本、国家层FAT总数与状态说明。2024年英国原表缺失，2024年FAT爱尔兰为全零值行。
- 补充表S2：2024年21个行业与全国层的样本覆盖共 22 行，含 D_GE4 与 FAT 主样本国家数、FAT计数中位与四分位与最小与最大、FAT计数不低于10与20与50国家数、同国同年主配对数与行业类别。A、C、F、G、H 五行业为计数充足行业，E、I、M、N、O、P 六行业为 FAT 计数未达标（探索性参考），B、D、J、K、L、Q、R、S、T、U 十行业配对数不足10。
- 补充表S3：S3A 与 S3B 为 2024 与 2014 年全国层与 A、C、F、G、H 五行业 FAT 构成共 12 行，含 n、FAT中位计数、8 类伤害部位中位份额与首位类别。S3C 为全国层 TOTAL 的 FAT 中位份额与四分位及 2014 至 2024 年差值共 8 行。2024年五行业 BP7 中位 48.32% 至 65.52%，BP1 中位 15.38% 至 25.71%，BP5 与 BP6 中位均为 0.00%。2014年五行业 FAT 中位计数为 8 至 30 起。
- 补充表S4：S4A 与 S4B 为 2024 与 2014 年全部 22 个 NACE×8 类伤害部位共 352 行配对差，含 n对、中位差、Q1与Q3、正负零计数、Wilcoxon p 与 BH q。S4C 为全国层主配对、完整度不低于0.90配对与全部valid配对三种口径对照共 6 行。S4D 为全国层主配对符号检验与置换检验共 8 行。2024年主配对 12 国，2014年主配对 11 国。2024年主配对数不低于10的行业为 A、C、E、F、G、H、I、M、N、O、P，2014年为 A、B、C、F、G、I、M、N、O、Q、S。
- 补充表S5：S5A 为 2024 年完整度门槛敏感性，含 D_GE4 与 FAT 全国层汇总各 5 行、门槛国家名单 10 行与关键行业逐门槛中位 60 行。S5B 为 2024 年 FAT 计数门槛 0、10、20、30、50 起的全国层汇总 5 行、国家与配对名单 5 行与关键行业 30 行。S5C 为分母口径敏感性，含全国层 8 类对照与 12 域最大绝对差 2.27 个百分点。S5D 为 EU27_2020 官方汇总参照，含全国层 4 行与 22 行业共 88 行。S5E 为 2014 年旗标国纳入敏感性 24 行。S5F 为行业 FAT 计数门槛与按计数不低于10起筛选，含 22 行概况与 18 行关键行业中位。S5G 为合并大类 8 行。
- 补充表S6：S6A 为 2014 至 2024 年年度样本数与旗标共 11 行，S6B 为年度全表旗标汇总与带旗标国家名单共 11 行，S6C 与 S6D 为 D_GE4 与 FAT 的 8 类年度中位份额各 8 行。2014 至 2024 年全表旗标格数合计 15,958 格，均为 b 型。
- 补充表S7：为 `STROBE_checklist_zh_v2.md` 的逐字节副本，SHA-256 与原件一致，未改动内容。
- 补充图S1：由 `figures/FigureS1_sensitivity.png` 与 `.tif` 逐字节归档，PNG 与 TIF 均为 600 dpi，源数据 `补充图S1_source.csv` 与 `figures/FigureS1_source.csv` 逐字节一致。补充图注为中英文对照。

## 3. 校验与门禁

- 生成脚本内置断言 1554 项，0 失败，输出 `build_supplementary_zh_v1_check.json`。
- 独立校验脚本 `verify_supplementary_zh_v1.py` 重读 12 个生成文件并解析全部表格与阶段2 JSON 逐项比对，377 项 0 失败，输出 `verify_supplementary_zh_v1.json`。校验覆盖 S1 样本流与 124 行明细与主样本计数、S2 全部 22 行覆盖与类别计数、S3 全部 12 行中位份额、S4 352 行配对差与口径对照、S5 全部小节与关键数值、S6 年度序列与总旗标数、S7 与图件副本哈希、标点与草稿标记与清单文件名。
- writing_check：8 份 Markdown 全部通过，引号 0、破折号 0、分号 0、省略号 0、AI 腔词无，日志 `writing_check_supp_zh_v1_s1.txt` 至 `writing_check_supp_zh_v1_manifest.txt`。
- gate_text：8 份 Markdown 全部可交付，FAIL 0 与 WARN 0，日志 `gate_text_supp_zh_v1_s1.txt` 至 `gate_text_supp_zh_v1_manifest.txt`。
- writing-gate：8 份 Markdown 全部 PASS，AI 率 39.6 至 57.1 low，防御性命中 0，AI 腔命中 0，日志 `writing_gate_supp_zh_v1_s1.txt` 至 `writing_gate_supp_zh_v1_manifest.txt`。

## 4. 影响范围与下一步

生成与校验未改 `Manuscript_zh_v2_安全与环境工程.md`（SHA-256 126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19 未变）、`Manuscript_zh_v1_安全与环境工程.md`（e8ca6674d3418fe91f3d380d9b4883100c34154cc00ec916c8dec60e4e3a739b 未变）、`STROBE_checklist_zh_v2.md`、`STROBE_checklist_zh_v1.md`、`figures/` 目录、创新性评估、目标刊推荐、本刊自引文件、数字对账与阶段2任何文件、阶段1与阶段2原数据与原结果、公开仓库、在投稿件、投稿台账与投稿锁，未投稿，未推飞书。

下一步：向公开仓库同步 v2 稿件、STROBE、补充材料、图件、数据与脚本并回读验证，随后门 B 至少 2 家厂商（含 1 家与初评不同厂商）复评确认 P0 清零，按 v2 重排单栏 Word 投稿 DOCX 与 PDF，重做门 A 逐页目检与门 C 机械检查。
