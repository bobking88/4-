# 可编辑Word论文工作稿

**历史版本提示：** 本目录12+7页文件保留不覆盖。当前审阅入口已迁移到[整合版主文](../word_integrated_20261126/manuscript_en.docx)和[精简补充](../word_integrated_20261126/supplementary_notes_en.docx)，说明见[新版README](../word_integrated_20261126/README.md)。以下构建记录描述历史版本；不要用现已更新的源稿覆盖重建本目录。

本目录由已归档英文正文和补充材料排版而成，来源提交为`8b6434bc881da5849332e4b18ca43cb9768ac1bf`。不替换结题目录中的唯一正式技术报告，不增加实验结果或理论创新主张。

## 文档与状态

| 文档 | 页数 | 显示公式 | 含行内公式的原生数学对象数 | 表格 | 图片 |
|---|---:|---:|---:|---:|---:|
| [英文正文](manuscript_en.docx) | 12 | 15：R1–R12、T1–T3 | 77 | 5 | 4 |
| [英文补充材料](supplementary_notes_en.docx) | 7 | 20：R9a–R9e、S1–S15 | 88 | 4 | 0 |

作者、作者顺序、单位、通讯作者及基金信息由用户确认暂时待定，文内占位不视为已经核准的声明。CRediT、利益冲突、AI辅助详情、数据权限和投稿同意仍须补齐。本目录不是已经提交的稿件，也不代表已满足期刊所有模板和伦理要求。

## 排版处理

- 使用通用A4审阅版式；未冒用期刊官方模板。正文和补充分开，公式为OMML数学对象，不是公式截图。
- 仅在转换副本中去掉首段内部工作说明，保留标题、正文、限制、作者占位与声明内容。原Markdown文稿不变。
- 保留全部公式编号与数学内容；将LaTeX的编号转换为公式中的括号编号，将`+/-`排版为`±`。表中数字未重新计算。
- 四幅既有图原字节嵌入；来源相对链接转换为固定提交的GitHub链接，避免Word依赖本机工作树路径。此为来源链接，不替代独立补充材料或可复现实验数据。
- 表头重复，行内不分页，表头与下一行相连；长说明左对齐。修正了初版表3只有表头留在上一页的问题。

## 构建与核对

[构建身份](build_evidence.json)包含两个Markdown源和两个DOCX的SHA-256、公式编号及对象数。正文源SHA-256为`07fed4b95ff16153b69a1a18a5f19f10e82a8e5695f5c63e7cc96b85c2dce166`；补充源为`35b1a58664c7754d0e3711d1a4a2832685553a45107ad3f2ec9c2ffe4b8db637`。

1. 在沙箱外获准的文档转换进程中，已安装Pandoc 2.12可用，未安装新依赖；BibTeX经正式解析得到13个唯一条目，作者、题名、年份、刊会名与URL字段存在。
2. Pandoc生成的标题样式名和部分空列网格与python-docx默认假设不同；转换脚本据实际文档样式及矩形表格结构兼容处理。两次初始转换错误均属于排版处理，未触及实验代码。
3. 标准`render_docx.py`因PATH中无LibreOffice而失败；使用已安装Microsoft Word只读打开并导出PDF，关闭文档时不保存，再用捆绑PDFium逐页渲染PNG。没有安装或替换Office环境。
4. 已逐页查看最终正文12页、补充7页，未见公式、图表裁切或文字重叠；正文表3标题与表头、数据现在同页。跨页长表重复表头，无行内容被截断。
5. OOXML显示公式编号与源稿逐项匹配，共35个；9张表的行列数与源稿一致，119个含数值单元格（正文92、补充27）的数字序列匹配；4幅图的嵌入SHA-256与源图一致。检查过程曾将绝对值公式的起始竖线误作表行，收紧为完整Markdown表行后通过；没有据此改动源公式。
6. 中文核心稿与主目录、工作树两处正式技术报告的保护哈希均未改变。未读取矿物原图、预测张量、权重或真实fit/stop输入，未训练、模型前向、重算指标或运行科学测试。

最终检查版PDF保存在仓库的`outputs/manuscript_typesetting_20261118/word_pdf_final/`，对应两个同名PDF；PNG只用于本机版面检查，不是论文新实验图。目录名沿用本轮排版开始时的日期，不据此推断历史实验时间。

## 复用方法

从仓库根目录使用捆绑Python运行文稿格式转换（`PANDOC`为现有可用二进制的绝对路径）：

```powershell
& $PYTHON docs/paper_v1/submission_minerals/typeset_manuscript.py --pandoc $PANDOC --output-dir docs/paper_v1/submission_minerals/word_draft
& docs/paper_v1/submission_minerals/render_word_draft.ps1 -OutputDirectory outputs/manuscript_typesetting_20261118/word_pdf_final
& $PYTHON docs/paper_v1/submission_minerals/render_pdf_pages.py outputs/manuscript_typesetting_20261118/word_pdf_final
```

转换脚本固定引用上述来源提交；编辑原文后须有意更新来源身份并重新检查，不把旧哈希当作新文稿证明。构建可能产生不同ZIP元数据，因此不承诺不同机器生成DOCX逐字节相同。最终分页取决于Office与字体环境；本次19页是在当前Word导出中核验的结果。

本轮增强的是已有理论、网络结构及证据的可读性，不是新的科学验证。更强的网络表达力、稳定总体分类优势和工业分选能力仍未建立。
