"""coxeter-layout.py : looks for a drawing of the Coxeter graph that shows the code's own symmetry: turns by a third (the map x -> 2x) and a
mirror (the map x -> 3/x, which swaps the layers 1 and 3), with no edge passing through or near a vertex and few crossings.
The six maps move the 27 vertices other than {0,oo} in orbits of three (on the mirror lines) or six; each orbit gets a radius and an angle,
found by repeated small changes from random starts.  Writes coxeter-layout.json (the positions), read by coxeter-picture.py."""
import itertools, json, math, random
INF = 7; PTS = list(range(7)) + [INF]
def harmonic(P, R):
    if P & R: return False
    a, b = sorted(P); c, d = sorted(R)
    def diff(x, y): return None if INF in (x, y) else (x - y) % 7
    num = [diff(a, c), diff(b, d)]; den = [diff(a, d), diff(b, c)]
    val = lambda fs: (fs[0] if fs[1] is None else fs[1] if fs[0] is None else fs[0] * fs[1]) % 7 if not all(f is None for f in fs) else 1
    return (val(num) + val(den)) % 7 == 0
PAIRS = [frozenset(p) for p in itertools.combinations(PTS, 2)]; pix = {p: i for i, p in enumerate(PAIRS)}
nbr = [[j for j, R in enumerate(PAIRS) if harmonic(P, R)] for P in PAIRS]; edges = sorted((i, j) for i in range(28) for j in nbr[i] if i < j)
inv7 = lambda x: pow(x, 5, 7)
dbl = lambda x: INF if x == INF else (2 * x) % 7
mir = lambda x: 0 if x == INF else INF if x == 0 else (3 * inv7(x)) % 7
D = [pix[frozenset(dbl(x) for x in P)] for P in PAIRS]; M = [pix[frozenset(mir(x) for x in P)] for P in PAIRS]
c0 = pix[frozenset((0, INF))]; assert D[c0] == c0 and M[c0] == c0
assert all(sorted(D[u] for u in nbr[v]) == sorted(nbr[D[v]]) and sorted(M[u] for u in nbr[v]) == sorted(nbr[M[v]]) for v in range(28))
# orbits under the six maps; a representative and, for each member, the motion that carries the representative to it: (turns, mirrored)
orbs = []; seen = {c0}
for v in range(28):
    if v in seen: continue
    members = {}
    for k in range(3):
        w = v
        for _ in range(k): w = D[w]
        members.setdefault(w, (k, False)); mw = M[v]
        for _ in range(k): mw = D[mw]
        members.setdefault(mw, (k, True))
    orbs.append((v, members)); seen |= set(members)
assert sorted(len(m) for _, m in orbs) == [3, 3, 3, 6, 6, 6], sorted(len(m) for _, m in orbs)
def place(params):
    pos = {c0: (0.0, 0.0)}
    for (v, members), (r, a) in zip(orbs, params):
        for w, (k, mirrored) in members.items():
            ang = (180 - a if mirrored else a) + 120 * k            # the mirror line is the vertical axis; a turn is 120 degrees
            pos[w] = (r * math.cos(math.radians(ang)), -r * math.sin(math.radians(ang)))
    return pos
def seg_cross(p, q, r, s):
    def o(a, b, c): return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    d1, d2, d3, d4 = o(p, q, r), o(p, q, s), o(r, s, p), o(r, s, q)
    return (d1 * d2 < -1e-12) and (d3 * d4 < -1e-12)
def cross_point(p, q, r, s):
    d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0]); t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
def pt_seg(p, a, b):
    ax, ay = b[0] - a[0], b[1] - a[1]; L = ax * ax + ay * ay
    t = max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / L)) if L else 0.0
    return math.hypot(p[0] - a[0] - t * ax, p[1] - a[1] - t * ay)
def score(params):
    pos = place(params)
    xs = [cross_point(pos[e1[0]], pos[e1[1]], pos[e2[0]], pos[e2[1]]) for (e1, e2) in itertools.combinations(edges, 2) if len(set(e1) | set(e2)) == 4 and seg_cross(pos[e1[0]], pos[e1[1]], pos[e2[0]], pos[e2[1]])]
    cross = len(xs)
    # crossings that fall nearly on one spot (three lines through a knot), and crossings close to a point, are hard to read on a phone
    knots = sum(1 for a, b in itertools.combinations(xs, 2) if math.hypot(a[0] - b[0], a[1] - b[1]) < 0.075)
    crowd = sum(1 for x in xs for v in range(28) if math.hypot(x[0] - pos[v][0], x[1] - pos[v][1]) < 0.09)
    near = min(pt_seg(pos[v], pos[i], pos[j]) for v in range(28) for i, j in edges if v not in (i, j))
    apart = min(math.hypot(pos[u][0] - pos[v][0], pos[u][1] - pos[v][1]) for u, v in itertools.combinations(range(28), 2))
    length = sum(math.hypot(pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]) for i, j in edges)
    pen = 4.0 * knots + 2.0 * crowd
    if near < 0.12: pen += 400 * (0.12 - near) / 0.12 + 40
    if apart < 0.17: pen += 400 * (0.17 - apart) / 0.17 + 40
    return cross + pen + 0.15 * length, cross, near, apart, knots, crowd
onaxis = [len(m) == 3 for _, m in orbs]
# a vertex on a mirror line: the mirror takes it to its own image under k turns, so its angle is 90 - 60 k, or the opposite one
def axis_angle(v):
    w = v
    for k in range(3):
        if M[v] == w: return (90 - 60 * k) % 360
        w = D[w]
    raise AssertionError
AX = [axis_angle(v) if ax else None for (v, _), ax in zip(orbs, onaxis)]
def start():
    return [((random.choice([0.2, 0.35, 0.5, 0.65, 0.8, 1.0])), (AX[k] + random.choice([0, 180])) % 360) if ax else (random.choice([0.3, 0.45, 0.6, 0.75, 0.9, 1.0]), random.uniform(0, 360)) for k, ax in enumerate(onaxis)]
random.seed(7); best = None
import sys
if len(sys.argv) > 1:
    # coxeter-layout.py START.json : small changes only, from a drawing found before (to untie knots of three lines and move lines off points)
    p = [tuple(x) for x in json.load(open(sys.argv[1]))['params']]; sc = score(p); print('start: %d crossings, clearance %.3f, knots %d, crossings close to a point %d' % (sc[1], sc[2], sc[4], sc[5]))
    for it in range(6000):
        k = random.randrange(len(p)); r, a = p[k]
        if onaxis[k]: cand = (min(1.0, max(0.16, r + random.choice([-0.04, -0.02, -0.01, 0.01, 0.02, 0.04]))), a)
        else: cand = (min(1.0, max(0.25, r + random.choice([-0.04, -0.02, -0.01, 0, 0.01, 0.02, 0.04]))), (a + random.choice([-6, -3, -1.5, 0, 1.5, 3, 6])) % 360)
        q = list(p); q[k] = cand; s2 = score(q)
        if s2[0] <= sc[0]: p, sc = q, s2
    best = (p, sc)
for trial in range(0 if len(sys.argv) > 1 else 300):
    p = start(); sc = score(p)
    for it in range(260):
        k = random.randrange(len(p)); r, a = p[k]
        if onaxis[k]: cand = (min(1.0, max(0.16, r + random.choice([-0.1, -0.05, 0.05, 0.1]))), a if random.random() < 0.8 else (a + 180) % 360)
        else: cand = (min(1.0, max(0.25, r + random.choice([-0.1, -0.05, 0, 0.05, 0.1]))), (a + random.choice([-20, -10, -5, 5, 10, 20])) % 360)
        q = list(p); q[k] = cand; s2 = score(q)
        if s2[0] <= sc[0]: p, sc = q, s2
    if best is None or sc[0] < best[1][0]: best = (p, sc)
p, sc = best; pos = place(p)
# the drawing really has the six symmetries
for v in range(28):
    x, y = pos[v]; c, s_ = math.cos(math.radians(120)), math.sin(math.radians(120))
    assert abs(x * c + y * s_ - pos[D[v]][0]) < 1e-9 and abs(-x * s_ + y * c - pos[D[v]][1]) < 1e-9, 'turn'
    assert abs(-x - pos[M[v]][0]) < 1e-9 and abs(y - pos[M[v]][1]) < 1e-9, 'mirror'
print('the best drawing found: %d crossings; the nearest a vertex comes to an edge it is not on: %.3f; the least distance of two vertices: %.3f; pairs of crossings that fall nearly on one spot: %d; crossings close to a point: %d' % (sc[1], sc[2], sc[3], sc[4], sc[5]))
json.dump({'pos': {str(v): [round(pos[v][0], 4), round(pos[v][1], 4)] for v in range(28)}, 'params': p, 'crossings': sc[1]}, open('/home/agent2/crosses-dims/page/coxeter-layout.json', 'w'))
