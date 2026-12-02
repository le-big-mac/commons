"""sl.py: second look.  (1) which lines of the revised text stand unchanged from the text as returned; (2) every quotation of the revised text searched in the 58 texts and in the referee's report as saved; (3) flags of the edge file against the graphs."""
import re, io, json
from rlib import *
F = '/home/agent3/lean/lift-check/even/footing/'
new = io.open(F + 'trace/result.as-at-second-look.md', encoding='utf-8').read(); old = io.open(F + 'trace/result.as-returned.md', encoding='utf-8').read()
print('words: new', len(new.split()), '; old', len(old.split()))
oldl = set(l for l in old.split('\n') if l.strip())
nl = [l for l in new.split('\n')]
same = [i + 1 for i, l in enumerate(nl) if l.strip() and l in oldl]; chg = [i + 1 for i, l in enumerate(nl) if l.strip() and l not in oldl]
print('lines unchanged:', len(same), same); print('lines new or changed:', len(chg))
P = paths(); T = {r: norm(raw(p)) for r, p in P.items()}; T['REPORT'] = norm(io.open(F + 'report-referee-trace.md', encoding='utf-8').read())
Q = re.findall(r'«(.*?)»', new, flags=re.S); seen = {}; miss = []
for q in Q:
    qq = norm(q.replace('\\*', '*').replace('\\|', '|')).strip()
    if qq in seen: continue
    seen[qq] = [r for r in T if qq in T[r]]
    if not seen[qq]: miss.append(qq)
print('quotations:', len(Q), '; different:', len(seen), '; not found:', len(miss))
for m in miss: print('  NOT FOUND:', m[:200])
oldq = set(norm(q.replace('\\*', '*')).strip() for q in re.findall(r'«(.*?)»', old, flags=re.S))
print('new quotations (not in the text as returned):', len([q for q in seen if q not in oldq]))
for q in seen:
    if q not in oldq: print('  %-28s | %s' % (' '.join(seen[q])[:28], q[:150] + (' … ' + q[-40:] if len(q) > 200 else q[150:200])))
E = json.load(open(F + 'trace/edges-read.json', encoding='utf-8'))
g3 = json.load(open(F + 'trace/graph3.json', encoding='utf-8')); auth = {tuple(e) for e in g3['edges']}
d2 = json.load(open(F + 'given2.json', encoding='utf-8')); c2 = {(e['from'], e['to']) for e in d2['edges']}
d1 = json.load(open(F + 'given.json', encoding='utf-8')); c1 = {(e['from'], e['to']) for e in d1['edges']}
g = json.load(open('gr.json', encoding='utf-8')); allm = {tuple(e) for e in g['edges_all']}
bad = 0; when = {}
for e in E:
    k = (e['from'], e['to']); ig = e['in_graphs']
    truth = {'author (graph3)': k in auth, 'given.py': k in c1, 'given2.py': k in c2, 'referee (gr.json, every form)': k in allm}
    if ig != truth: bad += 1; print('  FLAGS DIFFER', k, ig, truth)
    when[e['author_looked_it_up']] = when.get(e['author_looked_it_up'], 0) + 1
print('edges with wrong graph flags:', bad); print('author_looked_it_up:', when)
print('before the report:', [e['from'] + '>' + e['to'] for e in E if e['author_looked_it_up'] == 'before the report'])
