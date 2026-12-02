# 混淆矩阵与机制消融修订记录

## 范围与状态

依据用户“按照你的建议修改”，仅将已有混淆矩阵和RSG机制消融结果整合进英文投稿稿。沿用收稿路线，不重开网络筛选，不追加实验，不读取照片、逐图预测或模型权重，不修改中文核心稿及正式技术报告。

输入文稿提交：`dd14c6d0d929854fe0254c06c1be961b1bbe1bd6`。
当前状态：源稿、新图、Word和最终排版核对完成；GitHub同步身份以包含本记录的提交及远端回读为准。该归档只涉及论文呈现，不是网络创新有效性的新证据。

## 正文修改

1. 新图6：固定划分和摄影者留出两种协议的HRGV/RSG混淆矩阵，2×2面板。每个种子先按真实类别归一化，再平均三个种子；固定色标0–100%，全部单元标注。固定协议种子20260727/28/29，摄影者留出20260727/29/30，未使用后者的20260728开发试验。
2. 新图7：硬目标、去间隔权重、梯度耦合三项RSG替换，对比完整RSG。分别显示路由后悔nat与最终Macro F1百分点差，直接沿用已有95%配对区间。未重新bootstrap。
3. 表6仍为HRGV组件消融，不与RSG训练机制消融混同。旧图6（T1/T2分层诊断）顺延为图8，正文引用和图注同步。
4. §3.3增加误判方向分析，§3.4补齐三项Macro F1效应及区间，并将图7与R11–R12、T2–T5相应性质联系起来。
5. 修正排版脚本的图注识别：只匹配“Figure 数字. ”，不把“Figure 6 shows…”等正文缩成9pt。

## 主张边界

- 软目标替换成硬目标使路由后悔增加0.0194 nat，现有区间不跨零。
- 去间隔权重未建立稳定收益或损害；梯度耦合的路由后悔反而更低。
- 三项Macro F1差的区间都跨零，不能称所有模块均有显著分类收益。
- 摄影者留出中，RSG的金属干扰误入目标比例更高；图6如实显示。
- 这些图是已完成结果的呈现，不是新增实验，也不证明更强网络表达力或新的基础理论。总体分类优势仍未成立。

## 输入及复现

绘图脚本：[build_result_figures.py](build_result_figures.py)。
图形规格：[figure_contract.md](results_materials_20261202/figure_contract.md)。
来源身份：[source_evidence.json](results_materials_20261202/source_evidence.json)。

只读12份已保存混淆矩阵、3份配对效应JSON和1份分析清单。输出3份CSV（192个原始计数单元、64个均值单元、6个效应及区间）与两图PNG/PDF/SVG。输入和输出均登记SHA-256，未复制原始照片。

使用既有Python/matplotlib环境执行：

```powershell
$env:PYTHONPATH=(Resolve-Path 'outputs/paper_figure_runtime_20261107').Path
$env:MPLCONFIGDIR=Join-Path (Get-Location) 'outputs/manuscript_results_20261202/mpl_cache'
& $BundledPython docs/paper_v1/submission_minerals/build_result_figures.py
& $BundledPython docs/paper_v1/submission_minerals/typeset_manuscript.py --pandoc 'D:/anaconda3/Scripts/pandoc.exe' --output-dir docs/paper_v1/submission_minerals/word_results_20261202
& $BundledPython docs/paper_v1/submission_minerals/check_integration.py --results-revision
```

`$BundledPython`由桌面依赖定位器提供。matplotlib为3.10.7；没有安装新依赖，也未导入训练项目模块。

## 核验

静态检查核对：16个输入哈希、9个绘图输出哈希；四面板的准确率、目标召回及两种干扰率与表3–4相符；6个效应及区间与既有JSON一致。原有25行结果表、31组显示公式、13篇引用、数据表19行保留；主稿8图6表，补充4表。

初次渲染为主稿19页、补充4页，全部逐页查看，新增图没有截断或重叠。检查发现上述图注误识别，另校正图7软目标对应公式为T2、T4–T5，隔离性质对应T3。修正后重建Word，静态检查通过。

最终只读导出曾被自动审批服务额度检查拦截，未执行；用户恢复继续后经原审批通道成功导出，没有绕过审批。最终仍为19+4页：主稿第5、12、15页变化，均重新查看；其他16页及补充4页PNG与已逐页查看的首轮逐字节相同。没有图注分离、公式裁切或表格重叠。最终PDF及核验说明位于[QA目录](word_results_20261202/qa/README.md)。

正式报告归档副本和中文核心稿哈希未变。主目录正式报告已独立变更的副本保持原状，未用旧归档覆盖。

提交范围仅为本次论文源稿、绘图脚本及聚合数据、新图、排版与核对脚本、新Word与QA归档；不纳入其他工作树改动。不增加科学实验。
