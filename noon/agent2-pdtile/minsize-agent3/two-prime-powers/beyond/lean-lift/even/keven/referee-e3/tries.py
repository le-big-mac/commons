# Referee's own try (NOT a proof): hybrids in which each prime q leaves the overlay at a level n_q of its own
# (below level n_q the pairs of 3 sit at 0 modulo q^full and q in {5,7,11} has a plain chain side by side).
# Value computed with Proposition R level by level and Lemma P, ASSUMING that the sumset with the chain of an exited
# prime has no coincidence (so each number below is an upper estimate of the member's limit value, exact if there is none).
from fractions import Fraction as F
import itertools, sys
from nums import pi, sg, kappa, subsets, prob, sigma, dec, hybrid, fs
def value(PR, nq, nmax):
    # nq: dict q -> level at which q leaves (nmax = stays to the end, then chain of 3 only)
    f = {fs(): F(7, 6)}; g = {fs(): F(1)}
    for j in range(nmax, 0, -1):
        Pj = [q for q in PR if nq[q] >= j]
        fn = {}; gn = {}
        for O in subsets(Pj):
            a = F(3, 4) + F(5, 8) * sigma(O); b = F(5, 8) + sigma(O) / 2
            for N in subsets(sorted(O)):
                Nc = fs(q for q in N if nq[q] >= j + 1); Ne = N - Nc
                Pi = F(1)
                for q in Ne:
                    if q in (5, 7, 11): Pi *= 1 + kappa(q)
                p = prob(N, O)
                a += p * Pi * (f[Nc] / 4 + g[Nc] / 8); b += F(3, 8) * p * Pi * g[Nc]
            fn[O] = a; gn[O] = b
        f, g = fn, gn
    return f[fs(PR)]
PR4 = [5, 7, 11, 13]
u4 = hybrid(PR4, 4)[4][0][fs(PR4)]
print("uniform hybrid n=4, primes 5..13:", dec(u4, 22), " same by this program:", dec(value(PR4, {q: 4 for q in PR4}, 4), 22))
best = None
NM = 9
for n5 in range(1, 8):
    for n7 in range(1, 8):
        for n11 in range(1, 8):
            for n13 in (4, NM):
                v = value(PR4, {5: n5, 7: n7, 11: n11, 13: n13}, NM)
                if best is None or v > best[0]: best = (v, n5, n7, n11, n13)
print("best over n5,n7,n11 in 1..7, n13 in {4, 9} (primes 5..13, depth 9):", dec(best[0], 22), best[1:], " minus uniform n=4:", dec(best[0] - u4, 22))
PR = [5, 7, 11, 13, 17, 19, 23]
nq = {5: best[1], 7: best[2], 11: best[3]}
for q in PR[3:]: nq[q] = best[4]
vfull = value(PR, nq, NM)
ufull = hybrid(PR, 4)[4][0][fs(PR)]
print("the same levels with the primes to 23:", dec(vfull, 22), " text's Theorem H number:", dec(ufull, 22), " difference:", dec(vfull - ufull, 22))
