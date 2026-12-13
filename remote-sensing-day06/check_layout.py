from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
from pypdf import PdfReader
import pdfplumber
import json

root = Path(__file__).resolve().parent
qa = root / 'build' / 'qa'
reader = PdfReader(root / 'build' / 'main.pdf')
paths = [qa / f'page-{i:02}.png' for i in range(1, len(reader.pages)+1)]
for start in range(0, len(paths), 9):
    sheet = Image.new('RGB', (1020, 1500), '#e7ebee')
    draw = ImageDraw.Draw(sheet)
    for i, path in enumerate(paths[start:start+9]):
        page = Image.open(path).convert('RGB')
        page.thumbnail((320, 455))
        x, y = (i % 3)*340 + 10, (i // 3)*500 + 30
        sheet.paste(page, (x,y))
        draw.text((x,y-20), f'PDF page {start+i+1}', fill='black')
    sheet.save(qa / f'contact-{start//9+1}.png')

report = {'pages':len(reader.pages), 'empty_pages':[], 'edge_text':[], 'sections':[]}
with pdfplumber.open(root / 'build' / 'main.pdf') as pdf:
    for i,page in enumerate(pdf.pages,1):
        text = page.extract_text() or ''
        if len(text.strip()) < 25:
            report['empty_pages'].append(i)
        for word in page.extract_words():
            if word['x0'] < 35 or word['x1'] > page.width-35 or word['top'] < 22 or word['bottom'] > page.height-22:
                report['edge_text'].append({'page':i,'text':word['text'],'x0':word['x0'],'x1':word['x1']})
        for heading in ['Learning Objectives','Core Physical Principles','Mathematical and Physical','Connections to Remote','Real-World Remote','Key Concepts and','Self-Assessment','Detailed Answers','Further Reading']:
            if heading in text:
                report['sections'].append([i,heading])
        (qa / f'page-{i:02}.txt').write_text(text,encoding='utf-8')
(qa / 'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))
