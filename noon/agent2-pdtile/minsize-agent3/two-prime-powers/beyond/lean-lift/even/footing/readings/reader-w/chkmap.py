"""Reader of the words, round sec49: facts of the picture's data that its WORDS lean on.  Reads only; prints."""
import json, io, os
F = os.path.expanduser('~/lean/lift-check/even/footing/')
D = json.load(io.open(F + 'map-data.json', encoding='utf-8'))
order = D['order']; pos = {r: i for i, r in enumerate(order)}
E = {(e['a'], e['b']) for e in D['edges']}
print('texts', len(order), 'squares', len(D['edges']), 'distinct', len(E))
adj = {}
for a, b in E: adj.setdefault(a, set()).add(b)
def clo(r):
    seen = set(); st = [r]
    while st:
        v = st.pop()
        for w in adj.get(v, ()):
            if w not in seen: seen.add(w); st.append(w)
    return seen
B = clo('J24')
print('behind J24:', len(B - {'J24'}), '; not behind:', sorted(set(order) - B - {'J24'}))
marked = [r for r in order if D['texts'][r]['joined']]
print('marked (diamond):', marked)
print('marked and behind J24 in the picture:', [r for r in marked if r in B])
print('T23 behind J24:', 'T23' in B, '; marked:', D['texts']['T23']['joined'], '; J18 marked:', D['texts']['J18']['joined'])
print('J24 names directly:', len(adj['J24']), sorted(adj['J24'], key=lambda r: pos[r]))
for r in ('T22', 'O23', 'T20', 'T21', 'O21', 'T24', 'T23'):
    print('  named by (in the picture):', r, sorted([a for a, b in E if b == r], key=lambda x: pos[x]))
print('first three came back:', [(r, D['texts'][r]['when']) for r in order[:3]], '; last three:', [(r, D['texts'][r]['when']) for r in order[-3:]])
ab = sorted((a, b) for a, b in E if pos[b] > pos[a])
for a, b in ab: print('  above the diagonal:', a, D['texts'][a]['when'], '->', b, D['texts'][b]['when'])
# the read edges
R = json.load(io.open(F + 'trace/edges-read.json', encoding='utf-8'))
print('read edges', len(R), 'keys of one:', sorted(R[0].keys()))
from collections import Counter
print('verdicts', Counter(x['verdict'] for x in R))
g4 = json.load(io.open(F + 'given4.json', encoding='utf-8'))
T = {t['role'] for t in g4['texts']}
G4 = {(e['from'], e['to']) for e in g4['edges'] if e['to'] in T}
print('given4 edges among the 58:', len(G4))
RT = {(x['from'], x['to']): x['verdict'] for x in R}
in4 = [k for k in RT if k in G4]
print('read edges that are namings of given4:', len(in4), Counter(RT[k] for k in in4))
print('read edges that are squares of the picture:', len([k for k in RT if k in E]), Counter(RT[k] for k in RT if k in E))
print('takings not in given4 (put in):', sorted(k for k in RT if RT[k] == 'a taking' and k not in G4))
print('non-takings in given4 (left out):', sorted((k, RT[k]) for k in RT if RT[k] != 'a taking' and k in G4))
print('squares read by nobody:', len(E) - len([k for k in RT if k in E]))
# the earlier versions and the two instances' graphs
for name in ('given.json', 'given2.json', 'given3.json'):
    g = json.load(io.open(F + name, encoding='utf-8'))
    Gs = {(e['from'], e['to']) for e in g['edges'] if e['to'] in T}
    print(name, 'edges among the 58:', len(Gs), '; in given4 too:', len(Gs & G4), '; given4 only:', len(G4 - Gs), '; this only:', len(Gs - G4))
    if 'texts' in g: print('   stretches+lists:', sum(t.get('given_stretches', 0) + t.get('given_lists', 0) for t in g['texts']))
print('given4 stretches+lists:', sum(t['given_stretches'] + t['given_lists'] for t in g4['texts']))
def load_edges(p):
    g = json.load(io.open(p, encoding='utf-8'))
    if isinstance(g, dict):
        for k in ('edges', 'E', 'graph'):
            if k in g: g = g[k]; break
    out = set()
    if isinstance(g, dict):
        for a, v in g.items():
            if isinstance(v, dict): v = list(v.keys())
            if isinstance(v, list):
                for b in v:
                    if isinstance(b, str): out.add((a, b))
                    elif isinstance(b, (list, tuple)) and b and isinstance(b[0], str): out.add((a, b[0]))
                    elif isinstance(b, dict): out.add((a, b.get('to') or b.get('b')))
    elif isinstance(g, list):
        for e in g:
            if isinstance(e, dict): out.add((e.get('from') or e.get('a'), e.get('to') or e.get('b')))
            elif isinstance(e, (list, tuple)): out.add((e[0], e[1]))
    return out
for nm, p in (('author graph3.json', F + 'trace/graph3.json'), ('referee gr.json', F + 'referee-trace/gr.json')):
    try:
        g = json.load(io.open(p, encoding='utf-8'))
        print(nm, 'type', type(g).__name__, (sorted(g.keys())[:12] if isinstance(g, dict) else len(g)))
        S = {k for k in load_edges(p) if k[0] in T and k[1] in T}
        print('   edges read from it among the 58:', len(S), '; in given4:', len(S & G4), '; given4 only:', len(G4 - S), sorted(G4 - S)[:40])
    except Exception as ex: print(nm, 'could not be read:', repr(ex)[:200])
