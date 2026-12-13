# Day 2 — Interaction of Electromagnetic Radiation with Matter

完整中文自学教材，沿用第一章版式。包含11个统一部分、7个完整例题、3个真实仪器或研究案例、5幅矢量图、9道自测与详细解析，以及5项延伸阅读资料组。

## 交付

- `main.tex`：UTF-8编码、可独立编译的完整源文件，已内嵌全部正文及矢量图，无须外部图片或正文片段。
- `Day02_Interaction_of_Electromagnetic_Radiation_with_Matter.pdf`：编译后的阅读版。

## 编译

使用XeLaTeX，在完整TeX Live、MiKTeX或Overleaf（选择XeLaTeX）中运行两次：

```text
xelatex main.tex
xelatex main.tex
```

主要依赖与第一章一致：ctexbook、xeCJK、Fandol字体、geometry、amsmath、amssymb、array、booktabs、longtable、tabularx、xcolor、enumitem、fancyhdr、needspace、hyperref。

本工作区精简TeX环境还可在当前目录下使用本地补充包：

```powershell
$env:TEXMFHOME = '../_latex-runtime/texmf'
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

## 图示与数据来源

五幅图为本章原创、可复现的几何或数学教学图：Snell界面几何、Fresnel反射、Beer–Lambert衰减、典型光谱形态示意及宽窄波段平均。`make_figures.py`记录其数学模型和设定参数。光谱形态图明确标为教学模型，不代表实测样品，不能用于定量分类或反演。真实材料及仪器说明通过正文中的USGS、NASA/JPL、Copernicus、SLF及原始论文链接查证。

## 维护与检查

`opening.tex`、`physics.tex`、`spectra.tex`、`examples-cases.tex`、`assessment.tex`是维护用正文片段；`figures/`为图示片段；`assemble.py`将其组装成完整`main.tex`。读者仅需`main.tex`，不必运行Python。维护脚本沿用相邻第一章的排版设置；独立交付文件不依赖第一章。

编译后检查了目录、图表引用、数学表达、页面边界与字体，并渲染全部页面作视觉审查。正文包括吸收与消光、反射功率比例与方向反射因子、Gao与McFeeters型NDWI、NDMI等关键区别。
