"""cubic/self-covers.py N INDEX : the number of symmetries of the graph CVT[N, INDEX] (census of graphs with three neighbours and all points
alike) that keep point 0: every map of the graph onto itself that carries the three neighbours of each point onto the three
neighbours of its image and keeps point 0, counted by an exhaustive search (a map of a finite connected graph onto itself of this
kind is a symmetry).  The graph has all points alike, so it has N times as many symmetries in all."""
import itertools, os, sys
sys.setrecursionlimit(100000)
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
TN, TI = int(sys.argv[1]), int(sys.argv[2]); DD = '/home/agent2/crosses-dims-data/cvt-census/'; TABLE = DD + ('main_Graph.txt' if os.path.exists(DD + 'main_Graph.txt') else 'main_Graph.first120MB.txt')
C = None
for n, idx, cay, g, nb in cr.rows(TABLE):
    if (n, idx) == (TN, TI): C = nb; girth = g; iscay = cay
    if n > TN: break
assert C is not None; n = len(C); E = {(a, b) for a in range(n) for b in C[a]}
order = [0]; seen = {0}
for v in order:
    for u in C[v]:
        if u not in seen: seen.add(u); order.append(u)
assert len(order) == n; count = [0]
def rec(i, img, used):
    if i == n:
        if all((img[a], img[b]) in E for a, b in E): count[0] += 1
        return
    v = order[i]; cands = None
    for u in C[v]:
        if img[u] >= 0: cands = set(C[img[u]]) if cands is None else cands & set(C[img[u]])
    for c in sorted(cands - used):
        img[v] = c; used.add(c); rec(i + 1, img, used); used.discard(c); img[v] = -1
img = [-1] * n; img[0] = 0; rec(1, img, {0})
print('CVT[%d,%d] (girth %d by the table; marked Cayley: %d): %d symmetries keep point 0; so %d symmetries in all' % (TN, TI, girth, iscay, count[0], count[0] * n))
