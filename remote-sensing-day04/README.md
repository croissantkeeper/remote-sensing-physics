# Day 4 — Radiometry, Atmospheric Effects and Radiative Transfer

## 交付文件

- `main.tex`：UTF-8、可独立编译的完整LaTeX源文件，包含全部正文、公式、表格、链接和6幅矢量图。
- `Day04_Radiometry_Atmospheric_Effects_and_Radiative_Transfer.pdf`：编译阅读版。

## 编译

使用XeLaTeX，在完整TeX Live、MiKTeX或Overleaf中编译两次：

```text
xelatex main.tex
xelatex main.tex
```

依赖与前三章一致：ctexbook、xeCJK、Fandol字体、geometry、amsmath、amssymb、array、booktabs、longtable、tabularx、xcolor、enumitem、fancyhdr、needspace、hyperref。

当前精简TeX环境可使用工作区的本地补充包：

```powershell
$env:TEXMFHOME = '../_latex-runtime/texmf'
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

## 内容与图示

包含统一11部分、7个完整例题、3个真实产品应用案例、9道自测及全部解析。六幅图覆盖辐照度与辐亮度几何、立体角与面积投影、光学厚度与透过率、四项传输过程、BRDF几何及太阳—大气—地表—卫星观测链。图示为明确标注的几何或理论模型，不冒充实测卫星结果。

正文重点区分定义与模型、直接透过与全部辐射、光学厚度与透过率、路径项与乘性衰减、太阳反射模型与热红外传输模型。官方参考资料在正文中提供可点击链接。

## 维护

正文片段、`figures/`、`make_figures.py`与`assemble.py`用于维护；最终`main.tex`不需要外部图片或正文片段，不依赖Python或前章文件。维护脚本引用第一章共用样式，生成后已全部内嵌。
