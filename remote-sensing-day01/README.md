# Day 1 — Electromagnetic Fields, Waves and Light

## 交付文件

- `main.tex`：完整、独立的 LaTeX 源文件，包含全部正文、公式、表格与引用链接，不依赖其他正文片段或图片。
- `Day01_Electromagnetic_Fields_Waves_and_Light.pdf`：已编译并检查的阅读版。

## 编译

使用 **XeLaTeX**，文件编码为 UTF-8。推荐完整的 TeX Live / MiKTeX，或在 Overleaf 中选择 XeLaTeX 编译器。

```text
xelatex main.tex
xelatex main.tex
```

主要依赖：ctex（及 xeCJK、Fandol 字体）、geometry、amsmath、amssymb、array、booktabs、longtable、tabularx、xcolor、enumitem、fancyhdr、needspace、hyperref。

## 本机精简 TeX 环境

本工作区的本地补充包位于相邻 `_latex-runtime/texmf`。在当前目录运行 PowerShell：

```powershell
$env:TEXMFHOME = '../_latex-runtime/texmf'
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

相对路径可避免旧版 Windows TeX 工具对中文环境变量路径的编码问题。使用完整 TeX 发行版时无需设置此变量。

## 维护文件

`preamble.tex`、`opening.tex`、`core-a.tex`、`core-b.tex`、`cases-answers.tex` 和 `assemble.py` 是维护用源片段与组装脚本。`build/` 保存编译中间文件和页面检查资料。读者只需 `main.tex` 即可编辑、编译；无须运行 Python。

后续章节沿用同样的写作、LaTeX 排版、编译与页面检查流程。
