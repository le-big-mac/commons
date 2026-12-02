"""Reader of the words, round sec49: the picture's squares against the two instances' graphs.  Reads only; prints."""
import json, io, os
F = os.path.expanduser('~/lean/lift-check/even/footing/')
g4 = json.load(io.open(F + 'given4.json', encoding='utf-8')); T = {t['role'] for t in g4['texts']}
G4 = {(e['from'], e['to']) for e in g4['edges'] if e['to'] in T}
D = json.load(io.open(F + 'map-data.json', encoding='utf-8')); E = {(e['a'], e['b']) for e in D['edges']}
gr = json.load(io.open(F + 'referee-trace/gr.json', encoding='utf-8'))
for k in ('edges_all', 'edges_strict'):
    v = gr[k]; print(k, type(v).__name__, len(v), (list(v.items())[:1] if isinstance(v, dict) else v[:2]))
def es(v):
    out = set()
    if isinstance(v, dict):
        for a, bs in v.items():
            if '->' in a or '→' in a:
                x = a.replace('→', '->').split('->'); out.add((x[0].strip(), x[1].strip()))
            elif '|' in a: x = a.split('|'); out.add((x[0], x[1]))
            else:
                for b in (bs.keys() if isinstance(bs, dict) else bs): out.add((a, b if isinstance(b, str) else b[0]))
    else:
        for e in v:
            if isinstance(e, str):
                x = e.replace('→', '->').replace('|', '->').split('->'); out.add((x[0].strip(), x[1].strip()))
            elif isinstance(e, dict): out.add((e.get('from') or e.get('a'), e.get('to') or e.get('b')))
            else: out.add((e[0], e[1]))
    return {k for k in out if k[0] in T and k[1] in T}
RA = es(gr['edges_all']); RS = es(gr['edges_strict'])
g3 = json.load(io.open(F + 'trace/graph3.json', encoding='utf-8'))
print('graph3 edges sample', (g3['edges'][:2] if isinstance(g3['edges'], list) else list(g3['edges'].items())[:1]))
AU = es(g3['edges'])
print('referee all', len(RA), 'strict', len(RS), 'author', len(AU), 'picture', len(E), 'given4', len(G4))
print('squares of the picture in neither instance\'s graph:', sorted(E - RA - AU))
print('squares in the referee\'s widest only (not author):', len((E & RA) - AU), '; in the author\'s only (not referee):', len((E & AU) - RA), '; in both:', len(E & RA & AU))
print('edges of both instances\' graphs that the picture lacks:', len((RA & AU) - E), sorted((RA & AU) - E))
R = json.load(io.open(F + 'trace/edges-read.json', encoding='utf-8')); RT = {(x['from'], x['to']): x['verdict'] for x in R}
print('  of these read in place:', [(k, RT[k]) for k in sorted((RA & AU) - E) if k in RT])
print('  of these NOT read in place:', [k for k in sorted((RA & AU) - E) if k not in RT])
for x in R:
    if (x['from'], x['to']) in (('R16b', 'R16a'), ('R16a', 'R16b')): print(x)
P = json.load(io.open(F + 'trace/places.json', encoding='utf-8'))
print('places.json keys', sorted(P.keys()))
for x in P['places']: print('  ', x['text'], '| values:', x.get('values'), '| reached:', str(x.get('reached_from_J24', x.get('reached')))[:160])
