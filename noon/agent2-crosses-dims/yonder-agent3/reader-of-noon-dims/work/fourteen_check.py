# fourteen_check.py (the reader's own): the graph on 14 points of section 13, built anew from the recipe in the comment of fourteen.py
# (not by running that program), and the claims about it checked: every point has 3 neighbours; times a path of 3 points, the centres
# (A's in layer 1, H's in layer 2, B's in layer 3) cover every cell exactly once; no 4-cycle through any point.  Then, by my forced-layer
# search on this graph (every first layer, no shift assumed): for which h does graph x path(h) have a perfect packing at all?
import itertools, sys
sys.setrecursionlimit(10000)
V = ['A1', 'A2', 'A3', 'B1', 'B2', 'B3', 'H1', 'H2', 'O1', 'O2', 'O3', 'O4', 'O5', 'O6']
E = [('A1', 'B1'), ('A2', 'B2'), ('A3', 'B3'), ('A1', 'O1'), ('A1', 'O2'), ('A2', 'O3'), ('A2', 'O4'), ('A3', 'O5'), ('A3', 'O6'),
     ('H1', 'O1'), ('H1', 'O3'), ('H1', 'O5'), ('H2', 'O2'), ('H2', 'O4'), ('H2', 'O6'), ('B1', 'O3'), ('B1', 'O6'), ('B2', 'O5'), ('B2', 'O2'), ('B3', 'O1'), ('B3', 'O4')]
assert len(set(frozenset(e) for e in E)) == 21 and set(v for e in E for v in e) == set(V)
adj = {v: set() for v in V}
for a, b in E: adj[a].add(b); adj[b].add(a)
assert all(len(adj[v]) == 3 for v in V)
C = {('A%d' % i, 1) for i in (1, 2, 3)} | {('H1', 2), ('H2', 2)} | {('B%d' % i, 3) for i in (1, 2, 3)}
for v in V:
    for z in (1, 2, 3):
        n = ((v, z) in C) + sum((u, z) in C for u in adj[v]) + ((v, z - 1) in C) + ((v, z + 1) in C); assert n == 1, (v, z, n)
c4 = sum(1 for v in V for a, b in itertools.combinations(sorted(adj[v]), 2) if (adj[a] & adj[b]) - {v})
tri = sum(1 for v in V for a, b in itertools.combinations(sorted(adj[v]), 2) if b in adj[a])
print('14 points, 21 edges, 3 neighbours each; the 8 centres cover each of the 42 cells of graph x path(3) exactly once; 4-cycles through a point, summed over points: %d; triangles: %d' % (c4, tri))
assert c4 == 0
ix = {v: i for i, v in enumerate(V)}; N = 14; full = (1 << N) - 1
nb = [(1 << ix[v]) | sum(1 << ix[u] for u in adj[v]) for v in V]
def cov_of(c):
    cov = 0
    while c:
        low = c & -c; v = low.bit_length() - 1
        if cov & nb[v]: return None
        cov |= nb[v]; c ^= low
    return cov
firsts = []
def rec(c1, cov1, c2, cov2):
    rem = full & ~(cov1 | c2)
    if rem == 0: firsts.append((c1, c2, cov2)); return
    low = rem & -rem; v = low.bit_length() - 1
    if not (nb[v] & cov2) and not (nb[v] & c1): rec(c1, cov1, c2 | low, cov2 | nb[v])
    m = nb[v]; assigned = cov1 | c2
    while m:
        lu = m & -m; u = lu.bit_length() - 1; m ^= lu
        if not (nb[u] & assigned): rec(c1 | lu, cov1 | nb[u], c2, cov2)
rec(0, 0, 0, 0)
found = {}
for c1, c2, cov2 in firsts:
    prev, cur, covc = c1, c2, cov2; z = 2
    if c2 == 0: found[1] = found.get(1, 0) + 1
    while z < 200:
        if prev & covc: break
        nxt = full & ~(prev | covc)
        if nxt == 0: found[z] = found.get(z, 0) + 1
        covn = cov_of(nxt)
        if covn is None: break
        prev, cur, covc = cur, nxt, covn; z += 1
        if prev == 0 and cur == c1: break
print('forced-layer search on this graph: %d first layers; perfect packings of graph x path(h), by h (up to 200): %s' % (len(firsts), dict(sorted(found.items())) or 'none'))
