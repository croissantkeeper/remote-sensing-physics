# Day 3 — Thermal Radiation and Spectroscopy

## 文件

- `main.tex`：完整、独立的UTF-8 LaTeX源文件，已内嵌所有正文、公式、表格、引用和五幅矢量图。
- `Day03_Thermal_Radiation_and_Spectroscopy.pdf`：编译后的阅读版。

使用XeLaTeX，在完整TeX Live、MiKTeX或Overleaf中编译两次：

```text
xelatex main.tex
xelatex main.tex
```

依赖与前两章一致：ctexbook、xeCJK、Fandol字体、geometry、amsmath、amssymb、array、booktabs、longtable、tabularx、xcolor、enumitem、fancyhdr、needspace、hyperref。

当前工作区精简TeX环境可设置相邻的补充包：

```powershell
$env:TEXMFHOME = '../_latex-runtime/texmf'
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

## 内容与图示

包含既定11部分、6个完整例题、3个真实产品或数据应用案例、9道自测与全部详细解析。图示为Planck理论计算及明确标注的机制图，不将示意吸收区间冒充HITRAN逐线模拟，也不将太阳与地球的归一化曲线冒充同处实际通量。

`make_figures.py`记录图示模型和设定，`figures/`保存维护片段。`assemble.py`将正文片段与前章共用样式合并为独立的`main.tex`。读者只需`main.tex`，不依赖Python、外部图片或前章文件。

按最新约定删除了封面的非必要副标题和宣传语；前两章同步更新。科学内容保留，参考资料与产品定义在正文中提供可点击链接。
