"""cubic/stab-count.py FILE... : for the graph of each filling's file (found*/....packing.json): the number of its symmetries that keep
point 0, by colour refinement (../tables.py: refine, mark) and a search that marks one more point where the refinement leaves
cells of several points, trying every choice on the second side; every map counted is checked to keep every edge.  A Cayley
graph on n points has n times as many symmetries in all.  Also the length of the shortest cycle through point 0."""
import json, sys
sys.path.insert(0, '/home/agent2/cayley-census'); sys.setrecursionlimit(100000)
from tables import refine, mark
def girth0(X):
    dist = {0: 0}; par = {0: -1}; q = [0]; best = 10 ** 9
    for v in q:
        for u in X[v]:
            if u not in dist: dist[u] = dist[v] + 1; par[u] = v; q.append(u)
            elif par[v] != u: best = min(best, dist[u] + dist[v] + 1)
    return best
def count(nbr, ca, cb):
    n = len(nbr); cells_a = {}; cells_b = {}
    for v in range(n): cells_a.setdefault(ca[v], []).append(v); cells_b.setdefault(cb[v], []).append(v)
    if sorted((c, len(x)) for c, x in cells_a.items()) != sorted((c, len(x)) for c, x in cells_b.items()): return 0
    big = sorted((len(x), c) for c, x in cells_a.items() if len(x) > 1)
    if not big:
        phi = [0] * n
        for c, x in cells_a.items(): phi[x[0]] = cells_b[c][0]
        return 1 if all(sorted(phi[u] for u in nbr[v]) == sorted(nbr[phi[v]]) for v in range(n)) else 0
    c = big[0][1]; a = cells_a[c][0]; ca2 = refine(nbr, mark(ca, a))
    return sum(count(nbr, ca2, refine(nbr, mark(cb, b))) for b in cells_b[c])
for f in sys.argv[1:]:
    g = json.load(open(f)); X = g['neighbours']; z = [0] * len(X); c0 = refine(X, mark(z, 0)); k = count(X, c0, c0)
    print('%s line %d (%d points): the shortest cycle through point 0 has %d points; after marking point 0 the refinement leaves %d cells; %d symmetries keep point 0 (so %d in all, the graph being a Cayley graph)' % (g['file'], g['line'], g['points'], girth0(X), len(set(c0)), k, k * len(X)), flush=True)
