"""cubic/source-triples.py N INDEX : for a graph Z = CVT[N, INDEX] of the census of graphs with three neighbours and all points alike, which
groups of its symmetries hold three symmetries that could come from a Cayley graph covering Z?  (coxeter-triples.py asked this of the
Coxeter graph; this program asks it of any graph of that census, and does not list the whole group.)
If a Cayley graph Cay(G, S) with three neighbours covers Z by a map whose classes G permutes, then G acts on Z, and the images of
the three elements of S are three symmetries of Z that (1) take a point v0 to its three neighbours, one each, (2) form a set closed
under inverses, and (3) generate the image of G; so the number of elements of that image divides the number of elements of G.
Here: every symmetry of Z that takes point 0 to a given neighbour (found by an exhaustive search for maps of Z onto itself that
carry the neighbours of each point onto the neighbours of its image; each is checked to be one to one and to keep edges); every
triple of them, one for each neighbour, that is closed under inverses; and the group that each such triple generates (its number
of elements, by closing the triple under products).  Permutations only; no floating point."""
import itertools, os, sys
import numpy as np
sys.setrecursionlimit(100000)
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
TN, TI = int(sys.argv[1]), int(sys.argv[2]); DD = '/home/agent2/crosses-dims-data/cvt-census/'; TABLE = DD + ('main_Graph.txt' if os.path.exists(DD + 'main_Graph.txt') else 'main_Graph.first120MB.txt')
C = None
for n, idx, cay, g, nb in cr.rows(TABLE):
    if (n, idx) == (TN, TI): C = nb
    if n > TN: break
assert C is not None; m = len(C); PERMS = [[tuple(1 << x for x in p) for p in itertools.permutations(C[c])] for c in range(m)]
def maps(img0, limit=2000000):
    """every map of Z onto itself that carries neighbours onto neighbours and takes point 0 to img0"""
    dom = [(1 << m) - 1] * m; dom[0] = 1 << img0; sols = []; nodes = [0]
    def propagate(dom, queue):
        inq = set(queue)
        while queue:
            v = queue.pop(); inq.discard(v)
            a, b, c = C[v]; dv, da, db, dc = dom[v], dom[a], dom[b], dom[c]; nv = na = nb_ = nc = 0; rest = dv
            while rest:
                low = rest & -rest; c0 = low.bit_length() - 1; rest ^= low
                for p in PERMS[c0]:
                    if p[0] & da and p[1] & db and p[2] & dc: nv |= low; na |= p[0]; nb_ |= p[1]; nc |= p[2]
            if not nv: return False
            for x, new in ((v, nv), (a, na & da), (b, nb_ & db), (c, nc & dc)):
                if new != dom[x]:
                    dom[x] = new
                    for y in [x] + C[x]:
                        if y not in inq: inq.add(y); queue.append(y)
        return True
    def rec(dom):
        nodes[0] += 1; assert nodes[0] <= limit
        best = -1; bs = 10 ** 9
        for v in range(m):
            s = bin(dom[v]).count('1')
            if 1 < s < bs: best, bs = v, s
            if bs == 2: break
        if best < 0: sols.append([x.bit_length() - 1 for x in dom]); return
        rest = dom[best]
        while rest:
            low = rest & -rest; rest ^= low; d2 = list(dom); d2[best] = low
            if propagate(d2, [best] + C[best]): rec(d2)
    order = [0]; seen = {0}
    for v in order:
        for u in C[v]:
            if u not in seen: seen.add(u); order.append(u)
    if propagate(dom, [0] + C[0]) and propagate(dom, order[::-1]): rec(dom)
    for img in sols: assert sorted(img) == list(range(m)) and all(sorted(img[u] for u in C[v]) == sorted(C[img[v]]) for v in range(m))          # (one to one, and edges go to edges)
    return [np.array(img, dtype=np.int32) for img in sols]
stab = maps(0); to = {nbh: maps(nbh) for nbh in C[0]}; assert all(len(x) == len(stab) for x in to.values())
ident = np.arange(m, dtype=np.int32); key = lambda p: p.tobytes(); inv = lambda p: np.argsort(p).astype(np.int32); mul = lambda p, q: p[q]          # (mul(p, q): first q, then p)
def generated(gens, cap=10 ** 6):
    G = {key(ident): ident}; frontier = [ident]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = mul(g, s); k = key(h)
                if k not in G: G[k] = h; new.append(h); assert len(G) <= cap
        frontier = new
    return G
n1, n2, n3 = C[0]; found = {}; total = 0
for a in to[n1]:
    for b in to[n2]:
        for c in to[n3]:
            ks = {key(a), key(b), key(c)}
            if {key(inv(a)), key(inv(b)), key(inv(c))} != ks: continue
            total += 1; G = generated([a, b, c]); orbit = {int(g[0]) for g in G.values()}
            k = (len(G), len(orbit) == m, sum(1 for s in (a, b, c) if key(inv(s)) == key(s))); found[k] = found.get(k, 0) + 1
print('CVT[%d,%d]: %d symmetries keep point 0 (so %d in all); %d take point 0 to each given neighbour' % (TN, TI, len(stab), len(stab) * m, len(to[n1])))
print('triples of symmetries, closed under inverses, that take point 0 to its three neighbours, one each: %d' % total)
for k in sorted(found): print('   generating a group of %d elements, %s on the %d points, with %d involutions among the three: %d triples' % (k[0], 'transitive' if k[1] else 'NOT transitive', m, k[2], found[k]))
if not found: print('   none: no Cayley graph with three neighbours covers this graph by a map whose classes its group permutes')
