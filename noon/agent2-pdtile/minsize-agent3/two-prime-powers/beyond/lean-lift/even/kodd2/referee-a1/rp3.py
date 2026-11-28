# Referee, side question: is the inequality of Theorem A true for p = 3 (which the theorem does not claim)?
# part_3 = O_3 + (1/2) sum_i B_(3^i) for E on Z_M (M a power of 3) with a marked pair, exhaustive up to units.
import sys, math, itertools, time
from fractions import Fraction as F
from rlib import *
M, rmax = int(sys.argv[1]), int(sys.argv[2])
units = [u for u in range(2, M) if math.gcd(u, M) == 1]
b = factor(M)[3]
best = (F(0), None)
cnt = 0
cache = {}
def V_(E, m):
    k = (tuple(sorted(x % m for x in E)), m)
    if k not in cache:
        if len(cache) > 5000: cache.clear()
        cache[k] = Vals(E, m)
    return cache[k]
t0 = time.time()
for r in range(2, rmax + 1):
    for E in itertools.combinations_with_replacement(range(M), r):
        if any(tuple(sorted(u * x % M for x in E)) < E for u in units):
            continue
        V = V_(E, M)
        Op = F(V.K(divs=[3 ** i for i in range(1, b + 1)], parity='other'), V.tot)
        seen = set()
        for i in range(r):
            for j in range(r):
                if i == j or (E[i], E[j]) in seen:
                    continue
                seen.add((E[i], E[j]))
                M2 = math.gcd(M, E[i] - E[j])
                rest = list(E); rest.remove(E[j])
                Vs = V_(rest, M2)
                Bs = sum(F(Vs.count(Vs.new(d) & Vs.same(d)), Vs.tot) for d in Vs.divs if d > 1)
                part = Op + Bs / 2
                cnt += 1
                if part > best[0]:
                    best = (part, (E, E[i], E[j], Op, Bs))
print('p = 3, M = %d, multisets of 2..%d elements up to units, %d decorations with a marked pair: largest part_3 = %s at %s (f_3 = 1/2)' % (M, rmax, cnt, best[0], best[1]))
