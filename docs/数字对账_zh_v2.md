# 数字对账 · 中文投稿稿 v2（round-013 候选 3 · Eurostat ESAW 行业 × 伤害部位 hsw_n2_06）

- 对账日期：2026-12-26
- 对账对象：`Manuscript_zh_v2_安全与环境工程.md`（242 行，22,305 字符，非空白 20,283 字符，37,950 字节，9,582 word-like，题名 25 个汉字，中文摘要 296 word-like 含汉字 264 个与 token 32，英文摘要 361 实词，SHA-256 `126a80d6afb487512e8bd0c9a562c6ee7a8026fc2495828456b5ca1bd6d1ae19`）。
- 对照来源：`阶段2-Eurostat伤害部位行业/results_stage2.json`、`injury_industry_panel.csv`（15,004 行）、`阶段3-Eurostat伤害部位行业/figures/figure_sources.json`。
- 对账脚本：`_src/round013_injury_industry/stage3/check_numbers_zh_v2.py`，586 项检查 0 失败 PASS，结果 `check_numbers_zh_v2_result.json`。
- 规格测量脚本：`_src/round013_injury_industry/stage3/measure_manuscript_zh_v2.py`，输出 `measure_manuscript_zh_v2_output.txt`。
- 修订构建脚本：`_src/round013_injury_industry/stage3/build_manuscript_zh_v2.py`，21 组替换逐条恰 1 次命中，检查 `build_manuscript_zh_v2_check.json`。

## 一、v2 相对 v1 的数值与文本变动

1. 题名由 22 个汉字改为 25 个汉字：`欧洲主样本国家职业事故行业伤害部位构成与严重度梯度`，删去不带样本限定的旧题名，保留在 25 字上限内。
2. 中文摘要 300 word-like 改为 296 word-like（汉字 264、token 32），补横断面分析设计术语与探索性 BH q 限定，写明 2024 年非致死主样本 27 国、致死主样本 14 国与同国同年 12 对，不再以 30 国概括主分析。英文摘要 320 词改为 361 词，Methods 首句改为 In a cross-sectional descriptive design，样本口径收窄为 main-sample European countries，q 值标注 exploratory 并写明构成约束。
3. 摘要全部 12 个长度不少于 3 的数字 token 在正文命中，无缺失，与 v1 数字对账一致。
4. 表1 12 行样本流、表2 21 行构成（六列中位份额与首位类别）与表3 12 行配对差逐格与阶段 2 结果 JSON 一致，未改任何数值。表2 注新增 BP2 与 OTH 在 21 个行业中的中位份额范围，经结果 JSON 复算为 0.00% 至 2.15% 与 0.00% 至 0.27%，均未居各行业首位。表3 的 E、I、M、N、O、P 六行加 † 标记，注文改为六行业行业 FAT 中位计数 1 至 4 起、未达计数充足标准，与 3.3 节及 3.2 节其余 15 个有 FAT 数据行业的口径一致。
5. 正文 3.1 至 3.4 的份额、区间、p 值、q 值与敏感性数值未改。3.3 节非计数充足行业由误写的 I、M、N、O、P 五行业改为 E、I、M、N、O、P 六行业，数值范围 1 至 4 起与表3 逐行复算一致。
6. 2.1 节新增分析单元为国家×年份×行业×严重度的事故计数汇总，并保留全国层 TOTAL 与行业层 NACE 一级大类分别报告。2.2 节补 FAT 国家层门槛 20 起的口径理由。讨论新增中国事故统计口径与 ESAW 伤害部位编码的对照、主样本选择理由及其外推边界。数据与代码可用性写入公开仓库链接。

## 二、对账结论

- 稿件规格、题名、中英文摘要、关键词 6 个、参考文献 16 条顺序编码制与首现顺序 1 至 16、3 条《安全与环境工程》本刊自引、声明 6 项与补充材料列表全部通过。
- 稿件数字与阶段 2 结果 JSON 及面板 CSV 的独立重算一致，包括样本流、21 个行业中位份额与首位、配对差中位数、完整度门槛与 FAT 计数门槛敏感性、TOTAL 分母、EU27_2020 参照、旗标国纳入与合并大类。
- 面板 CSV 独立重算 2024 年主配对 12 国与全国层 8 类配对差、2024 年 21 个行业首位结构 14 个 BP5 与 7 个 BP6 全部复现。
- 未改 `Manuscript_zh_v1_安全与环境工程.md`、作者信息页 v1、创新性评估、目标刊推荐、本刊自引核验、figures 图件与源数据、阶段 1 与阶段 2 任何文件、其他候选稿件、公开仓库、在投稿件、投稿台账与投稿锁。
