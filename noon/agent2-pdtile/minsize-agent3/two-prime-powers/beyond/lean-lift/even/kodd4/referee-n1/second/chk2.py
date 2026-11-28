"""chk2.py -- second look: (1) uncompared pairs with a relation, per order, on the two sets of Observation 3 (b), with my own code;
(2) F_5 and Q_5 against the old and new ten-digit decimals, exact fractions with tail."""
import sys, itertools
sys.path.insert(0, "/home/agent3/lean/lift-check/even/kodd4/referee-n1")
from fractions import Fraction as Fr
from core import *
for primes, edges in (([3, 5, 11, 13, 23, 29], ((11, 23), (13, 29))), ([3, 5, 7, 11, 13, 17, 19], ((11, 17), (13, 19)))):
    n = len(primes); adj = [0] * n
    for a, b in edges:
        a, b = primes.index(a), primes.index(b); adj[a] |= 1 << b; adj[b] |= 1 << a
    ind = indep_table(n, adj); mx0 = lex_order(maximal_sets(n, adj, ind))
    oddind = [T for T in range(1, 1 << n) if ind[T] and popc(T) & 1]
    zc = {}
    counts = []
    for perm in itertools.permutations(range(len(mx0))):
        mx = [mx0[i] for i in perm]
        first = {T: next(j for j in range(len(mx)) if T & ~mx[j] == 0) for T in oddind}
        c = 0
        for T in oddind:
            for T2 in oddind:
                if first[T2] < first[T] and (T2 & ~mx[first[T]]) and ind[T | T2]:
                    M = T ^ T2
                    if M not in zc: zc[M] = zcount(primes, M)
                    if zc[M]: c += 1
        counts.append((perm, c))
    print(primes, edges, ": orders with no uncompared pair that has a relation:", sum(1 for p, c in counts if c == 0), "of", len(counts), "; lex order leaves", counts[0][1], "; counts over the orders:", sorted(set(c for p, c in counts)))
def isp(m): return m > 1 and all(m % d for d in range(2, int(m ** 0.5) + 1))
P = [p for p in range(5, 200) if isp(p)]; tail = Fr(4, 3) / 2 ** 199
Flo = sum(Fr(1, 2 ** (p - 2)) for p in P); Qlo = sum(Fr(1, 4 ** (p - 2)) for p in P)
print("F_5: above 0.1587300394:", Flo > Fr(1587300394, 10**10), "; below 0.1587300395:", Flo + tail < Fr(1587300395, 10**10), "; Q_5: above 0.0166056166:", Qlo > Fr(166056166, 10**10), "; below 0.0166056167:", Qlo + tail < Fr(166056167, 10**10))
print("sums of my report:", 433 + 421 + 1671 + 415, 3211772 + 3125920 + 6729588 + 4208178, 5754 + 4688 + 39540 + 8570, 6316 - 6238, 19468 - 19346)
