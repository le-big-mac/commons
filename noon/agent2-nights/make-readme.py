"""make-readme.py -- README.md from README.src.md: every figure from page/numbers.json, the table of counts from page/chart-table.md, and the
sentences about the third sheet, the referee and the reader from readme-words.json (written when those are known)."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(H, 'README.src.md'), encoding='utf-8').read(); N = json.load(open(os.path.join(H, 'page', 'numbers.json'))); W = json.load(open(os.path.join(H, 'readme-words.json'), encoding='utf-8'))
for k in ('SHEET3', 'SHEET3BRIEF', 'REFEREE', 'REFEREEBRIEF', 'READER'): assert '@@%s@@' % k in s, k; s = s.replace('@@%s@@' % k, W[k])
for key in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', s): assert key in N, key
s = re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), s)
s = s.replace('@@COUNTTABLE@@', open(os.path.join(H, 'page', 'chart-table.md'), encoding='utf-8').read().strip())
left = re.findall(r'@@[A-Za-z0-9:_]+@@', s); assert not left, left
open(os.path.join(H, 'README.md'), 'w', encoding='utf-8').write(s); print('README.md written: %d bytes%s' % (len(s.encode()), '; DRAFT words still in it' if 'DRAFT' in s else ''))
