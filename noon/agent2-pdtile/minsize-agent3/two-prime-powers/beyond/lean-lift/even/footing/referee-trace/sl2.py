"""sl2.py: small counts of the revised text formed again."""
import json
F = '/home/agent3/lean/lift-check/even/footing/'
E = json.load(open(F + 'trace/edges-read.json', encoding='utf-8'))
g3 = json.load(open(F + 'trace/graph3.json', encoding='utf-8')); auth = {tuple(e) for e in g3['edges']}
d2 = json.load(open(F + 'given2.json', encoding='utf-8')); c2 = {(e['from'], e['to']) for e in d2['edges']}
d1 = json.load(open(F + 'given.json', encoding='utf-8')); c1 = {(e['from'], e['to']) for e in d1['edges']}
g = json.load(open('gr.json', encoding='utf-8')); allm = {tuple(e) for e in g['edges_all']}; strict = {tuple(e) for e in g['edges_strict']}
ina = [e for e in E if (e['from'], e['to']) in auth]
print('edges of the file:', len(E), '; in the author graph:', len(ina), '; of these no takings:', sum(e['verdict'] != 'a taking' for e in ina), '; takings not in the author graph:', sum(e['verdict'] == 'a taking' and (e['from'], e['to']) not in auth for e in E))
print('looked up by the author (alone or both):', sum(e['looked_up_by'] in ('both', 'the author') for e in E), '; by the referee (alone or both):', sum(e['looked_up_by'] in ('both', 'the referee') for e in E))
for k in (('O23', 'N22'), ('T23', 'N22'), ('N22', 'O23'), ('N22', 'T23'), ('K21', 'O21'), ('O21', 'K21'), ('K23', 'O23'), ('O23', 'K23'), ('T23', 'O23')):
    print(k, 'author:', k in auth, '; given:', k in c1, '; given2:', k in c2, '; mine all:', k in allm, '; mine strict:', k in strict)
gc = json.load(open('gr_clause.json', encoding='utf-8'))
for k in ('N22>O23', 'N22>T23', 'O21>K21', 'O23>K23'):
    v = gc['ctx'].get(k, []); print(k, len(v))
    for f, kind, head, c in v[:3]: print('   [%s|%s|%s] …%s…' % (f, kind, head[:44], c[:330]))
