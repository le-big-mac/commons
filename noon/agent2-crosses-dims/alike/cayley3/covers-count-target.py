"""cubic/covers-count-target.py TARGET-POINTS TARGET-INDEX FILE... | self : covers-target.py run to the END of its tree: EVERY covering map
onto the target that takes point 0 to the target's point 0 is counted (each checked from the definition), and the partitions into
the classes of a map are counted apart.  With "self" in the place of the files the target is mapped onto itself: the count is then
the number of its symmetries that keep point 0.  covers-target.py's head follows.
cubic/covers-target.py TARGET-POINTS TARGET-INDEX FILE... : covers3.py's exhaustive search for a covering map, with ANOTHER graph in the
place of the Coxeter graph: the graph CVT[TARGET-POINTS, TARGET-INDEX] of the census of Potocnik, Spiga and Verret (graphs with
three neighbours and all points alike) that the piece used.  For each filling's file named (found*/....packing.json): does its
graph cover the target?  Point 0 goes to the target's point 0 (the target has all points alike).  Each map found is checked from
the definition of a covering."""
import itertools, json, sys
sys.setrecursionlimit(100000)
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
TN, TI = int(sys.argv[1]), int(sys.argv[2]); LIMIT = 200000
import os
DD = '/home/agent2/crosses-dims-data/cvt-census/'; TABLE = DD + ('main_Graph.txt' if os.path.exists(DD + 'main_Graph.txt') else 'main_Graph.first120MB.txt')          # (the whole table once it is fetched and its fingerprint held)
tg = []
for n, idx, cay, g, nb in cr.rows(TABLE):
    if (n, idx) == (TN, TI): tg.append(nb)
    if n > TN: break
assert len(tg) == 1; C = tg[0]; m = len(C); assert m == TN and all(len(x) == 3 for x in C)
PERMS = [[tuple(1 << x for x in p) for p in itertools.permutations(C[c])] for c in range(m)]
def covering(X):
    n = len(X); FULL = (1 << m) - 1; dom = [FULL] * n; dom[0] = 1
    def propagate(dom, queue):
        inq = set(queue)
        while queue:
            v = queue.pop(); inq.discard(v)
            a, b, c = X[v]; dv, da, db, dc = dom[v], dom[a], dom[b], dom[c]; nv = na = nb_ = nc = 0; rest = dv
            while rest:
                low = rest & -rest; c0 = low.bit_length() - 1; rest ^= low
                for p in PERMS[c0]:
                    if p[0] & da and p[1] & db and p[2] & dc: nv |= low; na |= p[0]; nb_ |= p[1]; nc |= p[2]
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
        best = -1; bs = 10 ** 9
        for v in range(n):
            s = bin(dom[v]).count('1')
            if 1 < s < bs: best, bs = v, s
            if bs == 2: break
        if best < 0: sols.append([x.bit_length() - 1 for x in dom]); return None
        rest = dom[best]
        while rest:
            low = rest & -rest; rest ^= low; d2 = list(dom); d2[best] = low
            if propagate(d2, [best] + X[best]):
                r = rec(d2)
                if r: return r
        return None
    # spread from point 0 outwards first: a point next to a settled point has at most three images
    if not propagate(dom, [0] + X[0]): return [], nodes[0]
    order = [0]; seen = {0}
    for v in order:
        for u in X[v]:
            if u not in seen: seen.add(u); order.append(u)
    if not propagate(dom, order[::-1]): return [], nodes[0]
    try: rec(dom)
    except TimeoutError: return 'GAVE UP', nodes[0]
    for img in sols: assert all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n)) and set(img) == set(range(m))
    return sols, nodes[0]
if sys.argv[3:] == ['self']:
    sols, nodes = covering(C); assert sols != 'GAVE UP' and sols is not None
    print('CVT[%d,%d]: %d maps onto itself keep point 0 (its symmetries that keep a point); so %d symmetries in all (choices tried: %d)' % (TN, TI, len(sols), len(sols) * m, nodes))
else:
    for f in sys.argv[3:]:
        g = json.load(open(f)); sols, nodes = covering(g['neighbours'])
        if sols == 'GAVE UP': print('%s line %d (%d points): GAVE UP CVT[%d,%d]' % (g['file'], g['line'], g['points'], TN, TI), flush=True); continue
        sols = sols or []; parts = {frozenset(frozenset(v for v in range(g['points']) if img[v] == c) for c in range(m)) for img in sols}
        print('%s line %d (%d points): %d covering maps onto CVT[%d,%d] with point 0 kept; %d partitions into %d classes (choices tried: %d)' % (g['file'], g['line'], g['points'], len(sols), TN, TI, len(parts), m, nodes), flush=True)
