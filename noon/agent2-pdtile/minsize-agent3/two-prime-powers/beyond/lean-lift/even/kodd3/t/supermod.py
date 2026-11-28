# supermod.py: the family's "second difference"  Delta_pq(Q) = K_Q - K_(Q-p) - K_(Q-q) + K_(Q-p-q)  (Proposition 9),
# exact fractions, K by Road C's formula C1 (a) (checked against a direct listing in delta.py).
from fractions import Fraction as F
import itertools, sys
def primes(lo, hi):
    return [p for p in range(lo, hi + 1) if all(p % d for d in range(2, int(p ** .5) + 1))]
def f(p): return F(1, 2 ** (p - 2))
def K(ps):
    tot = F(0)
    for mask in range(1, 2 ** len(ps)):
        w = F(1); bits = 1
        for i, p in enumerate(ps):
            if mask >> i & 1: w *= f(p); bits |= bits << p
            else: w *= 1 - f(p)
        tot += w * bin(bits).count('1')
    return tot / 2
P = int(sys.argv[1])
Q = primes(3, P)
KQ = K(Q); K1 = {p: K([x for x in Q if x != p]) for p in Q}
worst = None; neg = 0; cnt = 0
for p, q in itertools.combinations(Q, 2):
    K2 = K([x for x in Q if x not in (p, q)])
    d = KQ - K1[p] - K1[q] + K2
    # the same without coincidences: the weight of the odd sets containing p and q
    X = F(1); Y = F(1)
    for x in Q:
        if x not in (p, q): X *= 1 + f(x); Y *= 1 - f(x)
    w = f(p) * f(q) * (X - Y) / 2
    cnt += 1
    if d <= 0: neg += 1; print('NOT POSITIVE', p, q, d)
    ratio = d / w
    if worst is None or ratio < worst[0]: worst = (ratio, p, q)
print('Q = odd primes up to %d (%d primes): Delta_pq(Q) > 0 for all %d pairs: %s; the smallest ratio Delta_pq / (weight of the odd sets containing p and q) is %.6f, at (p, q) = (%d, %d)' % (P, len(Q), cnt, neg == 0, float(worst[0]), worst[1], worst[2]))
