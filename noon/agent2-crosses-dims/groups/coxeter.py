# coxeter.py : the Coxeter graph (28 vertices: the 3-subsets of {0,...,6} that are not lines of the Fano plane; two are joined when disjoint)
# and ALL its splittings into classes A, B, H, O with the rule of a perfect code of (graph) x P_3.  The lines: {i+1, i+2, i+4} modulo 7.
import itertools, sys
sys.setrecursionlimit(10000)
LINES = [frozenset(((i + 1) % 7, (i + 2) % 7, (i + 4) % 7)) for i in range(7)]
V = [frozenset(t) for t in itertools.combinations(range(7), 3) if frozenset(t) not in LINES]; ix = {v: i for i, v in enumerate(V)}; n = len(V)
nbr = [[ix[u] for u in V if not (u & v)] for v in V]; assert n == 28 and all(len(r) == 3 for r in nbr)
def girth():
    best = 99
    for s in range(n):
        dist = {s: 0}; par = {s: -1}; q = [s]
        for v in q:
            for w in nbr[v]:
                if w not in dist: dist[w] = dist[v] + 1; par[w] = v; q.append(w)
                elif par[v] != w: best = min(best, dist[v] + dist[w] + 1)
    return best
NEED = {'A': ('B', 'O', 'O'), 'B': ('A', 'O', 'O'), 'H': ('O', 'O', 'O'), 'O': ('A', 'B', 'H')}
sols = []
def fits(col, v):
    need = list(NEED[col[v]])
    for u in nbr[v]:
        if col[u] is not None:
            if col[u] in need: need.remove(col[u])
            else: return False
    return True
def rec(col, seq, ptr):
    while ptr < len(seq) and all(col[u] is not None for u in nbr[seq[ptr]]): ptr += 1
    if ptr == len(seq):
        if all(c is not None for c in col): sols.append(tuple(col))
        return
    v = seq[ptr]; free = [u for u in nbr[v] if col[u] is None]; need = list(NEED[col[v]])
    for u in nbr[v]:
        if col[u] is not None: need.remove(col[u])
    for o in sorted(set(itertools.permutations(need))):
        for u, t in zip(free, o): col[u] = t
        if all(fits(col, u) and all(col[x] is None or fits(col, x) for x in nbr[u]) for u in free):
            seq.extend(free); rec(col, seq, ptr); del seq[len(seq) - len(free):]
        for u in free: col[u] = None
for c0 in 'ABHO':
    col = [None] * n; col[0] = c0; rec(col, [0], 0)
sols = sorted(set(sols))
def check(col):
    code = {(i, {'A': 1, 'H': 2, 'B': 3}[c]) for i, c in enumerate(col) if c != 'O'}
    return all(sum(1 for x in [(i, z)] + [(j, z) for j in nbr[i]] + [(i, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 3] if x in code) == 1 for i in range(n) for z in (1, 2, 3))
assert all(check(c) for c in sols)
print('the Coxeter graph: %d vertices, each with 3 neighbours, girth %d' % (n, girth()))
print('splittings into A, B, H, O with the rule (each a perfect code of the graph times P_3, checked): %d; up to swapping A and B: %d' % (len(sols), len(set(min(c, tuple({'A': 'B', 'B': 'A'}.get(x, x) for x in c)) for c in sols))))
print('class sizes: %s' % sorted(set(tuple(c.count(x) for x in 'ABHO') for c in sols)))
# the H-classes: four triples; what are they in the plane?
def describe(col):
    H = [sorted(V[i]) for i in range(n) if col[i] == 'H']; A = [sorted(V[i]) for i in range(n) if col[i] == 'A']; B = [sorted(V[i]) for i in range(n) if col[i] == 'B']
    return H, A, B
Hs = sorted(set(tuple(sorted(tuple(sorted(V[i])) for i in range(n) if c[i] == 'H')) for c in sols))
print('different H-classes: %d; the first: %s' % (len(Hs), Hs[0]))
pts = [sorted(set(range(7)) - set(x for t in H for x in t)) for H in Hs]; union = [sorted(set(x for t in H for x in t)) for H in Hs]
print('points covered by the four triples of H, for each H-class: %s' % sorted(set(len(u) for u in union)))
cnt = {}
for H in Hs:
    key = tuple(sorted(sum(1 for t in H if p in t) for p in range(7))); cnt[key] = cnt.get(key, 0) + 1
print('how often each point lies in the four triples of H (sorted), and how many H-classes show it: %s' % cnt)
H, A, B = describe(sols[0]); print('one splitting: H = %s; A = %s; B = %s' % (H, A, B))
import json; json.dump({'V': [sorted(v) for v in V], 'sols': [''.join(c) for c in sols]}, open('coxeter.json', 'w'))
