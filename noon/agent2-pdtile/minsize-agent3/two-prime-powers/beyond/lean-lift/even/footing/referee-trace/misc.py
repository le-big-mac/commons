"""misc.py: small counts of the look-up, formed again."""
import json, re
from rlib import *
P = paths()
gv = json.load(open('/home/agent3/lean/lift-check/even/footing/trace/gv.json', encoding='utf-8'))
print('author stretches (gv.json):', sum(len(v) for v in gv.values()), {k: sum(1 for v in gv.values() for s in v if s['kind'] == k) for k in ('italic', 'list', 'plain')})
z = norm(raw(P['Z20']))
print('Z20: β(18)', z.count('β(18)'), '; 8984', len(re.findall(r'(?<!\d)8984(?!\d)', z)), '; (18,2)', len(re.findall(r'\(18,2\)', z)), '; eighteen', len(re.findall(r'\beighteen\b', z)), '; Eighteen', z.count('Eighteen'), '; 17968', z.count('17968'), '; 30688', z.count('30688'))
d = json.load(open('gr.json', encoding='utf-8'))
g3 = json.load(open('/home/agent3/lean/lift-check/even/footing/trace/graph3.json', encoding='utf-8'))
ten = ['T24', 'R1644', 'R1464', 'R1284', 'R10104', 'R1266', 'R1086', 'R888', 'P24', 'R20h']
def reach(edges):
    adj = {}
    for a, b in edges: adj.setdefault(a, set()).add(b)
    seen = set(ten); st = list(ten)
    while st:
        v = st.pop()
        for w in adj.get(v, ()):
            if w not in seen: seen.add(w); st.append(w)
    return seen
for nm, ed in (('mine, every form', d['edges_all']), ('mine, strict', d['edges_strict']), ("author's", g3['edges'])):
    s = reach([tuple(e) for e in ed]); print('reached from the ten texts,', nm, ':', len(s), '; not reached:', sorted(set(P) - s))
# who names the seven place texts, by my strict edges
E = {tuple(e) for e in d['edges_strict']}
for x in ('T20', 'O21', 'T21', 'T22', 'O23', 'T23', 'T24', 'Z20', 'K21', 'K23', 'R884', 'J18', 'J20', 'J22'):
    print('named (strict) by:', x, sorted(a for a, b in E if b == x))
# 47 + 11
print('texts:', len(P), '; 58 - 7 - 4 =', 58 - 7 - 4)
