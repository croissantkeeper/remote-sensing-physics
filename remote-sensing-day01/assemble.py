from pathlib import Path
import re

root = Path(__file__).resolve().parent
parts = ['preamble.tex', 'opening.tex', 'core-a.tex', 'core-b.tex', 'cases-answers.tex']
content = []
for p in parts:
    fragment = (root / p).read_text(encoding='utf-8')
    if p in ('core-a.tex', 'core-b.tex'):
        fragment = re.sub(r'p\{(0\.\d+\\textwidth)\}', lambda m: r'>{\raggedright\arraybackslash}p{' + m.group(1) + '}', fragment)
    content.append(fragment)
text = '\n\n'.join(content)
titles = list(re.finditer(r'\\section\{([^{}]+)｜([^{}]+)\}', text))
for match in reversed(titles):
    en, zh = match.groups()
    prefix = '\\clearpage\n' if en not in ('Learning Objectives', 'Prerequisite Review') else '\\Needspace{8\\baselineskip}\n'
    heading = prefix + r'\section[' + en + '｜' + zh + ']{' + en + r'\\[1pt]\large ' + zh + '}'
    text = text[:match.start()] + heading + text[match.end():]
text = text.replace('\\subsection*{例题', '\\Needspace{16\\baselineskip}\n\\subsection*{例题')
text = text.replace('\\subsection{公式总结}', '\\Needspace{12\\baselineskip}\n\\subsection{公式总结}')
text = text.replace('求：\n', '\\Needspace{7\\baselineskip}\n求：\n')
text = text.replace('\\paragraph{图像理解}', '\\Needspace{12\\baselineskip}\n\\paragraph{图像理解}')
reading_title = r'\section[Further Reading｜延伸阅读]{Further Reading\\[1pt]\large 延伸阅读}'
text = text.replace(reading_title, reading_title + '\n\\begingroup\\small\\linespread{1.08}\\selectfont\n')
text = text.replace('\\bigskip\n\\noindent\\rule', '\\Needspace{9\\baselineskip}\n\\bigskip\n\\noindent\\rule')
text += '\n\\endgroup\n\\end{document}\n'
(root / 'main.tex').write_text(text, encoding='utf-8')
print(f'Assembled {len(parts)} fragments; {len(titles)} sections; {len(text):,} characters.')
