# paper-pair.py : two small facts for the paper.  (1) Which graph of the census is the Cayley graph of PGL(2,7) with the paper's steps
# s = (x + 1)/(x - 1), u = (2x + 1)/(x + 3) (g joined to g s, g u, g u^-1)?  (2) Is the census graph CVT[364,77] bipartite (then it cannot cover
# the Coxeter graph: a bipartite graph that covers the Coxeter graph covers its double with 56 vertices, and 56 does not divide 364)?
import itertools, json, sys
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
sys.setrecursionlimit(20000)
INF = 7; PTS = list(range(7)) + [INF]; inv7 = lambda x: pow(x, 5, 7)
def mob(a, b, c, d):
    out = []
    for x in PTS:
        num, den = (a, c) if x == INF else ((a * x + b) % 7, (c * x + d) % 7)
        out.append(INF if den == 0 else num * inv7(den) % 7)
    return tuple(out)
els = sorted(set(mob(a, b, c, d) for a, b, c, d in itertools.product(range(7), repeat=4) if (a * d - b * c) % 7)); gix = {g: i for i, g in enumerate(els)}; e = tuple(range(8))
comp = lambda g, s: tuple(g[s[x]] for x in range(8))
s = mob(1, 1, 1, 6); u = mob(2, 1, 1, 3); ui = next(g for g in els if comp(g, u) == e); X = [[gix[comp(g, t)] for t in (s, u, ui)] for g in els]
def iso(n1, n2):
    n = len(n1); order = [0]; seen = {0}
    for v in order:
        for w in n1[v]:
            if w not in seen: seen.add(w); order.append(w)
    def rec(m, used, k):
        if k == n: return True
        v = order[k]; cands = None
        for w in n1[v]:
            if w in m: cands = set(n2[m[w]]) if cands is None else cands & set(n2[m[w]])
        for c in (cands if cands is not None else [0]):
            if c in used or sum(1 for w in n1[v] if w in m) != sum(1 for x in n2[c] if x in used): continue
            m[v] = c; used.add(c)
            if rec(m, used, k + 1): return True
            del m[v]; used.discard(c)
        return False
    return rec({}, set(), 0)
def bipartite(nbr):
    side = {0: 0}; q = [0]
    for v in q:
        for w in nbr[v]:
            if w not in side: side[w] = 1 - side[v]; q.append(w)
            elif side[w] == side[v]: return False
    return len(side) == len(nbr)
census = {(n, idx): nb for n, idx, cay, girth, nb in cr.rows('/home/agent2/crosses-dims-data/cvt-census/main_Graph.first120MB.txt') if (n, idx) in ((336, 234), (336, 267), (336, 291), (364, 77), (28, 6), (56, 15))}
print('the paper\'s Cayley graph (s = (x+1)/(x-1), u = (2x+1)/(x+3)) is the census graph: %s' % ', '.join('CVT[%d,%d]' % k for k in sorted(census) if k[0] == 336 and iso(X, census[k])))
print('CVT[364,77] is bipartite: %s; CVT[28,6] (the Coxeter graph) is bipartite: %s; CVT[56,15] is bipartite: %s; 364 = 6 * 56 + %d' % (bipartite(census[(364, 77)]), bipartite(census[(28, 6)]), bipartite(census[(56, 15)]), 364 % 56))
# CVT[56,15] is the bipartite double of the Coxeter graph: vertices (v, 0), (v, 1), with (v, i) joined to (w, 1 - i) for w a neighbour of v
C = census[(28, 6)]; dbl = [[(w + 28 * (1 - i)) for w in C[v]] for i in (0, 1) for v in range(28)]
print('the bipartite double of the Coxeter graph (56 vertices) is the census graph CVT[56,15]: %s' % iso(dbl, census[(56, 15)]))
