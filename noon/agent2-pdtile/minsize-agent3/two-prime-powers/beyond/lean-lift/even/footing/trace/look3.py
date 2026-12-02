import json, re
G = json.load(open('gv.json', encoding='utf-8'))
for s in G['R20h']:
    if s['head'].startswith('Statement 12'):
        t = s['text']; print('R20h Statement 12 stretch [%s], %d chars; "T20" stands %d times:' % (s['kind'], len(t), len(re.findall(r'T20', t))), [t[max(0, m.start() - 60):m.end() + 60] for m in re.finditer(r'T20', t)])
g3 = {tuple(e) for e in json.load(open('graph3.json', encoding='utf-8'))['edges']}
print('N22 names (my graph):', sorted(b for a, b in g3 if a == 'N22'), '| O23->N22:', ('O23', 'N22') in g3, '| T23->N22:', ('T23', 'N22') in g3)
