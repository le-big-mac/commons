# Referee's try, second part.  A family for which the value is PROVED with the text's own tools (Proposition R level by
# level, Lemma P, Proposition C), by the referee's short argument that no coincidence can occur:
#   levels 1..NM in the form of G over the primes 5..23, EXCEPT that 5 leaves the overlay after level n5 (from level
#   n5+1 on the pairs of 3 sit at 0 modulo the full power of 5) and has a plain chain of pairs below level n5;
#   no other prime has a chain; below level NM a chain of pairs of 3.
# No coincidence: at any signing V of the part without the chain of 5 is a shift of a one-level set of Proposition R
# ({v1, v1+3s} u {v1-(q-3)s}, or {v1} u {v1+qS}) or of the chain of 3's set ({v1} or {v1, v1+-6}); the differences are
# 6, 2(q-3), 2q, 2|q-q'| with q, q' >= 7 prime: never 10.
from fractions import Fraction as F
import sys
from nums import pi, sg, kappa, subsets, prob, sigma, dec, hybrid, fs
def value(PR, nq, nmax, chains):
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
                    if q in chains: Pi *= 1 + kappa(q)
                p = prob(N, O)
                a += p * Pi * (f[Nc] / 4 + g[Nc] / 8); b += F(3, 8) * p * Pi * g[Nc]
            fn[O] = a; gn[O] = b
        f, g = fn, gn
    return f[fs(PR)]
PR = [5, 7, 11, 13, 17, 19, 23]
text = hybrid(PR, 4)[4][0][fs(PR)]
print("text's Theorem H number (uniform n=4, chains 5,7,11):", dec(text, 24))
for NM in (6, 9, 12):
    for n5 in (3, 4, 5):
        nq = {q: NM for q in PR}; nq[5] = n5
        v = value(PR, nq, NM, chains=(5,))
        print(f"5 leaves after level {n5}, chain of 5 below; the other primes overlaid through level {NM}, no other chain: {dec(v, 24)}  minus the text's: {dec(v - text, 24)}")
# estimates (coincidences between the chains of 5 and 7 and two overlaid primes differing by 2 are possible: 10 - 14 = -4 = 2(11-13))
for n7 in (4, 5, 6, 12):
    NM = 12; nq = {q: NM for q in PR}; nq[5] = 4; nq[7] = n7
    v = value(PR, nq, NM, chains=(5, 7))
    print(f"[estimate, not proved] 5 leaves after 4, 7 after {n7} (chains 5, 7), rest overlaid through 12: {dec(v, 24)}  minus the text's: {dec(v - text, 24)}")
