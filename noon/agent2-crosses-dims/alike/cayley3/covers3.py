"""cubic/covers3.py [GAVE-UP-AT] : does each filled graph of the census with three neighbours COVER THE COXETER GRAPH (a map onto its 28
points that carries the three neighbours of every point onto the three neighbours of its image, one to one)?  A graph that covers
a filled graph is filled (the filling is pulled back); the question is whether the fillings found here are all of that kind.
The Coxeter graph is built here from the Fano plane (its points are the 28 triples of {0..6} that are not lines; two are joined
when they have no element in common) and held against the copy in the census of Potocnik, Spiga and Verret that the piece used
(CVT[28,6], if that file is at hand): each must cover the other.
The search is that of groups/covers2.py of the piece: every point of the graph keeps the set of Coxeter points still open to it;
the sets are cut down after every choice; point 0 goes to Coxeter point 0 (the Coxeter graph has all points alike).  It is
exhaustive: "does NOT cover" is said only when the whole tree is searched.  The graphs are read from the fillings' files (found/)."""
import glob, itertools, json, os, sys
sys.setrecursionlimit(100000)
H = '/home/agent2/cayley-census/cubic/'; LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
LINES = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
assert all(sum(1 for l in LINES if a in l and b in l) == 1 for a in range(7) for b in range(a + 1, 7))          # a Fano plane: every pair on one line
T = [t for t in itertools.combinations(range(7), 3) if t not in {tuple(sorted(l)) for l in LINES}]; assert len(T) == 28
C = [[j for j, u in enumerate(T) if not set(t) & set(u)] for t in T]; assert all(len(x) == 3 for x in C)
def girth(X):
    best = 10 ** 9
    for s in range(len(X)):
        dist = {s: 0}; par = {s: -1}; q = [s]
        for v in q:
            for u in X[v]:
                if u not in dist: dist[u] = dist[v] + 1; par[u] = v; q.append(u)
                elif par[v] != u: best = min(best, dist[u] + dist[v] + 1)
    return best
assert girth(C) == 7
def covering(X, C):
    n = len(X); m = len(C); FULL = (1 << m) - 1; dom = [FULL] * n; dom[0] = 1
    PERMS = [[tuple(1 << x for x in p) for p in itertools.permutations(C[c])] for c in range(m)]
    def propagate(dom, queue):
        inq = set(queue)
        while queue:
            v = queue.pop(); inq.discard(v)
            a, b, c = X[v]; dv, da, db, dc = dom[v], dom[a], dom[b], dom[c]; nv = na = nb_ = nc = 0
            for c0 in range(m):
                if dv >> c0 & 1:
                    for p in PERMS[c0]:
                        if p[0] & da and p[1] & db and p[2] & dc: nv |= 1 << c0; na |= p[0]; nb_ |= p[1]; nc |= p[2]
            if not nv: return False
            for x, new in ((v, nv), (a, na & da), (b, nb_ & db), (c, nc & dc)):
                if new != dom[x]:
                    dom[x] = new
                    for y in [x] + X[x]:
                        if y not in inq: inq.add(y); queue.append(y)
        return True
    nodes = [0]
    def rec(dom):
        nodes[0] += 1
        if nodes[0] > LIMIT: raise TimeoutError
        best = -1; bs = 99
        for v in range(n):
            s = bin(dom[v]).count('1')
            if 1 < s < bs: best, bs = v, s
            if bs == 2: break
        if best < 0: return dom
        for c0 in range(m):
            if dom[best] >> c0 & 1:
                d2 = list(dom); d2[best] = 1 << c0
                if propagate(d2, [best] + X[best]):
                    r = rec(d2)
                    if r: return r
        return None
    if not propagate(dom, list(range(n))): return None, nodes[0]
    try: r = rec(dom)
    except TimeoutError: return 'GAVE UP', nodes[0]
    if not r: return None, nodes[0]
    img = [x.bit_length() - 1 for x in r]; assert all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n)) and set(img) == set(range(m))          # (checked from the definition of a covering)
    return img, nodes[0]
P = '/home/agent2/crosses-dims-data/cvt-census/main_Graph.first120MB.txt'
if os.path.exists(P):
    sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
    old = [nb for n, idx, cay, g, nb in cr.rows(P) if (n, idx) == (28, 6)]; assert len(old) == 1
    a, _ = covering(old[0], C); b, _ = covering(C, old[0]); assert a and a != 'GAVE UP' and b and b != 'GAVE UP'
    print('the Coxeter graph built here from the Fano plane (28 points, three neighbours, girth 7) and CVT[28,6] of the other census cover each other: the same graph')
else: print('the other census\'s file is not at hand: the Coxeter graph is the one built here from the Fano plane (28 points, three neighbours, girth 7)')
res = {}; files = sorted(glob.glob(H + 'found/*.packing.json'), key=lambda f: (json.load(open(f))['points'], json.load(open(f))['line']))
for f in files:
    g = json.load(open(f)); r, nodes = covering(g['neighbours'], C); word = 'GAVE UP' if r == 'GAVE UP' else ('covers the Coxeter graph' if r else 'does NOT cover it'); res[(g['points'], g['line'])] = word
    print('%s line %d (%d points): %s (choices tried: %d)' % (g['file'], g['line'], g['points'], word, nodes), flush=True)
by = {}
for (n, l), w in res.items(): by.setdefault(n, {}).setdefault(w, 0); by[n][w] += 1
print('of the %d filled graphs: %d cover the Coxeter graph, %d do not, %d not decided; by number of points: %s' % (len(res), sum(1 for r in res.values() if r.startswith('covers')), sum(1 for r in res.values() if 'NOT' in r), sum(1 for r in res.values() if r == 'GAVE UP'), sorted(by.items())))
