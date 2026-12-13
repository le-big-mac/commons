# coxeter-hand.py : what a reader needs to check the Coxeter graph's code BY HAND: the twelve maps of PGL(2,7) that keep the classes A, B, H
# (and so O), how they move each class, and the three neighbours of one pair of each class.
import itertools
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
PAIRS = [frozenset(p) for p in itertools.combinations(PTS, 2)]
Q = frozenset((0, 1, 2, 4)); Hset = {frozenset(p) for p in ((0, INF), (1, 3), (2, 6), (4, 5))}
cls = lambda P: 'A' if P <= Q else 'B' if not (P & Q) else 'H' if P in Hset else 'O'
act = lambda g, P: frozenset(g[x] for x in P)
keep = [g for g in G if all(cls(act(g, P)) == cls(P) for P in PAIRS)]; swap = [g for g in G if all(cls(act(g, P)) == {'A': 'B', 'B': 'A'}.get(cls(P), cls(P)) for P in PAIRS)]
e = tuple(range(8)); comp = lambda g, s: tuple(g[s[x]] for x in range(8))
def order_of(g):
    k = 1; y = g
    while y != e: y = comp(y, g); k += 1
    return k
fmt = lambda f: 'x -> (%d x + %d)/(%d x + %d)' % f
print('maps that keep every class: %d; their orders: %s' % (len(keep), sorted(order_of(g) for g in keep)))
print('maps that swap A and B and keep H and O: %d; for instance %s' % (len(swap), '; '.join(fmt(G[g]) for g in sorted(swap, key=lambda g: sum(G[g]))[:3])))
for g in sorted(keep, key=lambda g: (order_of(g), sum(G[g]))): print('   order %d: %s' % (order_of(g), fmt(G[g])))
for c in 'ABHO':
    Ps = [P for P in PAIRS if cls(P) == c]; orb = {act(g, Ps[0]) for g in keep}
    print('class %s: %d pairs; the twelve maps carry one of them to %d of them' % (c, len(Ps), len(orb)))
name = lambda P: '{%s}' % ','.join('oo' if x == INF else str(x) for x in sorted(P))
def harmonic_nb(P):
    base = frozenset((0, INF)); N0 = [frozenset((c, (-c) % 7)) for c in (1, 2, 3)]
    g = next(g for g in G if act(g, base) == P); return [act(g, R) for R in N0]
for P in (frozenset((0, INF)), frozenset((0, 1)), frozenset((3, INF)), frozenset((1, 6))):
    print('the pair %s (class %s) has the neighbours %s' % (name(P), cls(P), ', '.join('%s (class %s)' % (name(R), cls(R)) for R in harmonic_nb(P))))
