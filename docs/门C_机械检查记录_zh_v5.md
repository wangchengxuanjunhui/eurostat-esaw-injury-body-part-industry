# 门 C 机械检查记录 zh v5 — 《安全与环境工程》中文投稿稿单栏 Word 排版成品

- 日期：2026-12-26
- 对象：`阶段3-Eurostat伤害部位行业/Manuscript_zh_v5_安全与环境工程.md`（42,390 字节，242 行，24,211 字符，非空白 22,144 字符，SHA-256 062bd855d07f6b09e258c85d9b644a292c124d33f0dd7744c41e20e928bfa495）、`Manuscript_zh_v5_安全与环境工程_投稿排版.docx`（1,242,552 字节，SHA-256 2eb1093e72cd50ba670940dfcb138b51cbf14f09316445f19f298610fd4c0361）、`Manuscript_zh_v5_安全与环境工程_投稿排版.pdf`（12 页，807,310 字节，SHA-256 b8aeb087ca0fad330101ad843d20a9508c17e0435ecbb859424e327e86c4d372）与 `STROBE_checklist_zh_v5.md`（32,100 字节，SHA-256 06349b091ba41099f78e23e9d872b14500789e09e7d5d41590fb6869d9eb7e72）
- 工具：`~/.dsh/skills/submission-gate/scripts/gate_text.py` 与 `_src/round013_injury_industry/stage3/gateC_zh_v5_extra.py`（PDF 文本层、DOCX 结构、匿名禁词、数字 token 对账）
- 结论：**PASS（gate_text FAIL 0 / WARN 0，三项均 0，PDF 文本层检查 17 项全部通过、0 失败，源稿与 PDF 与 DOCX 数字 token 双向无缺失）**

## 一、gate_text（T1/T2/T3/T5/T6）

| 文件 | 字数 | FAIL | WARN | 结论 |
|---|---|---|---|---|
| Manuscript_zh_v5_安全与环境工程.md | 24,211 | 0 | 0 | 可交付（WARN 需人工判） |
| Manuscript_zh_v5_安全与环境工程_投稿排版.docx | 21,329 | 0 | 0 | 可交付（WARN 需人工判） |
| STROBE_checklist_zh_v5.md | 16,905 | 0 | 0 | 可交付（WARN 需人工判） |

- 三项均无整段正文被包进表格，无悬空引用或漏引，摘要数字在正文均可找到原文，无缺图，无未完成标记残留，T4 仅列种子与样本量口径清单供人眼核对（bootstrap 种子 20261226、2,000 次重采样、2024 年主配对 12 国、2014 年 11 国、行业 FAT 中位计数充足与不足两档）。
- 日志 `gate_text_gateC_zh_v5_md.txt`、`gate_text_gateC_zh_v5_docx.txt`、`gate_text_gateC_zh_v5_strobe.txt` 在 `_src/round013_injury_industry/stage3/`。

## 二、PDF 文本层与版式残留（gateC_zh_v5_extra.py）

结果文件 `_src/round013_injury_industry/stage3/gateC_zh_v5_extra_result.json`，stdout `gateC_zh_v5_extra_stdout.txt`，17 项断言 0 失败：

| 项目 | 结果 |
|---|---|
| 页数 | 12 页，与排版核验一致 |
| 每页去空白文本字符 | 3,443 / 1,725 / 1,848 / 2,034 / 2,331 / 2,292 / 2,007 / 1,845 / 3,090 / 251 / 226 / 492，每页均非空 |
| 内嵌图所在页 | 第 10、11、12 页各 1 张，其余 9 页 0 张 |
| 页脚页码 | 1 至 12 连续，每页独立页码行 |
| Markdown 与 LaTeX 残留（`**`、`##`、竖线表、`---`、`$`、`\frac`、`\times`、`# `） | 全部 0 处 |
| 未完成与草稿类标记（英文未完成类词、中文待办类词、问号串、v0. 与 v1. 与 v2. 前缀、草稿类词） | 全部 0 处 |
| 匿名禁词 13 项（王呈瑄、WANG Chengxuan、中国矿业大学、cumt.edu.cn、16263597、15905213607、0009-0002-9609-2968、github.com、wangchengxuanjunhui、作者简介、通信作者、收稿日期、通信地址） | PDF 0 处，DOCX 0 处 |
| 参考文献标记 | [1] 至 [16] 全部存在 |
| 本刊名 | 安全与环境工程 3 处，Safety and Environmental Engineering 3 处 |
| DOCX 结构 | 3 个表对象行数 12、22、13（对应表 1 样本流、表 2 21 行业中位份额、表 3 配对差），3 张内嵌图，1 节单栏，A4 21.0 × 29.7 cm，非空段落 97 个 |

## 三、数字对账（源稿全文对 PDF 文本层与 DOCX 全文）

- 口径：对源稿全文、PDF 文本层（去每页独立页码行并把 DOI 与页码范围连字符换行接回）与 DOCX 段落加表格文本分别抽取数字 token，% 后缀归一后比对集合。
- 源稿数字 token 在 PDF 全部命中，缺失 0 项，在 DOCX 全部命中，缺失 0 项。
- PDF 无源稿外数字，0 项（页码已除外），DOCX 无源稿外数字，0 项。
- 式(1) 的 OMML 真分式在 PDF 文本层提取为 Share_m = N_m / ∑_{k=1}^{8} N_k × 100% 与式号 (1)，与源稿 LaTeX 公式一致，DOCX document.xml 含 m:oMath 节点与 100。

## 四、v5 修订点在成品的抽查

- 中文摘要写 2024 年非致死全国层主样本 27 国、21 个行业中 13 个以上肢单独居首、7 个以下肢单独居首、1 个上下肢并列居首，非致死跨年变化经 BH 校正的为下肢 1.47 与颈部 −0.20 个百分点，全文摘要与正文一致。
- 2.4 节写 2024 年 D_GE4 完整度低于 0.90 的瑞士 4.9%、荷兰 73.4% 与挪威 16.9%，未指明部位残差占比 95.1%、26.6% 与 83.1%，仅瑞士与挪威占多数，荷兰不占多数。
- 表 3 注写行业列选 BP7、BP5、BP1 与 BP4 四类，其余 BP6、BP3、BP2 与 OTH 见补充表 S4。
- 讨论三点建议逐条对应 [13][14][15]，篇末无重复生态学免责句，全文 10,923 word-like。

## 五、与前版门 C 的差异

- v5 排版成品为候选 3 首次门 C 检查，前版 v1 至 v4 未生成单栏 Word 排版成品，无前版门 C 可对照。
- 与前轮排版核验记录 `中文投稿稿_v5_排版核验记录.md` 一致：135 项排版断言 0 失败，本记录 17 项 PDF 与 DOCX 补充断言 0 失败，gate_text 三项 FAIL 0 / WARN 0。

## 六、未改范围

未改 `Manuscript_zh_v5_安全与环境工程.md`（SHA-256 062bd855…bfa495 未变）、`Manuscript_zh_v5_安全与环境工程_投稿排版.docx` 与 `.pdf`、`Manuscript_zh_v1` 至 `Manuscript_zh_v4`、`STROBE_checklist_zh_v5.md`、`数字对账_zh_v5.md`、补充材料、`figures/` 图件与源数据、阶段 1 与阶段 2 任何文件、创新性评估、目标刊推荐、本刊自引文件、公开仓库、在投稿件、投稿台账与投稿锁，未投稿，未推飞书。

## 七、下一步

同步公开仓库 v5 排版件与门 A 与门 C 记录并回读验证，向编辑部邮箱确认 .cdr 替代与版面费，复核在投锁并按 `PENDING.md` 2026-12-26 条目办理投稿，成功拿到稿号后按手册向作者推飞书一次。
