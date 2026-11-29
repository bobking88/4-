# Minerals 整合版投稿工作稿

本轮始于2026-11-26，2026-11-29归档。本目录是当前英文投稿审阅版本，替代旧`word_draft`作为阅读入口；旧版本保留，不替换中文核心稿或结题正式技术报告。作者信息和投稿声明仍待真实确认，不是已投稿文件。

## 文件

| 文件 | 本机Word页数 | 显示公式 | 全部原生数学对象 | 图 | 表 |
|---|---:|---:|---:|---:|---:|
| [主文稿](manuscript_en.docx) | 15 | 31 | 144 | 5 | 5 |
| [补充材料](supplementary_notes_en.docx) | 4 | 0 | 2 | 0 | 4 |

主文件包括正文、声明、Appendix A及参考文献。核心公式和短证明已在正文，Appendix A不是另投的论文。补充材料只保留开发负结果、历史配置缺口和基线来源。页数是当前通用A4排版结果，不是期刊页数限制，也不代表已经套用官方模板。

## 理论与结构安排

- R1–R12：已有共享骨干、双专家、路由、验证器及损失，配合图1推理结构和图2训练图。
- R8a、R9a–R9e：验证器赔率关系和各损失定义移入正文。
- T1–T8：精确后悔关系、软目标界、局部梯度隔离、熵正则推导、两个KL方向和固定端点容量界限。
- A1–A5：总体BCE与融合NLL不等价的完整反例，放在同文件Appendix A。

这些内容来自已有公式和分析，没有新增有效性实验，也不把经典性质包装为新基础理论。推理拓扑与匹配HRGV相同；稳定总体分类优势和更强网络表达力仍未建立。

## 核对

[构建记录](build_evidence.json)绑定Markdown和DOCX哈希；[静态检查](static_checks.json)核对公式、数值表行、编号、链接及保护文件。15组原正文公式和16组迁移公式数学内容保留，原表数值未重算。31组显示公式均为可编辑OMML对象，非截图。

最终Word只读导出PDF后，主文15页与补充4页均完成逐页视觉检查。修正公式引导文字跨页后，重看全部发生改变的页面，未见公式或图表裁切、文字重叠。跨页表重复表头。页数与排版依赖Word和字体环境。

检查版PDF归档于`outputs/manuscript_integration_20261126/render_final/`；逐页PNG留作本机审阅，不作为新实验图。本文档构建、图形重排和静态核对不导入模型，不读取矿物原图、预测或权重，不运行训练或科学测试。

## 复用

在仓库根目录运行文档工具；`$PYTHON`为捆绑Python，`$PANDOC`为既有Pandoc绝对路径：

```powershell
& $PYTHON docs/paper_v1/submission_minerals/typeset_manuscript.py --pandoc $PANDOC --output-dir docs/paper_v1/submission_minerals/word_integrated_20261126
& docs/paper_v1/submission_minerals/render_word_draft.ps1 -SourceDirectory docs/paper_v1/submission_minerals/word_integrated_20261126 -OutputDirectory outputs/manuscript_integration_20261126/render_final
& $PYTHON docs/paper_v1/submission_minerals/render_pdf_pages.py outputs/manuscript_integration_20261126/render_final
& $PYTHON docs/paper_v1/submission_minerals/check_integration.py
```

Word中的仓库链接使用`codex/theory-aware-report`分支，文档本身另有哈希绑定；分支链接不是历史实验源码身份。实际投稿前应固定公开归档版本。`integrate_20261126.py`是已执行的一次性、输入哈希受限迁移，不要对新源稿重复运行。重新构建DOCX可能改变ZIP元数据，不要求跨机器逐字节相同。

## 尚未解决

作者顺序、单位、通讯作者和基金仍为待定；全体作者同意、CRediT、利益冲突、数据使用权限、AI辅助披露需要核准。部分历史逐次训练配置未找回，按缺失保留，不能用当前默认值填补。本轮是投稿表达整合，不是新的科学验证或录用保证。
