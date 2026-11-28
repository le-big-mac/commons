# Delta_pq(Q) of Proposition 9 (text T) for a few (Q, p, q), to compare with the margins that text U names
import itertools
from fractions import Fraction as Fr
f = lambda p: Fr(1, 2**(p - 2))
def Kfam(Q):
    Q = sorted(Q); tot = Fr(0)
    for k in range(1, len(Q) + 1):
        for F in itertools.combinations(Q, k):
            pr = Fr(1)
            for p in Q: pr *= f(p) if p in F else 1 - f(p)
            sums = {0}
            for p in F: sums |= {s + p for s in sums}
            tot += pr * len(sums)
    return tot / 2
def Delta(Q, p, q):
    return Kfam(Q) - Kfam([x for x in Q if x != p]) - Kfam([x for x in Q if x != q]) + Kfam([x for x in Q if x not in (p, q)])
for Q, p, q in [([3, 5, 11, 13], 11, 13), ([3, 5, 7, 11, 13, 17, 19, 23], 19, 23), ([3, 5, 7, 11, 13, 17, 19, 23, 29], 23, 29), ([3,5],3,5), ([3,5,7],5,7), ([3,5,7],3,5), ([3,5,7],3,7)]:
    d = Delta(Q, p, q)
    print(Q, (p, q), "Delta =", d, "=", float(d), " K_Q =", Kfam(Q), " K_Q - Delta =", Kfam(Q) - d)
