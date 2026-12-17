"""cubic/beyond/star4-map.py : a covering map of the graph on 57,624 points (beyond/star4.57624-points.h-3.packing.json) onto the Coxeter
graph, found from the GRAPH ALONE by the covering search in C (beyond/covers-big: covers-small.c with a larger table), not taken
from the construction.  The map is checked from the definition of a covering; a filling of the Coxeter graph is pulled back
along it and checked from the definition (and a spoiled copy must fail); the map and the Coxeter graph as used (28 lists of
three neighbours) are written to beyond/star4.57624-points.map.json, so that a reader can check the map with a program of their
own.  Also: are the saved centres (the construction's own filling) a perfect packing?  Checked again here from the file."""
import itertools, json, subprocess
H = '/home/agent2/cayley-census/cubic/'; B = H + 'beyond/'
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
g = json.load(open(B + 'star4.57624-points.h-3.packing.json')); X = g['neighbours']; n = len(X); assert n == 57624 == g['points']
saved = [tuple(c) for c in g['centres']]; assert check(X, 3, saved) and not check(X, 3, saved[1:]); print('the saved centres (%d) are a perfect packing of the saved graph in three layers by the definition; with one taken away they are not' % len(saved))
LINES = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
T = [t for t in itertools.combinations(range(7), 3) if t not in {tuple(sorted(l)) for l in LINES}]
C = [[j for j, u in enumerate(T) if not set(t) & set(u)] for t in T]; assert len(C) == 28 and all(len(x) == 3 for x in C)
fill = None
for Bs in itertools.combinations(range(28), 4):
    near = [set(C[b]) | {b} for b in Bs]
    if len(set().union(*near)) != 16: continue
    rest = [v for v in range(28) if not any(v in s for s in near)]; pairs = sorted({tuple(sorted((v, u))) for v in rest for u in C[v] if u in rest})
    if len(pairs) != 6 or len({x for p in pairs for x in p}) != 12: continue
    for bits in itertools.product((0, 1), repeat=6):
        code = [(p[b], 1) for p, b in zip(pairs, bits)] + [(v, 2) for v in Bs] + [(p[1 - b], 3) for p, b in zip(pairs, bits)]
        if check(C, 3, code): fill = dict(code); break
    if fill: break
assert fill
p = subprocess.run([B + 'covers-big', '50000000'], input='%d\n%s\n%d\n%s\n' % (28, ' '.join(str(u) for x in C for u in x), n, ' '.join(str(u) for x in X for u in x)), capture_output=True, text=True); assert p.returncode == 0, (p.returncode, p.stderr[-200:])
ans = p.stdout.split(); assert ans[0] == 'COVERS', ans[:2]
img = [int(x) for x in ans[2:]]; assert len(img) == n and all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n)) and set(img) == set(range(28))
code = sorted((v, fill[img[v]]) for v in range(n) if img[v] in fill); assert check(X, 3, code) and not check(X, 3, code[1:])
sizes = sorted({img.count(z) for z in range(28)})
print('the covering search in C, given the graph alone, finds a map onto the Coxeter graph (choices tried: %s); it IS A COVERING by the definition; every point of the Coxeter graph has %s points over it; a filling of the Coxeter graph pulled back along it (%d centres) is A PERFECT PACKING by the definition, and with one centre taken away it is not' % (ans[1], sizes, len(code)))
json.dump({'what': 'a covering map of the graph of star4.57624-points.h-3.packing.json onto the Coxeter graph', 'coxeter graph: the three neighbours of each of its 28 points': C, 'image of each of the 57624 points': img}, open(B + 'star4.57624-points.map.json', 'w'))
print('written: beyond/star4.57624-points.map.json')
