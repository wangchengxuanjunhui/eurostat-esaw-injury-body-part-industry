> 中文投稿稿 v5（《安全与环境工程》，匿名审稿正文版，作者信息见单独作者信息页）

# 欧洲主样本国家职业事故行业伤害部位构成与严重度梯度

**中图分类号：** X928　　**文献标志码：** A

## 摘要

【目的】描述欧洲主样本国家职业事故伤害部位构成与严重度梯度。【方法】横断面分析Eurostat表hsw_n2_06，以8类部位合计为分母，按分析单元完整度不低于0.90与国家层致死总数不少于20起筛选主样本，比较2024年行业构成及同国同年配对差，2014年对照。【结果】2024年非致死全国层主样本27国，21个行业中13个以上肢单独居首、7个以下肢单独居首，1个上下肢并列居首，上肢份额从娱乐文化业27.89%到制造业53.38%。致死主样本14国，同国同年12对中全身与多处50.62个百分点（12对全正，小样本）、上肢−40.14、头部16.02与躯干内脏8.68（探索性BH q=0.0040），2014年11对同向。非致死跨年变化经BH校正的为下肢1.47与颈部−0.20个百分点，行业致死计数仅5行业充足。【结论】主样本内行业解剖谱与严重度梯度明显，致死端偏全身多处与头部，非致死端偏上下肢，不作趋势推断与外推。

**关键词：** 安全工程，职业事故，伤害部位，行业剖面，严重度梯度，欧洲工作事故统计

## Abstract

**Purpose:** Industry-specific body-part distributions describe the anatomical profile of recorded occupational accidents and its contrast between fatal and non-fatal outcomes. This study compares industry-specific profiles and the fatal versus non-fatal severity gradient in main-sample European countries in 2024, with 2014 as an exploratory comparison. **Methods:** In a cross-sectional descriptive design, Eurostat ESAW table hsw_n2_06 (DOI: 10.2908/HSW_N2_06) was analysed for 21 NACE Rev. 2 sections. Main-sample selection operated at the analysis-unit level (country × year × industry × severity), with completeness evaluated on the TOTAL row for national estimates and on the specific industry row for industry estimates. Shares used the sum of the eight body-part categories as denominator. Non-fatal units required completeness of at least 0.90 and no country-year flag, and fatal units also required at least 20 fatal cases at the country level, so industry-level analysis samples need not equal the national main sample. Within-country-year paired differences were summarized by medians, country bootstrap 95% intervals (2,000 resamples), Wilcoxon signed-rank tests and Benjamini-Hochberg correction across the eight categories, with exact sign, permutation and multivariate sign-flip tests as sensitivity checks. Because shares sum to 100% and categories are not independent, q values are interpreted exploratorily. **Results:** In 2024 the national non-fatal main sample included 27 countries. In 13 of 21 sections the upper limbs were the sole leading category, in 7 the lower limbs, and in 1 (electricity and gas supply) the two tied, with upper-limb median shares from 27.89% to 53.38%. The national fatal main sample included 14 countries. In the 12 paired countries in 2024 (a small sample), the median fatal minus non-fatal difference was 50.62 percentage points for whole body and multiple sites (12 of 12 positive, exploratory q = 0.0040), −40.14 for upper limbs, 16.02 for head and 8.68 for trunk and viscera (all exploratory q = 0.0040). Exact sign and permutation tests gave p < 0.001 for the five categories with unanimous differences, and an exact multivariate sign-flip test gave p = 0.0005. Directions were consistent in the 11 paired countries in 2014. Two non-fatal changes passed Benjamini-Hochberg correction, lower limbs +1.47 and neck −0.20 percentage points, and fatal counts were sufficient in five sections. **Conclusions:** Industry-specific anatomical profiles and severity gradients were evident in the main-sample countries, with fatal accidents concentrated in whole-body and head injuries and non-fatal accidents in upper and lower limb injuries. Results are restricted to main-sample countries without trend inference or extrapolation.

**Keywords:** Safety engineering; Occupational accidents; Part of body injured; Industry profile; Severity gradient; Eurostat ESAW

## 1 引言

工作相关原因在2019年导致约290万例死亡，其中职业伤害约32万例[1]。欧洲在《欧洲工作事故统计》（ESAW）框架下按统一变量记录职业事故[2]，Eurostat表hsw_n2_06按NACE Rev.2一级行业大类与8类伤害部位发布年度事故计数[3]。伤害部位构成刻画记录事故的解剖分布，其在行业之间的差异以及致死与非致死端的差异，是事故统计中可比较的基础特征。

现有研究多集中于单国、单行业、单年或单一部位。Mitrevska等用ESAW 2017年EU-28建筑业数据报告非致死事故上肢占42.3%、致死事故全身与多处占32.5%[4]。Lombardi等以建筑业触电致死事故为例建立风险画像[5]。Ordysiński用ESAW既有统计数据预测事故严重度[6]。Heimonen等分析芬兰工作相关头部损伤的行业分布与情境[7]。Jeong比较制造业致死与非致死事故的变量差异[8]。Martarinza等报告印度尼西亚上游油气行业按身体区域的伤害模式[9]。Aydogan等基于土耳其医院数据比较部门伤害谱[10]。Rađenović概述欧盟工作事故及其经济影响[11]。Sugama与Ohnishi分析日本梯子事故的行业与受伤特征[12]。据本文检索所及，这些研究尚未在协调口径下比较21个行业的8类伤害部位构成与同国同年严重度配对差。

国内事故统计与分析多按事故类型、事故致因或死亡人口组织。2021年，李悦等基于我国事故灾难统计数据分析1978至2018年死亡人口时空分布，并提出事故灾难统计制度完善建议[13]。2024年，晋良海等对近10年300起建筑工程施工事故调查报告作文本挖掘与共现分析[14]。2024年，钟化雨等用对应分析刻画流程行业事故致因与事故等级、事故类型和行业之间的关联[15]。这些研究聚焦事故致因或死亡统计，不以协调口径同时比较行业与伤害部位构成，也不估计致死与非致死端的配对差。

综上，现有文献缺少以hsw_n2_06为基础的21个行业8类伤害部位联合构成比较与同国同年严重度配对差，行业层致死计数过小的报告规则也缺少系统处理。本文以欧洲报告国家为对象，以分析单元为筛选单位，按完整度与国家层致死计数门槛构建主样本，以限制部分上报与小计数对构成比较的影响，结果仅代表主样本国家。该表2014年覆盖31国、2024年覆盖30个报告国，本文报告全国层主样本（2014年D_GE4 25国、FAT 12国，2024年D_GE4 27国、FAT 14国）的致死与非致死职业事故伤害部位构成，估计同国同年致死减非致死配对差，并作完整度门槛、致死计数门槛、分母口径、EU27_2020汇总参照与2014年旗标国纳入的敏感性分析。相较全国层汇总与跨国中位数直接相减的简单做法，本文增加行业分层、完整度与计数门槛、同国同年配对、计数充足规则与多重比较校正。研究为描述性生态学分析，不估计发生率、个体风险或因果效应，按STROBE声明报告[16]。

## 2 数据与方法

### 2.1 数据来源与指标

分析使用Eurostat表hsw_n2_06（DOI：10.2908/HSW_N2_06，API元数据更新时间2026-09-25）[3]，记录规则遵循ESAW汇总方法学[2]。数据于2026-12-26从Eurostat API获取，覆盖31国与2008至2024年17年，主比较年为2024，2014年为次要对照。分析取全部国家、两个严重度与NACE Rev.2一级行业大类（TOTAL与A至U共22类），分析单元为国家×年份×行业×严重度的事故计数汇总，全国层TOTAL与行业层NACE一级大类分别报告。完整度与主样本筛选均以分析单元为单位，全国层用TOTAL行，行业层用该行业行。严重度含D_GE4（非致死但引致4天及以上缺勤）与FAT（致死）。伤害部位含TOTAL、BP1至BP7、OTH与UNK共10类，其中BP1头部、BP2颈部、BP3背部、BP4躯干与内脏、BP5上肢、BP6下肢、BP7全身与多处、OTH其他部位、UNK未指明部位。第m类伤害部位份额按式(1)计算：

$$
\text{Share}_{m}=\frac{N_{m}}{\sum_{k=1}^{8}N_{k}}\times 100\%
$$

式中N_m为第m类事故数，分母sum_cls为BP1至BP7与OTH八类合计。完整度C＝sum_cls/TOTAL，未指明部位UNK为TOTAL减sum_cls，主口径用sum_cls反映8类内部相对构成，官方TOTAL含UNK残差，仅作敏感性对照。TOTAL与分类项加UNK之和在小计数单元格存在整数舍入差异，2014与2024年最大绝对差为3，2008年5个极小计数格最大绝对差为12。中文口径与字段定义见数据字典。

### 2.2 样本构建与定义

国家年有效指TOTAL大于0、sum_cls大于0且8个分类部位齐全。零值国指TOTAL有值而8类与OTH全为0，视为未上报而非零份额。主样本筛选以分析单元（国家×年份×行业×严重度）为单位，完整度用该单元8类合计除以该单元TOTAL，全国层用TOTAL行，行业层用该行业行，因此行业层分析样本国家可与全国层主样本不同。分析单元无状态旗标且完整度不低于0.90进入非致死主样本，致死主样本另要求国家层FAT总数不低于20起，该门槛用于降低小计数国家对中位数与秩检验的主导影响。0.90门槛对应未指明部位残差不超过10%，0.80与0.95门槛作敏感性。2014年BE、EL、FR、NL、NO五国带b旗标予以排除，纳入作敏感性。同国同年配对要求该年两严重度同时入对应分析单元的主样本，跨年配对要求2014与2024年均入同一严重度主样本。行业层结果分两类：主配对数不低于10的行业为可报告行业，主样本国家数不低于10且行业FAT中位计数不低于5的行业为计数充足行业，后者可作行业层FAT描述性解读，其余行业结果只作探索性参考。全国层主样本2024年为D_GE4 27国与FAT 14国，2014年为25国与12国，行业层各行业分析样本国家数见3.1节、表2注与补充表S1、S2。

### 2.3 统计分析与报告

份额与配对差以国家间中位数、四分位数（Q1与Q3）与样本量n汇总，四分位数按inclusive法计算。95%置信区间用国家有放回重采样bootstrap（2,000次，种子20261226）。同国同年配对差用双侧Wilcoxon符号秩检验，配对差q值为8类内Benjamini-Hochberg校正，跨年配对变化q值为8类内BH校正。份额受8类合计100%约束，各类别不独立，q值仅作探索性参考，并补精确符号检验、置换检验与8类配对差均值向量的符号翻转多元置换检验。敏感性含完整度门槛0.80至0.95、FAT计数门槛0至50起、TOTAL分母、EU27_2020汇总参照、2014年旗标国纳入与合并大类。未做事前样本量或功效计算，全部达标国家年纳入分析。缺失值未插补，分析在Python 3.14（NumPy、pandas、SciPy）完成，分析计划未公开注册。

### 2.4 偏倚与缺失

潜在偏倚包括各国事故记录与伤害部位编码差异、部分上报造成的完整度缺口、致死小计数、断序列旗标与生态学混杂。2024年英国在表内缺失，爱尔兰FAT为全零行。2024年D_GE4完整度低于0.90的为瑞士4.9%、荷兰73.4%与挪威16.9%，其未指明部位残差占官方TOTAL的比例分别为95.1%、26.6%与83.1%，仅瑞士与挪威占多数，荷兰不占多数。2024年FAT因完整度低于0.90或国家层总数低于20起未入主样本的15国为BE、CY、CZ、DK、EE、FR、HR、IS、IT、LU、LV、MT、NO、SE与SI。该表仅有国家、年份、行业、严重度与伤害部位维度，不含年龄、性别、职业或事故机理变量，本文无法控制个体层混杂。数据为公开汇总统计，无个体数据，不涉及伦理审批。

## 3 结果

### 3.1 样本与报告完整性

表1汇总样本流与完整度。2014年31国D_GE4与FAT全部有效，完整度不低于0.90分别为28国与18国。2014年带b旗标的国家为BE、EL、FR、NL、NO五国，其中D_GE4完整度不低于0.90的28国中含BE、EL、FR三国，剔除后主样本25国，NL与NO完整度低于0.90未进入该计数。FAT完整度不低于0.90的18国中含BE、EL、NL三国，剔除后余15国，再按国家层FAT总数不低于20起剔除CY、IS、MT三国，得主样本12国。2014年D_GE4与FAT完整度中位0.9945与0.9362。2024年英国缺失，D_GE4有效30国，全国层完整度不低于0.90与主样本均为27国，完整度中位0.9937。2024年FAT有TOTAL数据30国，其中爱尔兰为全零行，有效29国，完整度不低于0.90为19国，国家层FAT总数不低于20起后全国层主样本14国，完整度中位0.9755。2024年FAT有效但未入主样本的15国见2.4节。2024年同国同年主配对12对（AT、BG、DE、EL、ES、FI、HU、LT、PL、PT、RO、SK），2014年11对（AT、BG、DE、ES、FI、IE、LT、PL、PT、RO、SI）。同国同年配对要求该年两严重度同时进入对应行业分析单元的主样本，单严重度未入样本的国家不能配对，因此行业层配对数可小于该行业单严重度分析样本国家数，如2024年FAT行业A与O的分析样本各16国而主配对数分别为15对与14对。其中行业A的16国中瑞士D_GE4行业完整度0.0460未达0.90，行业O的16国中瑞士与荷兰D_GE4行业完整度分别为0.0554与0.6602未达0.90。行业层分析样本按该行业分析单元完整度筛选，国家数可高于或低于全国层主样本。2024年D_GE4行业层分析样本在17个行业为27至28国，J信息与通信25国、K金融与保险26国、T家庭活动12国、U境外组织14国。其中A农林渔、F建筑与R娱乐文化为28国，较全国层主样本27国多荷兰，荷兰全国层D_GE4完整度0.7340低于0.90，A、F、R行业完整度分别为1.0000、0.9352与1.0000。2024年FAT行业层分析样本以A农林渔与O公共管理各16国最高，A行业较全国层主样本14国多丹麦与拉脱维亚，两国全国层FAT完整度0.6563与0.7600低于0.90，但A行业完整度均为1.0000，国家层FAT总数32与25起不低于20起。O行业较全国层主样本多捷克、丹麦与意大利，三国O行业完整度均为1.0000，国家层FAT总数70、32与482起，全国层主样本中的立陶宛因O行无有效值未入O行业样本。TOTAL、C制造、H运输仓储与N行政支持各14国，E供水与排水、F建筑与I住宿餐饮各13国，G批发零售与M专业科技各11国，B采矿、P教育与Q卫生社会工作各10国，D与S各9国、L 7国、J与R各6国、K与T各4国，U无FAT数据（补充表S2）。

### 表1 样本流与报告完整度（2014年与2024年）

**Table 1** Sample flow and reporting completeness in 2014 and 2024

| 项目 | 2014年 | 2024年 |
|---|---|---|
| 有TOTAL数据的国家数 | 31 | 30（英国缺失） |
| D_GE4有效国家数 | 31 | 30 |
| D_GE4完整度不低于0.90国家数 | 28 | 27 |
| D_GE4主样本国家数 | 25 | 27 |
| D_GE4完整度中位数 | 0.9945 | 0.9937 |
| FAT有效国家数 | 31 | 29（另有IE为全零行） |
| FAT完整度不低于0.90国家数 | 18 | 19 |
| FAT主样本国家数（国家层FAT总数不低于20起） | 12 | 14 |
| FAT完整度中位数 | 0.9362 | 0.9755 |
| 同国同年主配对数 | 11 | 12 |
| 国家年b旗标国家 | BE、EL、FR、NL、NO | 无 |

注：D_GE4为非致死4天及以上缺勤事故，FAT为致死事故。完整度＝8类伤害部位合计除以官方TOTAL。零值国为TOTAL有值而8类与OTH全为0，不视为零份额。表1国家数为全国层TOTAL分析单元口径的主样本，行业层按各行业分析单元完整度筛选，行业样本国家数可不同，见3.1节与表2注。主样本与各国家名单见补充表S1。2024年无状态旗标。2014年5个b旗标国已排除。

### 3.2 2024年行业层非致死伤害部位构成

2024年D_GE4全国层主样本27国前四为BP5上肢41.15%（IQR 37.48%至43.92%）、BP6下肢32.03%（29.70%至34.03%）、BP1头部8.51%（6.96%至10.05%）与BP3背部5.92%（3.85%至11.48%），BP4躯干与内脏4.47%、BP7全身与多处3.13%、BP2颈部1.23%。全部有效30国对照为BP5 40.63%、BP6 31.71%、BP1 8.71%、BP3 6.14%，与主样本前四一致。2014年主样本25国前四为BP5 42.75%、BP6 29.70%、BP1 8.25%、BP3 5.42%。2024年FAT全国层主样本14国前四为BP7全身与多处53.16%（42.65%至59.96%）、BP1头部23.32%（20.93%至28.78%）、BP4躯干与内脏12.08%（7.94%至16.84%）与BP6下肢1.76%，全部有效29国对照为BP7 50.00%、BP1 22.86%、BP4 12.50%、BP2 0.00%。

表2与图2给出2024年21个行业D_GE4伤害部位构成。21个行业中13个以BP5上肢为单独中位首位，7个以BP6下肢为单独中位首位，D电力与燃气BP5与BP6均为33.33%并列首位。以BP5单独为首的行业为A、B、C、E、F、G、I、L、M、N、Q、S、U。BP5中位份额最高为C制造业53.38%、I住宿与餐饮50.35%、G批发零售42.21%、F建筑40.35%、B采矿39.36%与A农林渔39.12%。以BP6单独为首的行业为H运输与仓储38.42%、J信息与通信33.33%、K金融与保险39.70%、O公共管理36.29%、P教育41.28%、R娱乐与文化46.21%、T家庭活动34.64%。BP5行业间跨度从R的27.89%到C的53.38%，BP6从C的25.47%到R的46.21%。BP7全身与多处在D_GE4各行业中位为0.00%至7.37%，最高为K、H、J。2014年主样本25国的行业首位结构为15个BP5首位与6个BP6首位（H、J、K、O、P、R），T的行业层分析样本国家数由9国增至12国后首位由BP5变为BP6，D由2014年BP5 40.00%对BP6 32.21%变为2024年并列33.33%。

2024年FAT行业层计数有限。计数充足行业为A、C、F、G、H五行业，其行业FAT中位计数7至17起。这五行业与TOTAL的FAT构成均以BP7与BP1居前，BP7中位48.32%至65.52%，BP1中位15.38%至25.71%，BP5与BP6中位均为0.00%（补充表S3）。其余15个有FAT数据的行业FAT中位计数1至4起，只列补充材料。

### 表2 2024年21个行业非致死（D_GE4）伤害部位构成中位份额（%，主样本）

**Table 2** Median shares of body parts in non-fatal (D_GE4) accidents across 21 industries in 2024 (%, main sample)

| NACE行业 | n | 首位部位 | BP5上肢 | BP6下肢 | BP1头部 | BP3背部 | BP4躯干内脏 | BP7全身多处 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| A 农林渔 | 28 | BP5 | 39.12 | 34.73 | 8.78 | 5.74 | 8.42 | 2.67 |
| B 采矿 | 27 | BP5 | 39.36 | 32.50 | 7.69 | 4.95 | 6.90 | 3.31 |
| C 制造 | 27 | BP5 | 53.38 | 25.47 | 8.24 | 4.26 | 3.42 | 1.89 |
| D 电力与燃气 | 27 | BP5与BP6并列 | 33.33 | 33.33 | 9.52 | 5.01 | 4.65 | 4.50 |
| E 供水与排水 | 27 | BP5 | 35.72 | 35.62 | 9.42 | 7.42 | 5.86 | 2.72 |
| F 建筑 | 28 | BP5 | 40.35 | 31.50 | 8.27 | 6.40 | 5.82 | 2.81 |
| G 批发零售 | 27 | BP5 | 42.21 | 31.25 | 8.35 | 6.20 | 3.23 | 2.87 |
| H 运输仓储 | 27 | BP6 | 29.29 | 38.42 | 7.95 | 8.61 | 4.67 | 5.72 |
| I 住宿餐饮 | 27 | BP5 | 50.35 | 27.03 | 5.24 | 4.49 | 3.04 | 3.50 |
| J 信息通信 | 25 | BP6 | 31.98 | 33.33 | 8.57 | 5.63 | 4.00 | 5.71 |
| K 金融保险 | 26 | BP6 | 30.22 | 39.70 | 8.25 | 5.47 | 3.40 | 7.37 |
| L 房地产 | 27 | BP5 | 37.84 | 31.52 | 8.17 | 4.17 | 3.82 | 2.44 |
| M 专业科技 | 27 | BP5 | 37.41 | 32.44 | 7.94 | 6.06 | 3.84 | 2.56 |
| N 行政支持 | 27 | BP5 | 37.42 | 33.15 | 9.49 | 6.12 | 3.68 | 4.18 |
| O 公共管理 | 27 | BP6 | 30.97 | 36.29 | 9.26 | 7.08 | 4.59 | 4.38 |
| P 教育 | 27 | BP6 | 32.24 | 41.28 | 8.55 | 6.06 | 4.03 | 3.58 |
| Q 卫生社会工作 | 27 | BP5 | 34.83 | 33.54 | 8.02 | 8.79 | 4.25 | 4.17 |
| R 娱乐文化 | 28 | BP6 | 27.89 | 46.21 | 7.98 | 5.29 | 4.04 | 1.60 |
| S 其他服务 | 27 | BP5 | 38.86 | 34.20 | 8.20 | 5.56 | 2.94 | 4.00 |
| T 家庭活动 | 12 | BP6 | 32.30 | 34.64 | 3.37 | 10.84 | 1.75 | 4.14 |
| U 境外组织 | 14 | BP5 | 29.17 | 8.33 | 0.00 | 6.76 | 0.00 | 0.00 |

注：表中数值为跨国家中位数，单位为百分数，分母为BP1至BP7与OTH八类合计。n为该行业D_GE4分析样本国家数，按该行业分析单元完整度不低于0.90且国家年无旗标筛选，与全国层主样本27国不必相同（A、F、R为28国，含荷兰）。D的BP5与BP6均为33.33%，列为并列首位。T主样本国家数12、U为14，样本量较小，结果只作描述。未单列的BP2颈部与OTH其他部位在21个行业中的中位份额分别为0.00%至2.15%与0.00%至0.27%，均未居各行业首位。表2为跨国家中位数，分项中位数之和不等于100%，不表示各国份额加总，仅用于国别间比较。

### 3.3 同国同年致死减非致死配对差

表3与图3给出2024年全国层与可报告行业的同国同年FAT减D_GE4配对差。2024年主配对12对中，BP7全身与多处中位差50.62个百分点（12对全正，Wilcoxon p=0.0025，BH q=0.0040，bootstrap 95%区间38.91至57.78），BP1头部16.02（12对全正，q=0.0040），BP4躯干与内脏8.68（12对全正，q=0.0040），BP5上肢−40.14（0对为正，q=0.0040，区间−43.48至−38.08），BP6下肢−31.99（0对为正，q=0.0040），BP3背部−2.94（1对为正，q=0.0180），BP2颈部−0.08（6对为正，q=0.4101）与OTH其他部位0.00（5对为正，q=0.1773）。对BP7、BP5、BP6、BP1与BP4五类12对符号一致的配对差，精确符号检验p均为0.0005，20,000次置换检验p均小于0.001。以8类配对差均值向量平方和（5,489.28）为统计量作全部4,096种符号翻转的精确多元置换检验，p=0.0005，提示8类构成整体差异不为零，但n=12下各项检验只反映样本内一致性，bootstrap百分位区间与秩检验近似受限。完整性不低于0.90的17对口径中BP7为50.77、BP5为−40.06、BP1为14.11、BP4为9.00，全部有效29对口径中依次为46.31、−39.72、14.91与8.36，方向与主配对一致。2014年主配对11对方向相同，BP7为39.69、BP5为−40.03、BP1为17.51、BP4为14.80。

行业层配对差在11个可报告行业（主配对数不低于10）方向一致。BP5中位配对差在全部11个行业均为负，范围−54.24至−28.27。BP7中位配对差10个行业为正，I住宿与餐饮为0.00%，行业间从I的0.00%到M专业科技的73.78%。BP1中位配对差在M专业科技为−6.11%到I住宿与餐饮30.33%之间。其中A、C、F、G、H五行业行业FAT中位计数7至17起，行业层配对差可作描述性解读。E、I、M、N、O、P六行业行业FAT中位计数1至4起，未达计数充足标准，行业层配对差只作探索性参考。B、D、J、K、L、Q、R、S、T、U十行业配对数不足10，不进入结论，全部结果见补充表S4。

### 表3 2024年同国同年致死减非致死配对差（百分点，全国层与可报告行业）

**Table 3** Within-country-year fatal minus non-fatal paired differences in 2024 (percentage points, national level and reportable industries)

| NACE行业 | n对 | BP7全身多处 | BP5上肢 | BP1头部 | BP4躯干内脏 | 行业FAT中位计数 |
|---|---:|---:|---:|---:|---:|---:|
| TOTAL 全国层 | 12 | 50.62 | −40.14 | 16.02 | 8.68 | 79.5 |
| A 农林渔 | 15 | 43.62 | −37.13 | 15.98 | 11.58 | 7.0 |
| C 制造 | 13 | 46.90 | −51.60 | 15.20 | 13.48 | 10.0 |
| E 供水与排水† | 12 | 45.54 | −35.82 | 10.84 | −3.81 | 4.0 |
| F 建筑 | 12 | 44.24 | −38.97 | 14.30 | 0.85 | 17.0 |
| G 批发零售 | 10 | 63.10 | −42.70 | 6.27 | 1.78 | 13.0 |
| H 运输仓储 | 13 | 55.45 | −28.27 | 9.07 | 3.02 | 11.0 |
| I 住宿餐饮† | 11 | 0.00 | −54.24 | 30.33 | −2.29 | 1.0 |
| M 专业科技† | 10 | 73.78 | −37.39 | −6.11 | −3.35 | 1.0 |
| N 行政支持† | 13 | 60.67 | −39.13 | 7.45 | −3.66 | 3.5 |
| O 公共管理† | 14 | 29.51 | −32.69 | −2.74 | −3.56 | 2.5 |
| P 教育† | 10 | 15.87 | −31.74 | −6.07 | −3.87 | 1.0 |

注：配对差＝同国同年FAT份额减D_GE4份额，正值为致死端份额更高。n对为2024年同国同年主配对对数，主配对12国为AT、BG、DE、EL、ES、FI、HU、LT、PL、PT、RO与SK。可报告行业为主配对数不低于10的11个行业。行业FAT中位计数为2024年该行业分析样本国家FAT计数的中位数，A、C、F、G、H五行业计数充足（中位7至17起），E、I、M、N、O、P六行业行业FAT中位计数1至4起，未达计数充足标准，只作探索性参考（†）。全国层BP7、BP5、BP1、BP4与BP6的BH q均为0.0040，BP3为0.0180，BP2为0.4101，OTH为0.1773。配对差95%区间与Wilcoxon p值见3.3节与图3，区间为2,000次国家重采样（种子20261226），q为8类内探索性BH校正。同国同年配对要求该年两严重度同时进入对应行业分析单元主样本，配对n可小于该行业单严重度分析样本国家数。表3行业列选BP7、BP5、BP1与BP4四类，其余BP6、BP3、BP2与OTH的全国层与行业层结果见补充表S4。配对数不足10的行业、2014年对照、全部8类结果与p值亦见补充表S4。

### 3.4 2014年对照、跨年变化与敏感性

2014年D_GE4主样本25国全国层BP5 42.75%、BP6 29.70%、BP1 8.25%与BP3 5.42%，行业首位为15个BP5与6个BP6，与2024年格局一致但T与D两行业有差异。2014年FAT主样本12国全国层BP7 42.65%、BP1 29.95%，与2024年方向一致。2014至2024年同国配对变化为次要探索性结局。D_GE4的24对中通过BH校正的为BP6下肢+1.47个百分点（18升6降，p=0.0041，q=0.0302）与BP2颈部−0.20（5升19降，p=0.0076，q=0.0302），BP7+0.69（q=0.0533）、BP5−0.94（q=0.1393）、BP1−0.37（q=0.6599）与BP4+0.11（q=0.9431）未通过。FAT的10对中无类别通过BH校正，绝对值最大的BP4为−6.23与BP7为+5.00。以上变化只描述两个横断面之间的差异，不作趋势推断。

敏感性结果见补充表S5与补充图S1。完整度门槛0.80、0.85与0.90下2024年D_GE4主样本均为27国，BP5恒为41.15%，门槛0.95为25国，BP6为32.45%。全部有效30国BP5为40.63%。FAT固定国家层总数不低于20起时，门槛0.80与0.85为15国、BP7为52.73%，门槛0.90为14国、BP7为53.16%，门槛0.95为12国、BP7为54.30%。FAT计数门槛0、10、20、30与50起下配对数分别为17、13、12、11与9，配对BP7中位保持在50.47至50.77，BP5保持在−40.74至−39.54。分母换为TOTAL后各域中位份额差额绝对值最大为2.27个百分点，BP5全国层为40.17%。EU27_2020官方汇总2024年D_GE4完整度0.9728、BP5 40.75%与BP6 30.80%，与主样本方向一致，FAT完整度仅0.7336，BP7为43.97%，只作参照。2014年纳入5个旗标国后全国层D_GE4 BP5从42.75%变为42.71%、FAT BP7从42.65%变为41.67%，方向不变。按行业FAT计数不低于10起直接筛选后A剩7国、C 7国、F 9国、G 6国、H 8国，I与P为0国。合并大类后2024年D_GE4货物生产组27国BP5 46.93%、BP6 29.20%，服务组25国BP5 35.96%、BP6 34.45%，FAT合并组可用国家仅5国与1国，不可报告。

## 4 讨论

基于Eurostat ESAW表hsw_n2_06的2014与2024年数据，本文描述21个行业8类伤害部位构成与致死非致死严重度梯度在两个横断面间的方向异同。非致死端以四肢居首，21个行业里13个以上肢为单独中位首位、7个以下肢为单独中位首位，D电力与燃气BP5与BP6并列首位，致死端全身与多处与头部居前，同国同年12对主配对的严重度梯度方向与2014年11对一致，完整度门槛0.80至0.95与全部有效29对口径下方向稳定，逐类份额与配对差见3.2与3.3节及表2、表3。两期国家集合不完全相同，跨年变化通过BH校正的为非致死下肢1.47与颈部−0.20个百分点，结果限于主样本国家，不作趋势推断与外推。

构成方面，制造业、住宿餐饮、批发零售与建筑等行业的非致死事故以上肢为首位，运输仓储、信息通信、金融保险、公共管理、教育、娱乐文化与家庭活动以下肢为首位。一种解释是作业任务与暴露方式差异，制造业与餐饮批发多涉及手部操作与物体接触，公共服务与文体多为行走、搬运与跌倒事件。竞争性解释包括各国伤害部位编码习惯、行业上报完整度与行业内部职业构成差异，其检验需联接事故机理、职业与年龄变量或使用编码质量审计数据。该表仅编码行业与伤害部位，本文只能报告构成差异，不能区分上述解释。晋良海等对建筑行业事故致因的共现分析显示直接与间接致因存在耦合[14]，钟化雨等对流程行业致因与事故等级、类型和行业的对应分析显示行业与事故特征相关[15]，这些致因框架与本文的解剖谱结果互补。Mitrevska等报告EU-28建筑业2017年非致死事故上肢42.3%、致死事故全身与多处32.5%[4]，本文2024年建筑业D_GE4上肢40.35%、下肢31.50%与FAT计数17起，方向与该文一致。Heimonen等报告芬兰头部损伤在建筑、制造与卫生社会工作中的行业差异[7]，本文头部配对差在住宿餐饮最高30.33%、专业科技最低−6.11%，需结合小计数解读。Jeong比较制造业致死与非致死事故变量差异[8]，本文制造业BP7配对差46.90与BP5 −51.60与其严重度差异方向一致。Martarinza等[9]、Aydogan等[10]与Sugama和Ohnishi[12]分别报告油气、医院与梯子事故的部位特征，均与行业与部位相关的情境解释相符。Ordysiński[6]与Rađenović[11]的严重度预测与欧盟概览可由本文更细的行业特异解剖谱补充。

严重度梯度方面，致死端全身与多处、头部与躯干内脏份额高于非致死端，上肢与下肢份额低于非致死端，方向在2024年主配对、17对、全部29对与2014年11对中一致，FAT计数门槛0至50起下量级稳定。该梯度可与高能量创伤导致多部位与头躯干损伤的临床经验对照，也可解释为致死事故更可能按全身与多处编码的统计分类结果。两种解释在汇总数据中不可分离。可检验含义包括：若为真实解剖差异，联接事故机理与严重度的个体层数据应显示高能量机理与头躯干多部位损伤的对应，若为编码习惯差异，编码审计与死亡原因记录应显示致死案例中全身与多处编码比例偏高。本文以同国同年配对避免国家构成差异。

报告完整性决定结果解释。2024年D_GE4完整度低于0.90的瑞士为4.9%、荷兰73.4%、挪威16.9%，其中瑞士与挪威的未指明部位残差占多数（95.1%与83.1%），荷兰为26.6%，直接纳入会把上报差异混入跨国构成。2024年FAT有15国未入主样本，国家层致死总数小于20起或完整度不足。EU27_2020官方汇总在2024年FAT的完整度仅0.7336，其BP7为43.97%，与主样本53.16%相差较大，不能当作欧盟整体构成。2014年5国带b旗标，2020年28国带旗标使当年主样本仅1国，中间年份旗标与2024年英国缺失共同限制跨年比较。与ESAW把伤害部位作为独立编码变量并在汇总表单列分类计数不同，国内事故统计与事故调查报告多按事故类型、行业、致因与死亡人口组织[13-15]，伤害部位并非统一必报字段，跨体系比较前需先对齐行业分类、报告单位与分母口径。本文选取满足完整度与国家层致死计数门槛的欧洲报告国家作主样本，以降低部分上报与小计数干扰，代价是纳入国家数减少且结果不可外推到欧洲整体。本文定位为统计口径与报告结构的方法参照，结合所引国内研究提出三点可迁移建议。其一，在构成表中并列分母定义、有效报告单位数、未指明部位比例与完整度，使部分上报可被识别，对应李悦等基于事故灾难死亡人口时空分布提出的统计制度完善建议[13]。其二，将未上报与真实零值分开单列，对断序列旗标或口径调整年份单独标注，跨年比较前核对同一报告单位集合，对应晋良海等按事故经过、原因与伤亡信息组织的施工事故调查报告文本[14]。其三，比较严重度前先核对两严重度的报告单位集合，再作同单位配对并附完整性指标，对应钟化雨等对流程行业事故致因与事故等级、事故类型及行业的对应分析[15]。上述三点只作为统计口径与报告结构的方法参照，不改变本文欧洲数据的估计结果，也不构成对中国事故数据的推断。

时间比较方面，2014与2024年为两个横断面。2014年5国带b旗标，其中D_GE4达完整度门槛的3国被剔除，主样本仅25国，2024年缺英国，中间年份存在b旗标且2020年断点。D_GE4的24对中通过BH校正的为下肢+1.47与颈部−0.20个百分点，FAT的10对无类别通过BH校正。该结果只支持描述两个横断面之间的差异方向，不构成趋势证据。

本研究有局限。作为公开汇总统计的生态学分析，存在生态学谬误风险，结果不能估计个体风险、发生率或因果效应。完整度门槛0.90对应未指明部位残差不超过10%，门槛0.80至0.95与TOTAL分母作敏感性。2024年全国层主样本为D_GE4 27国、FAT 14国与主配对12对，2014年为25国、12国与11对，bootstrap百分位区间与秩检验近似受限。行业层分析样本按行业单元完整度筛选，国家数可与全国层不同（见3.1节），行业层FAT计数仅在A、C、F、G、H五行业充足，其余行业只作探索性参考，配对数不足10的行业不进入结论。份额受8类合计100%约束，各类别不独立且处于7维单纯形，逐类Wilcoxon检验与BH q仅作描述性探索，n=12下精确符号检验、置换检验与多元符号翻转检验（p=0.0005）只反映样本内一致性。该表不含年龄、性别、职业与事故机理，不能控制个体层混杂。本文无中国数据，引用国内研究仅作统计制度与行业事故研究背景对照，结果不外推到欧洲整体。后续可联接个体层登记数据或ESAW其他表，按行业、职业与事故机理分层验证。

## 5 结论

基于Eurostat ESAW表hsw_n2_06的2014与2024年数据，本文描述欧洲21个行业8类伤害部位构成与致死非致死严重度梯度。2024年非致死全国层主样本27国中，21个行业里13个以上肢为单独中位首位、7个以下肢为单独中位首位，D电力与燃气BP5与BP6并列首位。致死主样本14国中全身与多处与头部居前，同国同年12对主配对中全身与多处高于非致死端50.62个百分点、上肢与下肢低于非致死端，方向在2014年11对中一致。2014至2024年跨年变化通过BH校正的为非致死下肢1.47与颈部−0.20个百分点，行业层致死计数仅5个行业充足。两期国家集合不完全相同，结果限于主样本国家，不作趋势推断，不外推到欧洲整体。报告事故构成宜说明分母、分析单元完整度门槛、零值国处理与配对口径。

## 声明

**伦理声明：** 不适用（公开汇总统计，无个体数据）。

**数据与代码可用性：** Eurostat ESAW表hsw_n2_06（DOI：10.2908/HSW_N2_06）公开获取。分析脚本、衍生数据与结果文件存放于公开仓库，为匿名审稿正文版此处隐去仓库链接，完整链接与作者信息见单独作者信息页并在投稿系统填写，主分析脚本为 scripts/build_injury_industry_stage2.py。

**利益冲突声明与基金项目：** 无。

**作者贡献：** 作者负责研究构思、数据分析、方法学、可视化与原稿撰写。

**AI使用声明：** 使用生成式人工智能工具辅助语言编辑与部分代码起草，全部估计经作者核对验证。

**报告规范：** 按STROBE横断面研究声明报告[16]，完整清单见补充材料。

## 参考文献

[1] TAKALA J, HÄMÄLÄINEN P, SAUNI R, et al. Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019[J]. Scandinavian Journal of Work, Environment & Health, 2023, 50(2): 73-82. DOI:10.5271/sjweh.4132.

[2] EUROPEAN COMMISSION, EUROSTAT. European Statistics on Accidents at Work (ESAW): summary methodology[R]. Luxembourg: Publications Office of the European Union, 2013. DOI:10.2785/40882.

[3] EUROSTAT. Accidents at work by NACE Rev. 2 activity and part of body injured (hsw_n2_06)[DB/OL]. (2026)[2026-12-26]. https://doi.org/10.2908/HSW_N2_06.

[4] MITREVSKA C, JOLESKA BURESKA L, GRUEVSKA N, et al. Statistical indicators for accidents at work in construction sector according to the part of body injured and types of injuries[J]. Facta Universitatis, Series: Working and Living Environmental Protection, 2023: 011. DOI:10.22190/fuwlep2301011m.

[5] LOMBARDI M, FARGNOLI M, PARISE G. Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents′ databases: a case study in construction sites[J]. International Journal of Environmental Research and Public Health, 2019, 16(23): 4748. DOI:10.3390/ijerph16234748.

[6] ORDYSIŃSKI S. Prediction of the injury severity of accidents at work: a new approach to analysis of already existing statistical data[J]. Applied Sciences, 2025, 15(19): 10666. DOI:10.3390/app151910666.

[7] HEIMONEN A, NOUSIAINEN K, LASSILA H, et al. Work-related head injury and industry sectors in Finland: causes and circumstances[J]. International Archives of Occupational and Environmental Health, 2023, 96(4): 577-586. DOI:10.1007/s00420-022-01950-9.

[8] JEONG B Y. Comparisons of variables between fatal and nonfatal accidents in manufacturing industry[J]. International Journal of Industrial Ergonomics, 1999, 23(5-6): 565-572. DOI:10.1016/S0169-8141(98)00020-1.

[9] MARTARINZA, DJUNAIDI Z, LESTARI F, et al. Patterns of occupational injuries by body region in Indonesia's upstream oil and gas industry[J]. One Health & Risk Management, 2026, 7(3): 12-29. DOI:10.38045/ohrm.2026.3.02.

[10] AYDOGAN H C, UNAT ÖZTÜRK Z, YAŞAR TEKE H. Occupational injury patterns in a hospital-based cross-sectional study in Türkiye: sectoral characteristics, injury profiles, and determinants of multiple injuries (2019–2023)[J]. Archives of Public Health, 2026, 84(1). DOI:10.1186/s13690-026-02121-9.

[11] RAĐENOVIĆ T. Analysis of the accidents at work in the European Union[J]. Facta Universitatis, Series: Working and Living Environmental Protection, 2023: 157. DOI:10.22190/fuwlep2303157r.

[12] SUGAMA A, OHNISHI A. Occupational accidents due to stepladders in Japan: analysis of industry and injured characteristics[J]. Procedia Manufacturing, 2015, 3: 6632-6638. DOI:10.1016/j.promfg.2015.11.003.

[13] 李悦, 吴吉东, 周扬. 1978—2018年中国事故灾难死亡人口时空分布特征[J]. 安全与环境工程, 2021, 28(5): 43-50. DOI:10.13578/j.cnki.issn.1671-1556.20201166.
LI Yue, WU Jidong, ZHOU Yang. Spatiotemporal distribution of fatalities from accidents and disasters in China from 1978 to 2018[J]. Safety and Environmental Engineering, 2021, 28(5): 43-50. DOI:10.13578/j.cnki.issn.1671-1556.20201166.

[14] 晋良海, 王抒情, 邵波, 等. 建筑工程施工安全生产事故致因的共现特征分析[J]. 安全与环境工程, 2024, 31(6): 26-34. DOI:10.13578/j.cnki.issn.1671-1556.20221671.
JIN Lianghai, WANG Shuqing, SHAO Bo, et al. Co-occurrence characteristics of causes of construction safety accidents[J]. Safety and Environmental Engineering, 2024, 31(6): 26-34. DOI:10.13578/j.cnki.issn.1671-1556.20221671.

[15] 钟化雨, 张伟, 师玉栋, 等. 流程行业安全事故致因对应分析及监控策略[J]. 安全与环境工程, 2024, 31(1): 9-16. DOI:10.13578/j.cnki.issn.1671-1556.20230427.
ZHONG Huayu, ZHANG Wei, SHI Yudong, et al. Correspondence analysis of accident causes in the process industry and monitoring strategies[J]. Safety and Environmental Engineering, 2024, 31(1): 9-16. DOI:10.13578/j.cnki.issn.1671-1556.20230427.

[16] VON ELM E, ALTMAN D G, EGGER M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies[J]. The Lancet, 2007, 370(9596): 1453-1457. DOI:10.1016/S0140-6736(07)61602-X.

## 图注

**图1** 2014与2024年各国分解完整度（D_GE4与FAT），横线为0.90门槛，零值国以0标示。数据来源：Figure1_source.csv。

**Figure 1** Decomposition completeness by country, 2014 and 2024 (D_GE4 and FAT). The horizontal line indicates the 0.90 threshold and zero-value countries are marked as 0. Source data: Figure1_source.csv.

**图2** 2024年主样本21个行业D_GE4伤害部位构成中位份额，n为主样本国家数。数据来源：Figure2_source.csv。

**Figure 2** Median shares of body parts in non-fatal (D_GE4) accidents across 21 industries in the 2024 main sample, n is the number of main-sample countries. Source data: Figure2_source.csv.

**图3** 同国同年致死减非致死配对差，2024年主配对n=12与2014年主配对n=11，点和区间为中位差与bootstrap 95%区间。数据来源：Figure3_source.csv。

**Figure 3** Within-country-year paired difference between fatal and non-fatal shares (2024 n=12; 2014 n=11). Points and intervals are medians and bootstrap 95% intervals. Source data: Figure3_source.csv.

## 补充材料

- 补充表S1：样本流、国家名单与各国完整度
- 补充表S2：2024年21个行业样本覆盖与FAT计数中位
- 补充表S3：2014年与2024年全国层及计数充足行业FAT构成
- 补充表S4：全部行业配对差（含配对数不足10的行业）与2014年对照
- 补充表S5：完整度门槛、FAT计数门槛、分母口径、EU27_2020、旗标国纳入与合并大类敏感性
- 补充表S6：年度描述序列与旗标
- 补充表S7：STROBE报告清单
- 补充图S1：完整度与FAT计数门槛敏感性
