"""bigx.py -- X(G) from its definition ((1/2) sum of f(Y) z(M) over the bad (Y, M)) against W_3(G), exact integers,
on the odd primes up to PMAX, for graphs by kind.   usage: bigx.py PMAX SECONDS SEED"""
import sys, random, itertools, time
from fractions import Fraction as Fr
PMAX, secs, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
V = [p for p in range(3, PMAX + 1, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]; n = len(V); full = (1 << n) - 1
def popc(x): return bin(x).count("1")
# z(M): coefficient of x^(sum M) in prod (1 + x^(2p)) = number of sign choices with sum 0; halved
poly = [1] * (1 << n); ssum = [0] * (1 << n); z = {}
for M in range(1, 1 << n):
    low = M & -M; v = low.bit_length() - 1
    poly[M] = poly[M ^ low] * (1 + (1 << (32 * V[v]))); ssum[M] = ssum[M ^ low] + V[v]
    if popc(M) >= 4 and popc(M) % 2 == 0:
        c = (poly[M] >> (16 * ssum[M])) & 0xFFFF
        if c: z[M] = c // 2
del poly
S = sum(p - 2 for p in V)
fY = [0] * (1 << n); fY[0] = 1 << S
for Y in range(1, 1 << n):
    low = Y & -Y; v = low.bit_length() - 1
    fY[Y] = fY[Y ^ low] >> (V[v] - 2)
above = [full & ~((1 << (v + 1)) - 1) for v in range(n)]
Ms = sorted(z)
comp_subs = {}
def subs_of(C):
    r = []; s = C
    while True:
        r.append(s)
        if s == 0: break
        s = (s - 1) & C
    return r
print("odd primes up to", PMAX, ":", n, "primes ; sets with a relation:", len(z), "; relations:", sum(z.values()), "; largest z:", max(z.values()), flush=True)
def XW3(adj):
    ind = [True] * (1 << n)
    for Y in range(1, 1 << n):
        low = Y & -Y; v = low.bit_length() - 1
        ind[Y] = ind[Y ^ low] and not (adj[v] & Y)
    x1 = x2 = 0
    for M in Ms:
        wc = 0
        for w in range(n):
            if (M >> w) & 1: continue
            Ma = M & above[w]
            if (adj[w] & Ma) and popc(Ma) >= 2: wc |= 1 << w
        zz = z[M]
        for Cc in subs_of(full & ~M):
            Y = M | Cc
            if not ind[Y]: x1 += zz * fY[Y]
            elif wc & ~Y: x2 += zz * fY[Y]
    W3 = 0
    for T in itertools.combinations(range(n), 3):
        m = (1 << T[0]) | (1 << T[1]) | (1 << T[2])
        if not ind[m]: W3 += fY[m]
    return x1, x2, 2 * W3          # X = (x1 + x2)/2 ; compare (x1 + x2) with 2 W3
def mk(edges):
    adj = [0] * n
    for a, b in edges: adj[a] |= 1 << b; adj[b] |= 1 << a
    return adj
allpairs = list(itertools.combinations(range(n), 2))
def graphs():
    for e in allpairs: yield "single edge", [e]
    yield "complete graph", allpairs
    for e in allpairs[:12] + rng.sample(allpairs, 8): yield "complete graph minus one edge", [x for x in allpairs if x != e]
    for c in range(n): yield "full star", [(min(c, v), max(c, v)) for v in range(n) if v != c]
    for a in range(n - 1): yield "path/twin edges", [(i, i + 1) for i in range(a, n - 1)]
    while True:
        k = rng.choice(["star", "bipartite", "random", "random", "two disjoint edges", "edges at 3", "matching"])
        if k == "star":
            c = rng.randrange(n); lv = [v for v in range(n) if v != c and rng.random() < 0.5]
            if lv: yield "partial star", [(min(c, v), max(c, v)) for v in lv]
        elif k == "bipartite":
            side = [rng.random() < 0.5 for _ in range(n)]
            ed = [(a, b) for a, b in allpairs if side[a] != side[b]]
            if ed: yield "complete bipartite", ed
        elif k == "random":
            pr = rng.choice([0.05, 0.1, 0.2, 0.4, 0.6, 0.85])
            ed = [e for e in allpairs if rng.random() < pr]
            if ed: yield "random", ed
        elif k == "two disjoint edges":
            a, b, c, d = rng.sample(range(n), 4); yield "two disjoint edges", [(min(a, b), max(a, b)), (min(c, d), max(c, d))]
        elif k == "edges at 3":
            lv = [v for v in range(1, n) if rng.random() < 0.6]; ed = [(0, v) for v in lv] + [e for e in allpairs if e[0] > 0 and rng.random() < 0.1]
            if ed: yield "edges at 3 and a few others", ed
        else:
            vs = list(range(n)); rng.shuffle(vs); m = rng.randint(2, n // 2)
            yield "matching", [(min(vs[2 * i], vs[2 * i + 1]), max(vs[2 * i], vs[2 * i + 1])) for i in range(m)]
t0 = time.time(); cnt = {}; best = {}; fails = 0; best2 = (Fr(0), None)
for kind, ed in graphs():
    if time.time() - t0 > secs: break
    x1, x2, w = XW3(mk(ed))
    cnt[kind] = cnt.get(kind, 0) + 1
    r = Fr(x1 + x2, w)
    if r > Fr(5351, 10000): fails += 1; print("LEMMA 5 FAILS", [(V[a], V[b]) for a, b in ed])
    if kind not in best or r > best[kind][0]: best[kind] = (r, [(V[a], V[b]) for a, b in ed] if len(ed) <= 6 else "%d edges" % len(ed))
    r2 = Fr(x2, w)
    if r2 > best2[0]: best2 = (r2, [(V[a], V[b]) for a, b in ed] if len(ed) <= 6 else "%d edges" % len(ed))
for kind in cnt: print("  %-30s graphs %5d ; largest X/W_3 = %.6f at %s" % (kind, cnt[kind], float(best[kind][0]), best[kind][1]))
print("  graphs in all (random kinds with repetitions):", sum(cnt.values()), "; X > 0.5351 W_3 in", fails, "; largest part of kind (B2) / W_3 = %.6f at %s ; %.0f s" % (float(best2[0]), best2[1], time.time() - t0))
