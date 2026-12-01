# 数据说明与机制图补充版 Word

当前审阅文件为本目录的`manuscript_en.docx`和`supplementary_notes_en.docx`。构建日期2026-12-01，目录名保留2026-11-30修订批次。

| 文件 | 最终页数 | 图 | 表 | 可编辑显示公式 |
|---|---:|---:|---:|---:|
| manuscript_en.docx | 17 | 6 | 6 | 31 |
| supplementary_notes_en.docx | 4 | 0 | 4 | 0 |

正文加入17标签数据清单和T1/T2机制诊断图；网络推理图、训练图及核心公式/短证明仍在正文，较长反例位于同文件Appendix A。补充材料不承担核心理论。样本照片因尚无发表授权暂缓，没有加入本目录或公开稿。

这是A4审阅版，非已投稿稿。作者、单位、通讯作者、基金、冲突及最终作者批准仍待确认。未新增实验，也未修改正式技术报告。旧`word_integrated_20261126`和`word_draft`原样保留为历史。

## 可复现生成

在仓库根目录使用已配置的Python、Pandoc和本机Word；不需要导入模型或训练模块：

```powershell
$PYTHON = 'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe'
$env:PYTHONPATH = (Resolve-Path 'outputs/paper_figure_runtime_20261107').Path
$env:MPLCONFIGDIR = Join-Path (Get-Location) 'outputs/manuscript_dataset_20261130/mpl_cache'
& $PYTHON docs/paper_v1/submission_minerals/build_dataset_materials.py
& $PYTHON docs/paper_v1/submission_minerals/typeset_manuscript.py --pandoc 'D:\anaconda3\Scripts\pandoc.exe' --output-dir docs/paper_v1/submission_minerals/word_dataset_20261130
& $PYTHON docs/paper_v1/submission_minerals/check_integration.py --dataset-revision
& docs/paper_v1/submission_minerals/render_word_draft.ps1 -SourceDirectory docs/paper_v1/submission_minerals/word_dataset_20261130 -OutputDirectory outputs/manuscript_dataset_20261130/render_final
& $PYTHON docs/paper_v1/submission_minerals/render_pdf_pages.py outputs/manuscript_dataset_20261130/render_final
```

绘图仅依赖已归档的CSV均值；表格只计数现有元数据。生成脚本不访问原图、预测张量或权重。Word采用Pandoc原生OMML，所有31组显示公式与源稿逐项对应。文稿重建可能改变Office文件时间和压缩元数据，故应同时检查源稿、公式与表格，而不只比较DOCX二进制。

## 最终核验

全部21页已目视检查；初版短表跨页后进行一次排版修正。最终变化的正文9、10、12、13页重新目视检查，其余页与已检初版PNG哈希一致。图6标题、轴标和图例完整，表1跨页重复表头，表2和6保持整表同页。完整说明见[修订记录](../dataset_revision_record_2026-12-01.md)。

`build_evidence.json`绑定Markdown及Word身份；`static_checks.json`记录31组公式、旧结果表及新数据表等核对。`qa/`内PDF仅用于排版审计，不替代可编辑Word。

| 文件 | SHA-256 |
|---|---|
| manuscript_en.docx | `8d6bf00644f3437f000a03b123e74192799f35bd63455a65f4470eedac25d4e9` |
| supplementary_notes_en.docx | `1a06266510809528978175889089253a073db75d6800c7cb5b44d451f9f88ff8` |
| qa/manuscript_en.pdf | `4b70760adc79109cd9b68bb0ef41e971ded933c9c86bf7e8d6951233f6940295` |
| qa/supplementary_notes_en.pdf | `8d40d43f105fdaa335e7c202308885dc3f23bfbd0d740ff16e1ac1bbfdb2970b` |

本轮观察到主目录正式报告已独立更新，未覆盖它；检查记录明确区分当前主目录版本与工作树归档版本。文稿完善不代表更强网络结构创新或总体分类优势已获验证。
