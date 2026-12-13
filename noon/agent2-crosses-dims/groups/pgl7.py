# pgl7.py : two statements as they stand in the paper, checked from the formulas alone.
# The line: the 8 points 0, 1, ..., 6, infinity (numbers modulo 7).  Two pairs of points {a,b}, {c,d} are HARMONIC when all four differ and
# (a - c)(b - d) = -(a - d)(b - c) (cross-ratio -1; with infinity: the factors that hold it are left out).
# (1) THE COXETER GRAPH C: the 28 pairs of points, two pairs joined when harmonic.  Classes: A = the pairs inside Q = {0, 1, 2, 4};
#     B = the pairs inside the rest {3, 5, 6, infinity}; H = {0, infinity}, {1, 3}, {2, 6}, {4, 5}; O = the other pairs.
#     Claim: {(P,1): P in A} + {(P,2): P in H} + {(P,3): P in B} is a perfect code of C x P_3 (84 vertices).
# (2) A CAYLEY GRAPH: G = PGL(2,7), the 336 maps x -> (a x + b)/(c x + d); s = (x + 1)/(x - 1), u = (2x + 1)/(x + 3).  X = the graph on G in
#     which g is joined to g s, g u, g u^-1 (first the step, then g).  Classes: g is in A, B, H, O as the pair g({0, infinity}) is.
#     Claim: the same recipe gives a perfect code of X x P_3 (1008 vertices).
import itertools
INF = 7; PTS = list(range(7)) + [INF]; inv7 = lambda x: pow(x, 5, 7)
def harmonic(P, R):
    if P & R: return False
    a, b = sorted(P); c, d = sorted(R)
    def diff(x, y): return None if INF in (x, y) else (x - y) % 7          # a factor with infinity is left out (None)
    num = [diff(a, c), diff(b, d)]; den = [diff(a, d), diff(b, c)]
    val = lambda fs: (fs[0] if fs[1] is None else fs[1] if fs[0] is None else fs[0] * fs[1]) % 7 if not all(f is None for f in fs) else 1
    return (val(num) + val(den)) % 7 == 0
PAIRS = [frozenset(p) for p in itertools.combinations(PTS, 2)]; pix = {p: i for i, p in enumerate(PAIRS)}
cn = [[j for j, R in enumerate(PAIRS) if harmonic(P, R)] for P in PAIRS]
Q = {0, 1, 2, 4}; Hset = [frozenset(p) for p in ((0, INF), (1, 3), (2, 6), (4, 5))]
def cls(P): return 'A' if P <= Q else 'B' if not (P & Q) else 'H' if P in Hset else 'O'
def perfect(nbr, layer):
    code = {(i, z) for i, z in enumerate(layer) if z}; bad = 0
    for i in range(len(nbr)):
        for z in (1, 2, 3):
            closed = [(i, z)] + [(j, z) for j in nbr[i]] + [(i, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 3]
            bad += sum(1 for c in closed if c in code) != 1
    return len(code), bad
LAYER = {'A': 1, 'H': 2, 'B': 3, 'O': 0}
def girth(nbr):
    best = 10 ** 9
    for s in range(min(len(nbr), 40)):
        dist = {s: 0}; par = {s: -1}; q = [s]
        for v in q:
            for w in nbr[v]:
                if w not in dist: dist[w] = dist[v] + 1; par[w] = v; q.append(w)
                elif par[v] != w: best = min(best, dist[v] + dist[w] + 1)
    return best
k, bad = perfect(cn, [LAYER[cls(P)] for P in PAIRS])
print('(1) the graph of harmonic pairs: %d vertices, degrees %s, girth %d; class sizes A, B, H, O: %s; C x P_3: %d vertices, %d code vertices; vertices without exactly one code vertex in their closed neighbourhood: %d' % (len(PAIRS), sorted(set(len(r) for r in cn)), girth(cn), [sum(1 for P in PAIRS if cls(P) == c) for c in 'ABHO'], 3 * len(PAIRS), k, bad))
def mob(a, b, c, d):
    out = []
    for x in PTS:
        num, den = (a, c) if x == INF else ((a * x + b) % 7, (c * x + d) % 7)
        out.append(INF if den == 0 else num * inv7(den) % 7)
    return tuple(out)
G = sorted(set(mob(a, b, c, d) for a, b, c, d in itertools.product(range(7), repeat=4) if (a * d - b * c) % 7)); gix = {g: i for i, g in enumerate(G)}; e = tuple(range(8))
comp = lambda g, s: tuple(g[s[x]] for x in range(8))                       # first s, then g
s = mob(1, 1, 1, 6); u = mob(2, 1, 1, 3); ui = next(g for g in G if comp(g, u) == e)
def order_of(g):
    k = 1; y = g
    while y != e: y = comp(y, g); k += 1
    return k
S = [s, u, ui]; nbr = [[gix[comp(g, t)] for t in S] for g in G]
seen = {gix[e]}; todo = [gix[e]]
while todo:
    i = todo.pop()
    for j in nbr[i]:
        if j not in seen: seen.add(j); todo.append(j)
base = frozenset((0, INF)); k, bad = perfect(nbr, [LAYER[cls(frozenset(g[x] for x in base))] for g in G])
print('(2) PGL(2,7): %d maps; s of order %d, u of order %d; s, u generate it: %s; the Cayley graph: degrees %s, girth %d; X x P_3: %d vertices, %d code vertices; vertices without exactly one code vertex in their closed neighbourhood: %d' % (len(G), order_of(s), order_of(u), 'yes' if len(seen) == len(G) else 'NO', sorted(set(len(set(r)) for r in nbr)), girth(nbr), 3 * len(G), k, bad))
