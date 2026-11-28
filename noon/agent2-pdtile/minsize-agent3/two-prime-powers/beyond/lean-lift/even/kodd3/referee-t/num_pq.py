# Referee: item 7 (Proposition 9): Delta_pq(Q) = K_Q - K_(Q-p) - K_(Q-q) + K_(Q-{p,q}) for all pairs of Q, 3 included.
import sys, time
from fractions import Fraction as Fr
from itertools import combinations
from num_lib import *

t0 = time.time()
for P in (23, 29, 31, 37):
    Q = odd_primes_upto(P)
    KQ = K_formula(Q)
    K1 = {p: K_formula([x for x in Q if x != p]) for p in Q}
    npairs = 0
    allpos = True
    best = None
    bestabs = None
    with3 = 0
    for p, q in combinations(Q, 2):
        npairs += 1
        if p == 3:
            with3 += 1
        K2 = K_formula([x for x in Q if x not in (p, q)])
        D = KQ - K1[p] - K1[q] + K2
        if D <= 0:
            allpos = False
            print('  NOT POSITIVE at', (p, q), D)
        # weight of the odd-sized subsets of Q that contain p and q (f_3 = 1/2)
        rest = [x for x in Q if x not in (p, q)]
        e = [Fr(1)]
        for x in rest:
            e = [(e[i] if i < len(e) else 0) + (e[i - 1] * f(x) if i >= 1 else 0) for i in range(len(e) + 1)]
        W = f(p) * f(q) * sum(e[1::2], Fr(0))
        ratio = D / W
        if best is None or ratio < best[0]:
            best = (ratio, p, q, D, W)
        r2 = D / (f(p) * f(q) / 2)
        if bestabs is None or r2 < bestabs[0]:
            bestabs = (r2, p, q)
    print('Q = odd primes up to %d (%d primes): %d pairs, %d of them with the prime 3; Delta_pq > 0 for all: %s' % (P, len(Q), npairs, with3, allpos))
    print('   smallest Delta_pq / (weight of the odd sets containing p and q) = %s at (%d, %d)  [Delta = %s, weight = %s]' % (dec(best[0], 9), best[1], best[2], sci(best[3], 6), sci(best[4], 6)))
    print('   smallest Delta_pq / (f_p f_q / 2) = %s at (%d, %d)' % (dec(bestabs[0], 9), bestabs[1], bestabs[2]))
print('time %.1f s' % (time.time() - t0))
