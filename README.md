# 遥感物理基础 · Physical Principles of Remote Sensing

从电磁场、物质相互作用、热辐射与辐射传输，到传感器成像、遥感数据定标与反演的中文教材。每章提供完整正文、物理机制、数学推理、适用条件、遥感案例、自测和详细解析。

## 已完成章节

| 章节 | 内容 | 阅读版 | LaTeX 源文件 |
| --- | --- | --- | --- |
| Day 1 | Electromagnetic Fields, Waves and Light · 电磁场、波动与光 | [PDF](remote-sensing-day01/Day01_Electromagnetic_Fields_Waves_and_Light.pdf) | [main.tex](remote-sensing-day01/main.tex) |
| Day 2 | Interaction of Electromagnetic Radiation with Matter · 电磁辐射与物质的相互作用 | [PDF](remote-sensing-day02/Day02_Interaction_of_Electromagnetic_Radiation_with_Matter.pdf) | [main.tex](remote-sensing-day02/main.tex) |
| Day 3 | Thermal Radiation and Spectroscopy · 热辐射与光谱学 | [PDF](remote-sensing-day03/Day03_Thermal_Radiation_and_Spectroscopy.pdf) | [main.tex](remote-sensing-day03/main.tex) |
| Day 4 | Radiometry, Atmospheric Effects and Radiative Transfer · 辐射度学、大气效应与辐射传输 | [PDF](remote-sensing-day04/Day04_Radiometry_Atmospheric_Effects_and_Radiative_Transfer.pdf) | [main.tex](remote-sensing-day04/main.tex) |
| Day 5 | Sensor Physics and Imaging Systems · 传感器物理与成像系统 | [PDF](remote-sensing-day05/Day05_Sensor_Physics_and_Imaging_Systems.pdf) | [main.tex](remote-sensing-day05/main.tex) |
| Day 6 | Remote Sensing Data, Calibration and Inversion · 遥感数据、定标与反演 | [PDF](remote-sensing-day06/Day06_Remote_Sensing_Data_Calibration_and_Inversion.pdf) | [main.tex](remote-sensing-day06/main.tex) |

目前已收录 Day 1–6 的可独立编译 LaTeX 源文件和 PDF。后续章节完成后继续加入。参考资料与产品文档链接保留在各章正文中。

## 编译单章

使用 **XeLaTeX**，源文件编码为 UTF-8。推荐完整 TeX Live、MiKTeX，或在 Overleaf 中选择 XeLaTeX。

进入任意章节目录，运行两次：

```sh
xelatex main.tex
xelatex main.tex
```

每个 `main.tex` 都可独立编译，正文和矢量图已内嵌，不需要其他章节或 Python。

主要 LaTeX 依赖：`ctexbook`、`xeCJK`、Fandol 中文字体、`geometry`、`amsmath`、`amssymb`、`array`、`booktabs`、`longtable`、`tabularx`、`xcolor`、`enumitem`、`fancyhdr`、`needspace`、`hyperref`。

## 文件结构与维护

- `remote-sensing-day01/` 至 `remote-sensing-day06/`：独立源文件、PDF、章节说明、维护用正文片段及图示脚本。
- `figures/`：相应章节的矢量图维护片段。图为理论计算或明确标注的示意，不冒充实测数据。
- `make_figures.py`：重建理论曲线或机制图；只使用 Python 标准库。
- `assemble.py`：将维护片段组装为独立的 `main.tex`。第二章起的维护脚本引用第一章共用排版设置，因此修改片段时应保留完整仓库。
- `check_layout.py`：PDF 页面渲染后的检查与联系表脚本，需要 Pillow、pypdf、pdfplumber；页面 PNG 可用 Poppler 的 `pdftoppm` 生成。
- `update_covers.py`：统一封面。
- [课程排版约定](课程排版约定.md)：后续章节的排版与交付规则。

本地 TeX 运行环境、下载的第三方包、编译缓存和页面检查中间文件不纳入版本控制。章节目录根部的最终 PDF 纳入版本控制，便于直接阅读。
