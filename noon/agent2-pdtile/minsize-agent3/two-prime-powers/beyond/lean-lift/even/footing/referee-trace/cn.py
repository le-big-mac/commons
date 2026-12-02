"""cn.py: how often the texts of statements (2) to (9) name T20, T21, T22 (whole word; anywhere, and inside my Given stretches italic/list/plain)."""
import re, json
from rlib import *
P = paths(); G = json.load(open('gx.json', encoding='utf-8'))
for r in ['R1644', 'R1464', 'R1284', 'R10104', 'R1266', 'R1086', 'R888', 'P24']:
    t = norm(raw(P[r])); g = ' '.join(s['text'] for s in G[r] if s['kind'] != 'clause')
    c = {x: len(re.findall(r'(?<![A-Za-z0-9])' + x + r'(?![A-Za-z0-9])', t)) for x in ('T20', 'T21', 'T22', 'T24', 'O21', 'T23', 'O23', 'Z20', 'T18', 'W18')}
    cg = {x: len(re.findall(r'(?<![A-Za-z0-9])' + x + r'(?![A-Za-z0-9])', g)) for x in ('T20', 'T21', 'T22', 'T24', 'O21', 'T23', 'O23', 'Z20', 'T18', 'W18')}
    print(r, 'anywhere:', c, '| sum T20+T21+T22 =', c['T20'] + c['T21'] + c['T22'], '| in Given stretches:', {k: v for k, v in cg.items() if v}, '| sum =', cg['T20'] + cg['T21'] + cg['T22'])
