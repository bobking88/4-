# 21篇参考文献整合版Word

生成日期：2026-12-03；文档验收完成：2026-12-04。主稿和补充材料由上级目录同名Markdown转换，生成脚本未改。原`word_results_20261202`保留不动。

## 已完成

- 主稿21篇参考文献、24处正文引用，首次出现顺序1–21；补充统一引用19、20。
- 六张主表、四张补充表、八幅图和31组显示公式与上版Word的对应内容静态核对一致。
- 构建身份及可编辑公式计数见`build_evidence.json`；完整修改范围及来源见上级目录`reference_integration_2026-12-03.md`。
- 21条BibTeX已由现有Pandoc解析。Word只读导出为主稿21页、补充4页，PDFium页面PNG已逐页检查；参考文献主表编号1–21，补充列表编号19–20。
- 初次检查发现表2说明跨页，已仅调整六个主表说明段落的分页属性。复查变动的第10、11页，其他23页PNG哈希与已检查版本相同。页面及PDF身份见`layout_evidence.json`。

## 复现排版

使用上级目录原有`typeset_manuscript.py`，将`--source-ref`设为`62676479db861bd05861fa9e39428e42aa92e23e`；链接基准不替代`build_evidence.json`中的Markdown哈希。生成后，对主稿采用以下文档格式调整，保存并更新构建记录中的Word哈希：

```python
document = Document(path_to_manuscript_docx)
for paragraph in document.paragraphs:
    if paragraph.text.startswith("Table "):
        paragraph.paragraph_format.keep_together = True
        paragraph.paragraph_format.keep_with_next = True
document.save(path_to_manuscript_docx)
```

使用既有`render_word_draft.ps1`只读导出，再用`render_pdf_pages.py`生成QA页图。标准LibreOffice渲染环境此前不可用，本轮沿用已验证的Word/PDFium路径；曾发生的审批额度阻塞及恢复记录保留于整合说明。渲染文件留在本地QA目录，不是额外投稿附件。

## 投稿边界

作者、单位、通讯作者及基金信息仍待定。未改变任何实验结果、网络、公式或正式技术报告；参考文献扩充不代表新的网络创新证据。
