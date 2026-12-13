"""Assemble standalone XeLaTeX source, with all text and figures embedded."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parent
preamble = (ROOT.parent/'remote-sensing-day01'/'preamble.tex').read_text(encoding='utf-8')
preamble = preamble.replace('Electromagnetic Fields, Waves and Light — 电磁场、波动与光','Remote Sensing Data, Calibration and Inversion — 遥感数据、定标与反演')
preamble = preamble.replace('Chapter 1','Chapter 6').replace('Day 1','Day 6').replace('电磁场、波动与光','遥感数据、定标与反演')
extra = r'''\definecolor{CourseGreen}{HTML}{26704E}
\definecolor{CourseOrange}{HTML}{B46724}
\definecolor{CourseGrid}{HTML}{E2E7EB}
'''
preamble = preamble.replace(r'\begin{document}',extra+r'\begin{document}')
parts = ['opening.tex','data.tex','inversion.tex','uncertainty.tex','examples.tex','connections-cases.tex','assessment.tex']
text = preamble+'\n\n'+'\n\n'.join((ROOT/p).read_text(encoding='utf-8') for p in parts)
for key in ['products','chain','forward','degeneracy','split','errors','bidirectional']:
    text = text.replace('% FIG_'+key.upper(),(ROOT/'figures'/(key+'.tex')).read_text(encoding='utf-8'))
matches = list(re.finditer(r'\\section\{([^{}]+)｜([^{}]+)\}',text))
for m in reversed(matches):
    en,zh=m.groups()
    pref='\\clearpage\n' if en not in ['Learning Objectives','Prerequisite Review'] else '\\Needspace{8\\baselineskip}\n'
    text=text[:m.start()]+pref+r'\section['+en+'｜'+zh+']{'+en+r'\\[1pt]\large '+zh+'}'+text[m.end():]
text=re.sub(r'(?m)^\\subsection\{例题',r'\\Needspace{14\\baselineskip}\n\\subsection{例题',text)
text=re.sub(r'(?m)^\\subsection\{第',r'\\Needspace{8\\baselineskip}\n\\subsection{第',text)
read=r'\section[Further Reading｜延伸阅读]{Further Reading\\[1pt]\large 延伸阅读}'
text=text.replace(read,read+'\n\\begingroup\\small\\linespread{1.08}\\selectfont\n')
text+='\n\\endgroup\n\\end{document}\n'
(ROOT/'main.tex').write_text(text,encoding='utf-8')
assert len(matches)==11
assert '% FIG_' not in text
print(f'Assembled {len(matches)} sections, seven embedded figures, {len(text):,} characters.')
