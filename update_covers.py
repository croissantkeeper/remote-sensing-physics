from pathlib import Path
import re

root=Path(__file__).resolve().parent
for day in [1,2]:
    p=root/f'remote-sensing-day{day:02}'/'opening.tex'
    text=p.read_text(encoding='utf-8')
    cover,body=text.split(r'\end{titlepage}',1)
    lines=cover.splitlines()
    remove=['A Seven-Day Self-Study Course','中文自学教材','建议学习时间','PHYSICAL PRINCIPLES OF REMOTE SENSING']
    en = {1:r'Electromagnetic Fields,\par Waves and Light',2:r'Interaction of\par Electromagnetic Radiation\par with Matter'}[day]
    zh = {1:'电磁场、波动与光',2:'电磁辐射与物质的相互作用'}[day]
    question = {1:r'什么是电磁辐射？\par 它为什么能够携带远处物体的信息？',2:r'不同材料为什么会以不同方式响应电磁辐射？\par 这些相互作用如何形成可观测的光谱特征？'}[day]
    cover = r'''\begin{titlepage}
\thispagestyle{empty}\setlength{\parindent}{0pt}
\vspace*{28mm}
{\sffamily\bfseries\fontsize{17}{23}\selectfont DAY '''+str(day)+r'''\par}
\vspace{12mm}{\color{CourseBlue}\rule{\textwidth}{1.1pt}\par}
\vspace{14mm}{\sffamily\bfseries\fontsize{27}{35}\selectfont '''+en+r'''\par}
\vspace{12mm}{\heiti\fontsize{24}{33}\selectfont '''+zh+r'''\par}
\vspace{22mm}{\large\bfseries 核心问题\par}
\vspace{5mm}{\large '''+question+r'''\par}
\vfill'''
    p.write_text(cover+'\n'+r'\end{titlepage}'+body,encoding='utf-8')
    p=root/f'remote-sensing-day{day:02}'/'main.tex'
    text=p.read_text(encoding='utf-8').replace('Physical Principles of Remote Sensing: A Seven-Day Self-Study Course / Day '+str(day),'Physical Principles of Remote Sensing / Chapter '+str(day))
    p.write_text(text,encoding='utf-8')
p=root/'remote-sensing-day01'/'preamble.tex'
text=p.read_text(encoding='utf-8').replace('Physical Principles of Remote Sensing: A Seven-Day Self-Study Course / Day 1','Physical Principles of Remote Sensing / Chapter 1')
p.write_text(text,encoding='utf-8')
print('Cleaned both cover sources and shared metadata.')
