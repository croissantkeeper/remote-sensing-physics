# Day 5 — Sensor Physics and Imaging Systems

## 交付文件

- `main.tex`：完整 UTF-8 LaTeX 源文件，可独立编译；全部正文、表格、公式和八幅矢量图均已内嵌。
- `Day05_Sensor_Physics_and_Imaging_Systems.pdf`：阅读版。

## 编译

在完整 TeX Live、MiKTeX 或 Overleaf 中选择 XeLaTeX，至少编译两次：

```text
xelatex main.tex
xelatex main.tex
```

沿用已有章节的 ctexbook、Fandol 中文字体、A4 版式及标准依赖，不需要其他章节、Python 或外部图片。当前本机的精简环境可使用：

```powershell
$env:TEXMFHOME = '../_latex-runtime/texmf'
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
```

## 内容

统一 11 部分结构，包含 9 个完整例题、4 个真实仪器应用设计案例、9 道自测及评分要点和常见错误解析。讲解光子预算、噪声与数字化、光学成像、PSF与采样、多光谱/高光谱、热探测、微波与SAR、InSAR、LiDAR、平台轨道和四种分辨率。

八幅矢量示意图覆盖测量链、光学成像、波段组织、热红外观测、SAR几何、合成孔径、LiDAR波形和四种分辨率。图示明确标为概念图或教学模型，未冒充真实仪器数据。

真实参数引用官方资料，教学假设另行标明。文档核对日期 2026-12-13；实际产品的通道可用性、质量、覆盖和版本应以数据元信息为准。

## 维护与检查

正文片段、`figures/`、`make_figures.py`和`assemble.py`用于维护。依次运行两个脚本可重建独立源文件；维护组装器使用第一章公共样式，最终交付的 `main.tex` 不依赖它。

使用 Poppler 渲染页面后，`check_layout.py`通过 Pillow、pypdf、pdfplumber生成联系表、提取页面文字并检查空页和边缘文字。所有编译与检查中间文件位于被忽略的 `build/`。
