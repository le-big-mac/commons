"""cubic/self-maps.py FILE... : for the graph of each filling's file (found*/....packing.json): the number of its symmetries that keep point 0,
by an exhaustive search for maps of the graph onto itself that carry the three neighbours of each point onto the three neighbours
of its image and keep point 0 (each checked to be one to one and to keep edges).  A Cayley graph on n points has n times as many
symmetries in all.  Also its girth (the shortest cycle through point 0, which is the girth when all points are alike)."""
import itertools, json, sys
sys.setrecursionlimit(100000)
def girth0(X):
    dist = {0: 0}; par = {0: -1}; q = [0]; best = 10 ** 9
    for v in q:
        for u in X[v]:
            if u not in dist: dist[u] = dist[v] + 1; par[u] = v; q.append(u)
            elif par[v] != u: best = min(best, dist[u] + dist[v] + 1)
    return best
def maps(C, limit=2000000):
    m = len(C); PERMS = [[tuple(1 << x for x in p) for p in itertools.permutations(C[c])] for c in range(m)]
    dom = [(1 << m) - 1] * m; dom[0] = 1; sols = []; nodes = [0]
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
    for img in sols: assert sorted(img) == list(range(m)) and all(sorted(img[u] for u in C[v]) == sorted(C[img[v]]) for v in range(m))
    return sols
for f in sys.argv[1:]:
    g = json.load(open(f)); C = g['neighbours']; s = maps(C)
    print('%s line %d (%d points): girth %d; %d symmetries keep point 0 (so %d in all, the graph being a Cayley graph)' % (g['file'], g['line'], g['points'], girth0(C), len(s), len(s) * len(C)), flush=True)
