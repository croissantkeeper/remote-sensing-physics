# Day 6 — Remote Sensing Data, Calibration and Inversion

## 交付文件

- `main.tex`：完整、可独立编译的 UTF-8 LaTeX 源文件，已内嵌全部正文、公式、表格与七幅矢量图。
- `Day06_Remote_Sensing_Data_Calibration_and_Inversion.pdf`：阅读版。

## 编译

在完整 TeX Live、MiKTeX 或 Overleaf 中选择 XeLaTeX，连续编译两次：

```text
xelatex main.tex
xelatex main.tex
```

沿用前四章的 ctexbook、Fandol 字体、A4 版式和依赖包，不需要外部图片、Python 或其他章节文件。

当前精简 TeX 环境的本地编译方式：

```powershell
$env:TEXMFHOME = '../_latex-runtime/texmf'
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
```

## 内容

包含统一 11 部分结构、8 个完整例题、3 个真实仪器与产品的应用设计案例、9 道自测和详细解析。涵盖数字化、定标、产品层次、大气与几何校正、空间采样、正向模型、反演可辨识性、雅可比、正则化、经验估计与机器学习、分类、独立验证及不确定性。

七幅图为产品等级、处理链、正向与逆向求解、等观测曲线、空间验证划分、误差传递、状态—观测—反演双向流程。均明确标为示意或教学模型，不冒充实际卫星实验结果。

官方产品文档及研究原文链接在正文中保留。真实产品参数与教学算例严格分开；文档核对日期为 2026-12-13，实际使用以对应下载版本的元数据与质量说明为准。

## 维护与版面检查

正文片段、`figures/`、`make_figures.py`、`assemble.py`用于维护。重建时依次运行两个脚本；组装脚本引用第一章公共样式，最终 `main.tex` 已完全独立。

`check_layout.py`使用 Pillow、pypdf、pdfplumber，读取 `build/main.pdf` 和 Poppler 渲染到 `build/qa/` 的 `page-*.png`，生成联系表与页面边缘/空页检查报告。检查中间文件留在被忽略的 `build/` 中。
