"""cubic/covers-count.py : IN HOW MANY WAYS does each filled graph of the census with three neighbours cover the Coxeter graph?
covers3.py's search, run to the END of its tree: every covering map that takes point 0 to Coxeter point 0 is counted (each is checked
from the definition), and the partitions of the points into the 28 classes of a map are counted apart.  The Coxeter graph has 336
symmetries, 12 of them fixing a point (counted here by the same search, as coverings of the Coxeter graph by itself); so a graph
whose coverings with point 0 sent to point 0 number exactly 12 covers the Coxeter graph in ONE way only, up to the Coxeter graph's
own symmetries: one partition into 28 classes, which every symmetry of the graph must then keep.  covers3.py's head follows.
cubic/covers3.py [GAVE-UP-AT] : does each filled graph of the census with three neighbours COVER THE COXETER GRAPH (a map onto its 28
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
    nodes = [0]; sols = []
    def rec(dom):
        nodes[0] += 1
        if nodes[0] > LIMIT: raise TimeoutError
        best = -1; bs = 99
        for v in range(n):
            s = bin(dom[v]).count('1')
            if 1 < s < bs: best, bs = v, s
            if bs == 2: break
        if best < 0: sols.append([x.bit_length() - 1 for x in dom]); return None
        for c0 in range(m):
            if dom[best] >> c0 & 1:
                d2 = list(dom); d2[best] = 1 << c0
                if propagate(d2, [best] + X[best]):
                    r = rec(d2)
                    if r: return r
        return None
    if not propagate(dom, list(range(n))): return [], nodes[0]
    try: rec(dom)
    except TimeoutError: return 'GAVE UP', nodes[0]
    for img in sols: assert all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n)) and set(img) == set(range(m))          # (each checked from the definition of a covering)
    return sols, nodes[0]
own, _ = covering(C, C); assert len(own) == 12 and len({tuple(x) for x in own}) == 12; print('the Coxeter graph covers itself in %d ways with point 0 kept: its symmetries that fix a point' % len(own))
res = []; files = sorted(glob.glob(H + 'found/*.packing.json'), key=lambda f: (json.load(open(f))['points'], json.load(open(f))['line']))
for f in files:
    g = json.load(open(f)); sols, nodes = covering(g['neighbours'], C); assert sols != 'GAVE UP'
    parts = {frozenset(frozenset(v for v in range(g['points']) if img[v] == c) for c in range(28)) for img in sols}; res.append((g['points'], g['line'], len(sols), len(parts)))
    print('%s line %d (%d points): %d covering maps with point 0 kept; %d partitions into 28 classes (choices tried: %d)' % (g['file'], g['line'], g['points'], len(sols), len(parts), nodes), flush=True)
import collections
print('of the %d filled graphs: by the number of covering maps with point 0 kept: %s; by the number of partitions: %s' % (len(res), sorted(collections.Counter(r[2] for r in res).items()), sorted(collections.Counter(r[3] for r in res).items())))
print('graphs with more than one partition: %s' % [(r[0], r[1], r[2], r[3]) for r in res if r[3] != 1])
