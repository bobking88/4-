# 参考文献缺口与创新主张对照

核对日期：2026-12-03。对象为当前 Minerals 投稿工作稿，不是系统综述或完整首创查新。本文记录一轮有限的原始文献核验和文字修改建议；不修改主稿、BibTeX、Word、正式技术报告、代码或实验协议，不增加实验。

## 1. 当前稿的实际状态

基准提交为 `1d17d2bef7b2093e811e23ff1b50d8f0668ea6fb`。主文 Markdown 与当前 Word 的13篇参考文献全部在正文出现，首次顺序1至13，共16处单篇编号标注。当前 Word 未检测到 CITATION、ZOTERO 或 BIBLIOGRAPHY 文献域，编号为普通文本；增加引用后须核对整篇编号，不能假定自动更新。

| 输入 | SHA-256 |
|---|---|
| manuscript_en.md | f4593a74ac2bcd9b5d06e4445f879bfbd9418f131860508b036b5ce00a3d1fbf |
| references.bib | a4da2166a29e7c567239f1eed371f66ac0a5c55582ecbc98352be6c5905353e1 |
| word_results_20261202/manuscript_en.docx | 00609e9012f753df5acc06df3be16cdc658284b96768415963f190c7077f3c80 |

[Minerals 作者指南](https://www.mdpi.com/journal/minerals/instructions)规定按首次出现顺序编号，包括图表说明中的引用；正文使用方括号，引用置于标点之前。补充材料引用的文献也应出现在主文及其参考文献表中。初投接受格式一致的自由格式，返修阶段要求按期刊格式整理；该页未列出 Article 统一的最低参考文献数量。

因此，13篇不是已发现的数量违规，但目前的方法来源和讨论对照偏薄。建议按论断补文献，不以达到25或30篇为完成条件。现有补充材料的 SRef1/SRef2 对应主文12/13；后续宜统一编号或明确对应关系。期刊缩写、会议地点和日期等条目信息仍需最终格式核对。

## 2. 八篇优先候选

以下编号是本核对表的候选标识，不是主稿中的新引用编号。“核验”仅指已定位原始发表来源并阅读下列相关部分，不表示已逐页审阅全文或由作者亲自读过。各段用途是对本稿的编辑判断，不是原论文对本项目的评价。

| 标识与文献 | 本轮阅读依据 | 拟补位置及必要差异 |
|---|---|---|
| C1 Zeng, X.; Xiao, Y.; Ji, X.; Wang, G. Mineral Identification Based on Deep Learning That Combines Image and Mohs Hardness. Minerals, 2021, 11, 506. [原文](https://www.mdpi.com/2075-163X/11/5/506)；DOI 10.3390/min11050506 | 出版社全文的摘要、数据、网络结构部分 | 引言矿物识别背景。对方使用图像与硬度，本稿为单图像的两个标签粒度，不能称多模态融合。该文训练硬度按矿物范围生成，不能写成18万余张图均有实测硬度。 |
| C2 Wan, C.; Ji, X.; Yang, M.; He, M.; Zhang, Z.; Zeng, S.; Wang, Y. Mineral image recognition based on progressive deep learning across different granularity levels. Earth Science Frontiers, 2024, 31(4), 112–118. [期刊平台](https://cjournal.hep.com.cn/1005-2321/CN/1160020306569125901)；DOI 10.13745/j.esf.sf.2024.5.1 | 作者、卷期、题名与摘要 | 引言细粒度视觉方法。对方使用Next-ViT及不同拼图粒度；本稿的粒度是矿物标签与角色标签，不是图像尺度。采用卷期年2024；平台另列2025页面日期，不将其当作新的研究版本。原站本轮访问失败，仅据期刊平台摘要作这一窄范围描述。 |
| C3 Bertinetto, L.; Mueller, R.; Tertikas, K.; Samangooei, S.; Lord, N.A. Making Better Mistakes: Leveraging Class Hierarchies with Deep Networks. CVPR, 2020. [CVF原文](https://openaccess.thecvf.com/content_CVPR_2020/papers/Bertinetto_Making_Better_Mistakes_Leveraging_Class_Hierarchies_With_Deep_Networks_CVPR_2020_paper.pdf) | 原文摘要、引言及相关工作框架 | 引言或2.2。层级损失和错误严重度不是新问题；本稿固定角色分组不等于该文的分类树距离，不借用其方法效果。 |
| C4 Mozannar, H.; Sontag, D. Consistent Estimators for Learning to Defer to an Expert. ICML, PMLR 119, 2020, 7076–7087. [会议记录](https://proceedings.mlr.press/v119/mozannar20b.html)；[原文](https://proceedings.mlr.press/v119/mozannar20b/mozannar20b.pdf) | 摘要、引言、问题与一致性贡献说明 | 引言专家选择及讨论。其分类器/拒绝器把决策交给下游专家；本稿连续融合两个内部后验，目标和动作不同。一致性结论不能直接移植。 |
| C5 Khosla, P.; et al. Supervised Contrastive Learning. NeurIPS 33, 2020. [会议记录](https://proceedings.neurips.cc/paper/2020/hash/d89a66c7c80a29b1bdbab0f2a1a94af8-Abstract.html)；[原文](https://proceedings.neurips.cc/paper_files/paper/2020/file/d89a66c7c80a29b1bdbab0f2a1a94af8-Paper.pdf) | 原文3.2.2及式(2)、(3) | 2.4.3，R9d–R9e后。区分正样本求和在log内部或外部，以及本稿的角色掩码；不把本损失直接称标准SupCon，也不宣称新对比学习原理。见第3节。 |
| C6 Guo, C.; Pleiss, G.; Sun, Y.; Weinberger, K.Q. On Calibration of Modern Neural Networks. ICML, PMLR 70, 2017, 1321–1330. [会议记录](https://proceedings.mlr.press/v70/guo17a.html) | 会议摘要与原文首页 | 讨论概率质量与分类决策。概率校准有独立评价含义；本文没有因此完成校准实验，不把路由后悔下降改称ECE下降或校准改善。 |
| C7 Roberts, D.R.; et al. Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. Ecography, 2017, 40, 913–929. [作者单位原文](https://www.biom.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf/at_download/file)；DOI 10.1111/ecog.02881 | 摘要及结构依赖、分块验证论述 | 2.1摄影者留出及讨论。用于解释分组评价动机，不把本稿一次固定留出称为完成了分块交叉验证，不保证矿山外推。 |
| C8 Owen, A.B.; Eckles, D. Bootstrapping data arrays of arbitrary order. The Annals of Applied Statistics, 2012, 6(3), 895–927. [作者重印本](https://arxiv.org/pdf/1106.2125)；DOI 10.1214/12-AOAS547 | 摘要、引言及交叉因子重加权说明 | 2.6及局限。提醒重复训练与重复图像可能形成交叉依赖；该文关于特定随机效应和均值方差的结论不能直接证明本稿macro F1区间的覆盖率。见第4节。 |

C1、C2增加矿物领域对照；C3、C4、C5定位网络与训练设计；C6–C8补评价边界。全部采用也只是13+8=21篇，不为达到预设数量引入无关研究。其余直接相关条目可在有具体论断需要时加入。

## 3. 角色对比损失的来源边界

这是公式对照，不是新理论贡献，也不需要通过训练验证代数等价。

在固定批次、标签与掩码下，记R9e的逐锚点项为

$$
L_i=-\log\frac{\sum_{p\in P_i}\exp\kappa_{ip}}
{\sum_{a\in P_i\cup N_i}\exp\kappa_{ia}}.
$$

把C5式(3)的分母集合换成同一角色掩码，记作 $L^{in,mask}_i$，则

$$
L^{in,mask}_i=L_i+\log|P_i|,\qquad
\nabla_\theta L^{in,mask}_i=\nabla_\theta L_i.
$$

梯度等价限于相同固定集合、温度、特征归一化和锚点聚合。它不是与C5原完整算法或式(2)的等价。差异应定位为角色关系掩码及联合训练用途；现有去组件消融不证明它优于标准SupCon。

## 4. 统计文献不能替代协议适配

本稿2.6明确记录：先抽取种子，再为每个被抽种子抽取角色内重复图像分组；两个模型共享配对抽样。相同测试图像又在各个种子中重复评价。因而“程序按两层抽样”不能单独证明数据是嵌套层级而非交叉因子。

C8可用于提醒这种区别，但不能仅补一个引文便宣称当前区间具有经证明的95%覆盖率。本轮未审查重采样源码或重算区间，不据此直接判定历史区间错误。文字应维持：协议内的重采样不确定性、仅三个种子、非同时检验、非新矿山保证。若拟声称更强统计保证，应先核对实际抽样单元及估计目标；不自动启动这项工作。

## 5. 三篇保留线索

| 文献 | 已有依据与未解决项 | 处理 |
|---|---|---|
| Bartlett, P.L.; Jordan, M.I.; McAuliffe, J.D. Convexity, Classification, and Risk Bounds. JASA, 2006, 101, 138–156. DOI 10.1198/016214505000000907 | [作者单位技术报告](https://statistics.berkeley.edu/tech-reports/638)为2003版本；检索到2006正式版首页，但出版社页面本轮打开失败。 | 适合作为代理损失与分类风险关系的背景；先核对正式版相关定理条件，不把二分类条件用于认证四角色RSG。未新增至主稿。 |
| Gneiting, T.; Raftery, A.E. Strictly Proper Scoring Rules, Prediction, and Estimation. JASA, 2007, 102, 359–378. DOI 10.1198/016214506000001437 | [作者PDF](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf)的检索内容显示首页、摘要和DOI；本轮全文打开失败。 | 候选用途为区分概率评分和准确率，不由严格适当评分规则推出RSG的软目标BCE与融合NLL等价。保留待核验。 |
| Liao et al. Robust multimodal mineral identification based on a parameter-efficient method. Computers & Geosciences, 2026, 215, 106228. DOI 10.1016/j.cageo.2026.106228 | [出版社条目](https://www.sciencedirect.com/science/article/pii/S0098300426001251)检索内容显示SSF与DMIB处理缺失或错误模态；正文打开失败，完整作者列表未完成核验。 | 作为近期矿物多模态可靠性研究线索，不能仅凭摘要断言与RSG无重叠或建立首创性。当前不加入正式参考文献。 |

本轮以原始论文、会议记录、出版社或作者机构来源为依据；搜索结果中的二级综述站点未用于定稿结论。未获取全文的条目如上显式降级，没有把访问失败包装为全文审阅。

## 6. 拟补英文段落

下列为待整合文字，C1–C8不是可直接提交的文献编号。整合时须按全文首次出现位置重新编号，并同步BibTeX、补充材料和Word。

### 引言末的研究定位

Mineral-image recognition has explored complementary physical attributes [C1] and progressive learning over image granularities [C2]. Here, granularity instead refers to label semantics: mineral-label evidence is aggregated into the same role space as a direct role predictor. Hierarchy-aware classification already uses class relations to shape predictions and error severity [C3]. Learning to defer also studies supervised expert selection, but its downstream deferral decision and consistency conditions differ from our continuous fusion of two internal distributions [C4]. We examine this particular routing objective, not a new general theory of hierarchy or expert selection.

### 2.4.3损失公式后的来源说明

The positive aggregation in R9e is related to the inside-log supervised contrastive formulation analyzed by Khosla et al. [C5]. With identical fixed positive and denominator sets, their positive averaging adds only a parameter-independent log-cardinality term. Our role mask changes which relationships participate; this does not establish a new contrastive principle or superiority over standard SupCon.

### 讨论中的概率与评价边界

Routing regret, classification accuracy and probability calibration answer different questions; calibration is studied explicitly by Guo et al. [C6]. Our routing results do not establish calibration gains. Grouped evaluation is motivated by dependence-aware validation [C7], but photographer holdout remains a within-ecosystem source-transfer test. Repeated seeds and shared test groups also require care about crossed dependence [C8]; the reported intervals describe the archived resampling procedure rather than a proved coverage guarantee for this setting.

## 7. 有限收稿步骤

1. 依据本表选择真正支撑主文论断的候选，删除无实际落点的条目；不把数量作为硬目标。
2. 在引言、2.4.3、2.6和讨论补入精确差异说明，保留RSG推理拓扑未改变、总体分类优势未成立等结论。
3. 统一正文与补充编号；核对完整条目与DOI；重新生成Word后检查参考文献分页和交叉引用。
4. 完成本轮后停止扩展，不因新文献自动追加模型、训练、统计重算或网络筛选。

本轮带来的证据变化是：补齐可引用的研究脉络，并识别对比损失与经典形式的精确关系及统计引用的适用边界。它不能证明更强网络结构创新已经实现；长期目标仍未完成。
