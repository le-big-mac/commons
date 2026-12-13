"""coxeter-picture.py [LAYOUT] : the picture of the Coxeter graph with its perfect code times a path of three, as SVG.
The graph: the 28 pairs of points of the line over 7 elements with infinity, two pairs joined when harmonic (see groups/pgl7.py).
The code: a vertex carries the number of the layer in which its centre sits (1: the six pairs inside {0,1,2,4}; 3: the six pairs inside the
rest; 2: the pairs {0,oo}, {1,3}, {2,6}, {4,5}); the other twelve vertices carry none.
LAYOUT 'rings' (the default): the vertex {0,oo} in the middle and the others on rings by their distance from it (3, 6, 12 and 6 vertices), turned
so that the map x -> 2x, which keeps the code, is a turn of the picture by a third.  Writes coxeter.svg.json: the vertices (name, class, x, y)
and the edges, from which the page's fold is drawn; and coxeter-look.svg, a stand-alone picture to look at."""
import itertools, json, math, sys
INF = 7; PTS = list(range(7)) + [INF]
def harmonic(P, R):
    if P & R: return False
    a, b = sorted(P); c, d = sorted(R)
    def diff(x, y): return None if INF in (x, y) else (x - y) % 7
    num = [diff(a, c), diff(b, d)]; den = [diff(a, d), diff(b, c)]
    val = lambda fs: (fs[0] if fs[1] is None else fs[1] if fs[0] is None else fs[0] * fs[1]) % 7 if not all(f is None for f in fs) else 1
    return (val(num) + val(den)) % 7 == 0
PAIRS = [frozenset(p) for p in itertools.combinations(PTS, 2)]; pix = {p: i for i, p in enumerate(PAIRS)}
nbr = [[j for j, R in enumerate(PAIRS) if harmonic(P, R)] for P in PAIRS]; assert all(len(r) == 3 for r in nbr)
Q = {0, 1, 2, 4}; Hset = [frozenset(p) for p in ((0, INF), (1, 3), (2, 6), (4, 5))]
cls = lambda P: 'A' if P <= Q else 'B' if not (P & Q) else 'H' if P in Hset else 'O'
name = lambda P: '{%s}' % ', '.join('∞' if x == INF else str(x) for x in sorted(P))
dbl = lambda P: frozenset(INF if x == INF else (2 * x) % 7 for x in P)                 # the map x -> 2x on pairs
c0 = pix[frozenset((0, INF))]; dist = {c0: 0}; q = [c0]
for v in q:
    for w in nbr[v]:
        if w not in dist: dist[w] = dist[v] + 1; q.append(w)
rings = {d: [v for v in range(28) if dist[v] == d] for d in range(5)}; assert [len(rings[d]) for d in range(5)] == [1, 3, 6, 12, 6]
# orbits of x -> 2x on each ring; each orbit of three is placed at angles t, t + 120, t + 240
def orbits(vs):
    left = set(vs); out = []
    while left:
        v = min(left); o = [v]; w = pix[dbl(PAIRS[v])]
        while w != v: o.append(w); w = pix[dbl(PAIRS[w])]
        assert len(o) == 3; out.append(o); left -= set(o)
    return out
pos = {c0: (0.0, 0.0)}; RAD = {1: 0.2, 2: 0.42, 3: 0.72, 4: 1.0}
ang = {}
o1 = orbits(rings[1])[0]
for k, v in enumerate(o1): ang[v] = 90 + 120 * k
def mean_angle(v, known):
    xs = [ang[u] for u in nbr[v] if u in known]
    return math.degrees(math.atan2(sum(math.sin(math.radians(a)) for a in xs), sum(math.cos(math.radians(a)) for a in xs)))
for d in (2, 3, 4):
    obs = orbits(rings[d]); known = set(ang)
    # the angle of an orbit's first vertex: that of its neighbours nearer the middle, pushed apart within the ring
    want = sorted(((mean_angle(o[0], known) % 120, o) for o in obs), key=lambda t: t[0])
    n = len(want); slot = 120.0 / n; base = min(want[0][0], slot / 2)
    # spread the orbits evenly over a third of the ring, keeping their order
    start = (sum(w[0] for w in want) / n) - slot * (n - 1) / 2
    for k, (a, o) in enumerate(want):
        # the orbit's first vertex goes to the slot; follow it back to the real angle's third
        real = mean_angle(o[0], known); third = round((real - (start + slot * k)) / 120.0)
        for j, v in enumerate(o): ang[v] = start + slot * k + 120 * third + 120 * j
for v, a in ang.items(): pos[v] = (RAD[dist[v]] * math.cos(math.radians(a)), -RAD[dist[v]] * math.sin(math.radians(a)))
assert len(pos) == 28
# the positions found by coxeter-layout.py (turns by a third and a mirror; no edge through a vertex) take the place of the rings, if they are there
import os
if os.path.exists('/home/agent2/crosses-dims/page/coxeter-layout.json') and (len(sys.argv) < 2 or sys.argv[1] != 'rings'):
    lay = json.load(open('/home/agent2/crosses-dims/page/coxeter-layout.json'))['pos']; pos = {int(k): tuple(v) for k, v in lay.items()}
# the turn by a third is the map x -> 2x: check it on the positions
for v in range(28):
    w = pix[dbl(PAIRS[v])]; x, y = pos[v]; c, s = math.cos(math.radians(120)), math.sin(math.radians(120)); xr, yr = x * c + y * s, -x * s + y * c
    assert abs(xr - pos[w][0]) < 1e-3 and abs(yr - pos[w][1]) < 1e-3, (v, w)
edges = sorted((i, j) for i in range(28) for j in nbr[i] if i < j); assert len(edges) == 42
data = {'vertices': [{'name': name(PAIRS[v]), 'cls': cls(PAIRS[v]), 'x': round(pos[v][0], 4), 'y': round(pos[v][1], 4)} for v in range(28)], 'edges': edges}
json.dump(data, open('/home/agent2/crosses-dims/page/coxeter.svg.json', 'w'), ensure_ascii=False)
# a stand-alone picture to look at
S = 330; C = S / 2; R = 150; LAY = {'A': '1', 'H': '2', 'B': '3', 'O': ''}
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><rect width="100%%" height="100%%" fill="#fcfcfb"/>' % (S, S, 2 * S, 2 * S)]
for i, j in edges: out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#898781" stroke-width="1.2"/>' % (C + R * pos[i][0], C + R * pos[i][1], C + R * pos[j][0], C + R * pos[j][1]))
for v in range(28):
    c = cls(PAIRS[v]); x, y = C + R * pos[v][0], C + R * pos[v][1]
    if c == 'O': out.append('<circle cx="%.1f" cy="%.1f" r="6" fill="#fcfcfb" stroke="#898781" stroke-width="1.5"/>' % (x, y))
    else: out.append('<circle cx="%.1f" cy="%.1f" r="9.5" fill="#dbe8f9" stroke="#0b0b0b" stroke-width="2"/><text x="%.1f" y="%.1f" font-family="sans-serif" font-size="11" font-weight="600" text-anchor="middle" fill="#0b0b0b">%s</text>' % (x, y, x, y + 4, LAY[c]))
out.append('</svg>'); open('/home/agent2/crosses-dims-scratch/coxeter/coxeter-look.svg', 'w', encoding='utf-8').write('\n'.join(out))
print('coxeter.svg.json: 28 vertices, %d edges; classes %s' % (len(edges), {c: sum(1 for v in data['vertices'] if v['cls'] == c) for c in 'ABHO'}))
