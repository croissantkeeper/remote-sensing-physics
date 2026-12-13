from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent
preamble=(ROOT.parent/'remote-sensing-day01'/'preamble.tex').read_text(encoding='utf-8')
preamble=preamble.replace('Electromagnetic Fields, Waves and Light — 电磁场、波动与光','Interaction of Electromagnetic Radiation with Matter — 电磁辐射与物质的相互作用')
preamble=preamble.replace('Day 1','Day 2').replace('电磁场、波动与光','电磁辐射与物质的相互作用')
preamble=preamble.replace(r'\begin{document}',r'\definecolor{CourseGreen}{HTML}{26704E}'+'\n'+r'\definecolor{CourseOrange}{HTML}{B46724}'+'\n'+r'\definecolor{CourseGrid}{HTML}{E2E7EB}'+'\n'+r'\begin{document}')
parts=['opening.tex','physics.tex','spectra.tex','examples-cases.tex','assessment.tex']
text=preamble+'\n\n'+'\n\n'.join((ROOT/p).read_text(encoding='utf-8') for p in parts)
text=text.replace('这些简单角度关系默认', (ROOT/'figures'/'interface.tex').read_text(encoding='utf-8')+'\n\n这些简单角度关系默认')
for key,name in [('FRESNEL','fresnel'),('BEER','beer'),('SPECTRA','spectra'),('BAND','band')]:
    text=text.replace('% FIG_'+key,(ROOT/'figures'/(name+'.tex')).read_text(encoding='utf-8'))
matches=list(re.finditer(r'\\section\{([^{}]+)｜([^{}]+)\}',text))
for match in reversed(matches):
    en,zh=match.groups()
    prefix='\\clearpage\n' if en not in ['Learning Objectives','Prerequisite Review'] else '\\Needspace{8\\baselineskip}\n'
    title=prefix+r'\section['+en+'｜'+zh+']{'+en+r'\\[1pt]\large '+zh+'}'
    text=text[:match.start()]+title+text[match.end():]
text=re.sub(r'(?m)^\\subsection\{例题',r'\\Needspace{14\\baselineskip}\n\\subsection{例题',text)
# The complete compiled main file contains the preamble and every vector figure.
reading=r'\section[Further Reading｜延伸阅读]{Further Reading\\[1pt]\large 延伸阅读}'
text=text.replace(reading,reading+'\n\\begingroup\\small\\linespread{1.08}\\selectfont\n')
text+='\n\\endgroup\n\\end{document}\n'
(ROOT/'main.tex').write_text(text,encoding='utf-8')
print(f'Assembled {len(matches)} sections; {len(text):,} characters; five embedded vector figures.')
