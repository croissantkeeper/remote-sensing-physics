# 遥感物理笔记 · Physical Principles of Remote Sensing

**中文** | [English](README.en.md)

遥感物理原理的中文笔记，共七章，从电磁波讲到传感器、数据反演和科研应用。每章提供排好版的 PDF 和完整的 LaTeX 源文件。

## 七章内容

| 章 | 主题 | 涉及知识 | PDF |
| --- | --- | --- | --- |
| 1 | 电磁场、波动与光 | 电荷与电场、磁场、Maxwell 方程组、电磁波传播、波长与频率、相位、干涉、衍射、偏振、光子能量、SAR 相位 | [Chapter 1](chapter-01/Chapter01_Electromagnetic_Fields_Waves_and_Light.pdf) |
| 2 | 电磁辐射与物质的相互作用 | 折射率、Snell 定律、Fresnel 反射、Beer–Lambert 定律、Rayleigh 与 Mie 散射、植被/土壤/水/雪/矿物光谱、NDVI、NDWI | [Chapter 2](chapter-02/Chapter02_Interaction_of_Electromagnetic_Radiation_with_Matter.pdf) |
| 3 | 热辐射与光谱学 | 黑体辐射、Planck 定律、Wien 位移定律、Stefan–Boltzmann 定律、发射率、Kirchhoff 定律、能级跃迁、分子光谱、亮温与地表温度 | [Chapter 3](chapter-03/Chapter03_Thermal_Radiation_and_Spectroscopy.pdf) |
| 4 | 辐射度学、大气效应与辐射传输 | 辐射通量、辐照度、辐亮度、立体角、大气吸收与散射、光学厚度、辐射传输方程、BRDF、TOA 反射率、大气校正、热红外观测方程 | [Chapter 4](chapter-04/Chapter04_Radiometry_Atmospheric_Effects_and_Radiative_Transfer.pdf) |
| 5 | 传感器物理与成像系统 | 探测器与噪声、SNR、量化、PSF 与 GSD、多光谱与高光谱、热红外仪器、SAR、InSAR、LiDAR、轨道与四种分辨率 | [Chapter 5](chapter-05/Chapter05_Sensor_Physics_and_Imaging_Systems.pdf) |
| 6 | 遥感数据、定标与反演 | DN 与辐射定标、产品等级、几何与大气校正、混合像元、正向模型与反演、雅可比矩阵、正则化、机器学习、验证、空间泄漏、误差传播 | [Chapter 6](chapter-06/Chapter06_Remote_Sensing_Data_Calibration_and_Inversion.pdf) |
| 7 | 科学研究中的遥感 | 可观测变量与代理变量、传感器选择流程、光学/热红外/SAR/LiDAR 应用、时间序列与变化检测、传感器速查（Landsat、Sentinel-1/2、MODIS、VIIRS、AVIRIS、EMIT、EnMAP、ECOSTRESS、GEDI、ICESat-2）、论文阅读框架 | [Chapter 7](chapter-07/Chapter07_Remote_Sensing_in_Scientific_Research.pdf) |

## 每章包含

- 本章要点与背景知识
- 核心原理：现象、机制、公式和适用条件
- 例题与推导
- 与遥感观测的联系，以及基于真实传感器和产品的案例
- 常见误解、双语术语表和公式表
- 思考题与题解
- 延伸阅读

第 7 章末尾附全书知识图谱、综合公式表和中英文术语索引，可作为整套笔记的速查页。

## 用法

- **系统阅读**：按第 1 到第 7 章的顺序读，每章开头有前置内容的简短回顾。
- **查询概念或公式**：打开对应章节的 PDF，目录、章节和公式引用都可以点击跳转；也可以从第 7 章的术语索引和公式表入手。
- **做课题或读论文**：从第 7 章的传感器选择流程和论文阅读框架开始，遇到物理细节再回到前面的章节。
- **修改内容**：每章目录中的 `main.tex` 是完整源文件，其余 `.tex` 片段和脚本用于维护。

传感器状态和参数核对至 2026 年 12 月，使用数据时以官方最新说明为准。欢迎提 issue 或 PR。

## 许可证

本仓库的笔记内容采用[知识共享署名 4.0 国际许可协议（CC BY 4.0）](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)发布：可以自由转载、改编，也可以用于商业用途，但需要注明作者、附上本仓库链接，并说明是否做了修改。
