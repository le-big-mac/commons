# cayley336.py : the three Cayley graphs on 336 vertices that the census search found (CVT[336,234], [336,267], [336,291]): are they the
# Cayley graphs of PGL(2,7) that cover the Coxeter graph?  For every pair (s, u) of coxeter-pairs.py's kind (s an involution, u not; s, u, u^-1
# take the pair {0, infinity} to its three harmonic neighbours; s and u generate PGL(2,7)) the Cayley graph is built and matched, by a search
# for a one-to-one map that keeps edges, against the three census graphs.
import itertools, sys
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
sys.setrecursionlimit(20000)
INF = 7; PTS = list(range(7)) + [INF]; inv7 = lambda x: pow(x, 5, 7)
def mob(a, b, c, d):
    out = []
    for x in PTS:
        num, den = (a, c) if x == INF else ((a * x + b) % 7, (c * x + d) % 7)
        out.append(INF if den == 0 else num * inv7(den) % 7)
    return tuple(out)
G = {}
for a, b, c, d in itertools.product(range(7), repeat=4):
    if (a * d - b * c) % 7 and ((c == 1) or (c == 0 and d == 1)): G[mob(a, b, c, d)] = (a, b, c, d)
els = sorted(G); gix = {g: i for i, g in enumerate(els)}; e = tuple(range(8)); comp = lambda g, s: tuple(g[s[x]] for x in range(8))
def inverse(g):
    r = [0] * 8
    for i, x in enumerate(g): r[x] = i
    return tuple(r)
act = lambda g, P: frozenset(g[x] for x in P); base = frozenset((0, INF)); N0 = sorted(sorted((c, (-c) % 7)) for c in (1, 2, 3))
def cayley(S): return [[gix[comp(g, t)] for t in S] for g in els]
def connected(nbr):
    seen = {0}; todo = [0]
    while todo:
        i = todo.pop()
        for j in nbr[i]:
            if j not in seen: seen.add(j); todo.append(j)
    return len(seen) == len(nbr)
def iso(n1, n2):
    n = len(n1); order = [0]; seen = {0}
    for v in order:
        for u in n1[v]:
            if u not in seen: seen.add(u); order.append(u)
    def rec(m, used, k):
        if k == n: return True
        v = order[k]; cands = None
        for u in n1[v]:
            if u in m: cands = set(n2[m[u]]) if cands is None else cands & set(n2[m[u]])
        for c in (cands if cands is not None else [0]):                      # vertex 0 to vertex 0: both graphs are vertex-transitive
            if c in used: continue
            if sum(1 for u in n1[v] if u in m) != sum(1 for x in n2[c] if x in used): continue
            m[v] = c; used.add(c)
            if rec(m, used, k + 1): return True
            del m[v]; used.discard(c)
        return False
    return rec({}, set(), 0)
def order_of(g):
    k = 1; y = g
    while y != e: y = comp(y, g); k += 1
    return k
census = {idx: nb for n, idx, cay, girth, nb in cr.rows('/home/agent2/crosses-dims-data/cvt-census/main_Graph.first120MB.txt') if n == 336 and idx in (234, 267, 291)}
assert len(census) == 3
pairs = []
for s in els:
    if s == e or comp(s, s) != e: continue
    for u in els:
        ui = inverse(u)
        if u == e or u == ui: continue
        if sorted(sorted(act(t, base)) for t in (s, u, ui)) != N0: continue
        nbr = cayley([s, u, ui])
        if connected(nbr): pairs.append((s, u, nbr))
print('pairs (s, u) that generate PGL(2,7) and take {0, infinity} to its three neighbours: %d' % len(pairs))
match = {}
for s, u, nbr in pairs:
    hit = [idx for idx, cn in sorted(census.items()) if iso(nbr, cn)]
    key = (order_of(u), tuple(hit)); match.setdefault(key, []).append((G[s], G[u]))
for (ou, hit), lst in sorted(match.items()):
    print('u of order %d: %d pairs; their Cayley graph is the census graph %s; for instance s = (%d x + %d)/(%d x + %d), u = (%d x + %d)/(%d x + %d)' % ((ou, len(lst), ', '.join('CVT[336,%d]' % i for i in hit) or 'NONE OF THE THREE') + lst[0][0] + lst[0][1]))
print('census graphs matched: %s of 234, 267, 291' % sorted(set(i for (ou, hit) in match for i in hit)))
