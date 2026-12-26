# 门 C 机械检查记录 zh v2 — 《职业卫生与应急救援》中文投稿稿单栏 Word 排版成品

- 日期：2026-12-27
- 对象：`阶段3-Eurostat伤害部位行业/Manuscript_zh_v2_职业卫生与应急救援.md`（28,158 字节，228 行，17,286 字符，SHA-256 bd5653249c4a2d191faf3649f3adb7f6e6f9a01804b43d742aeb28f0047142ea）、`Manuscript_zh_v2_职业卫生与应急救援_投稿排版.docx`（1,237,666 字节，SHA-256 90ab842d40858e197519943c3e00e678b2506ebf11e981b75a9f39efc7d6d607）、`Manuscript_zh_v2_职业卫生与应急救援_投稿排版.pdf`（9 页，754,731 字节，SHA-256 5c104e4720547f1b21718a36b4246d45ab9940564ff492079aa8e55f2a0d7fce）与 `STROBE_checklist_zh_v2_职业卫生与应急救援.md`（19,630 字节，SHA-256 1b73bf559b6bd965870dd2f60e2289b27bc685b341d06253f7204e0d2fd26f0e）
- 工具：`~/.dsh/skills/submission-gate/scripts/gate_text.py` 与 `_src/round013_injury_industry/stage3/gateC_zh_v2_oher_extra.py`
- 结论：**PASS（gate_text 三件 FAIL 0 与 WARN 0，补充断言 22 项 0 失败）**

## 一、gate_text（T1/T2/T3/T5/T6）

| 文件 | 字数 | FAIL | WARN | 结论 |
|---|---|---|---|---|
| Manuscript_zh_v2_职业卫生与应急救援.md | 17,286 | 0 | 0 | 可交付（WARN 需人工判） |
| Manuscript_zh_v2_职业卫生与应急救援_投稿排版.docx | 14,421 | 0 | 0 | 可交付（WARN 需人工判） |
| STROBE_checklist_zh_v2_职业卫生与应急救援.md | 11,055 | 0 | 0 | 可交付（WARN 需人工判） |

- 三件均无整段正文被包进表格，无悬空引用或漏引，摘要数字在正文均可找到原文，无缺图，无未完成标记残留。
- T4 仅列种子与样本量口径清单供人眼核对，含 bootstrap 2,000 次与种子 20261226、2024 年主配对 12 对与 2014 年 11 对、行业层 FAT 计数充足与探索性两档。
- 日志 `gate_text_gateC_zh_v2_oher_md.txt`、`gate_text_gateC_zh_v2_oher_docx.txt` 与 `gate_text_gateC_zh_v2_oher_strobe.txt` 在 `_src/round013_injury_industry/stage3/`。

## 二、PDF 文本层与 DOCX 结构（gateC_zh_v2_oher_extra.py）

结果文件 `_src/round013_injury_industry/stage3/gateC_zh_v2_oher_extra_result.json`，22 项断言 0 失败：

| 项目 | 结果 |
|---|---|
| 页数 | 9 页，与排版核验一致 |
| 每页去空白文本字符 | 2,685 / 1,563 / 766 / 969 / 1,174 / 1,530 / 1,269 / 2,124 / 2,891，每页非空 |
| 内嵌图所在页 | 第 4、5、7 页各 1 张，其余页 0 张 |
| 页脚页码 | 1 至 9 连续 |
| Markdown 与 LaTeX 残留 | `**`、`##`、竖线表、`---`、`$`、`\frac`、`\times`、`# ` 全部 0 处 |
| 未完成与草稿类标记 | 全部 0 处 |
| 匿名禁词 15 项 | PDF 0 处，DOCX 0 处 |
| 参考文献标记 | [1] 至 [15] 齐全 |
| 本刊自引 | 本刊中文名 3 处，英文名 3 处，对应 [12][13][14] |
| PDF 关键结构锚点 | 中英文题名与摘要四要素、14 个正文标题、3 组中英文表题、3 条图注与 3 个源数据文件名、式号 (1) 全部命中 |
| DOCX 结构 | 3 个表对象行数 12、22、13，3 张内嵌图，1 节单栏 A4，OMML 节点 2 个 |
| 表1 关键格 | 有TOTAL数据的国家数 31 对 30（英国缺失），同国同年主配对数 11 对 12，逐格一致 |
| 表2 关键格 | C 制造 BP5 53.38 与 BP6 25.47，与源稿一致 |
| 表3 关键格 | TOTAL 全国层 n 12 与 BP7 50.62，与源稿一致 |

## 三、数字对账

- 口径：对源稿全文、PDF 文本层（去每页独立页码行并把 DOI 与页码范围连字符换行接回）与 DOCX 段落加表格文本分别抽取数字 token，% 后缀归一后比对。
- 源稿数字 token 在 PDF 全部命中，缺失 0 项，在 DOCX 全部命中，缺失 0 项。
- PDF 无源稿外数字，0 项（页码除外），DOCX 无源稿外数字，0 项。
- 式(1) OMML 在 PDF 文本层可读出 Share 与 (1)，DOCX 含 m:oMath 节点与 100。

## 四、未改范围

未改 `Manuscript_zh_v2_职业卫生与应急救援.md`（SHA-256 bd565324…f0047142ea 未变）、`STROBE_checklist_zh_v2_职业卫生与应急救援.md`、`数字对账_zh_v2_职业卫生与应急救援.md`、`对抗自审_zh_v2_职业卫生与应急救援.md`、`figures/` 图件与源数据、阶段 1 与阶段 2 任何文件、创新性评估、目标刊推荐、本刊自引文件、公开仓库、在投稿件、投稿台账与投稿锁，未投稿，未推飞书。

## 五、下一步

完成双作者作者信息页与投稿附件办理，同步公开仓库 v2 排版件，复核在投锁并办理单位推荐信盖章与版面费确认，随后按投稿系统提交，拿到稿号后上锁记账并推飞书一次。
