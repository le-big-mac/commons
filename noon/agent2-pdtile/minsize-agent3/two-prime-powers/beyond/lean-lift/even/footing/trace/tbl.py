import json, sys, re
G = json.load(open('gv.json', encoding='utf-8'))
for X in ('T20', 'T22', 'T21', 'O21', 'T23', 'O23'):
    pat = re.compile(X + r'[^.;]{0,140}\b(?:table|columns?|rows?)\b|\b(?:table|columns?|rows?)\b[^.;]{0,90}' + X + r'(?![0-9A-Za-z])')
    print('=====', X)
    for A, S in G.items():
        if A == X or A in ('J18', 'J20', 'J22', 'J24'): continue
        for s in S:
            for m in pat.finditer(s['text']):
                print('  %s [%s] …%s⟦%s⟧%s…' % (A, 'LIST' if s['kind'] == 'list' else s['head'].replace('[above] ', '^')[:40], s['text'][max(0, m.start() - 40):m.start()], m.group(0), s['text'][m.end():m.end() + 60]))
