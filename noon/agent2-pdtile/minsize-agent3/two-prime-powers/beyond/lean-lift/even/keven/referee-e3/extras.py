from nums import *
from ev import K, crt
from members import fam_G
# §7's two tested variants, by the referee's evaluator
L = 45
g = [(crt([(1, 9), (1, 5)]), 2), (crt([(2, 9), (1, 5)]), 2), (crt([(3, 9), (1, 5)]), 2), (crt([(6, 9), (1, 5)]), 2)] + [(crt([(0, 9), (c, 5)]), 2) for c in (2, 3, 4)]
print("=== extras ===")
print("variant (a) on Z_45:", K(L, g)[0], " text: 9539/8192")
L, res = fam_G(2, [5])
groups = [(x, 4 if (x % 9 == 0 and x % 5 != 0) else 2) for x in res]
print("variant (c) on Z_225 (fours in the R^5 of the first layer):", K(L, groups)[0], " text: 1222877/1048576;  groups:", groups)
# the conjecture's upper end: recursion with H(N) replaced by prod (1+kappa_q)
def conj(PRIMES):
    Ks = {}
    for P in sorted(subsets(PRIMES), key=len):
        pP = prob(P, P)
        Pi = lambda N: math.prod([1 + kappa(q) for q in N], start=F(1))
        s = F(3, 4) + F(5, 8) * sigma(P) + sum(prob(N, P) * Pi(N) / 8 for N in subsets(sorted(P))) + sum(prob(N, P) * Ks[N] / 4 for N in subsets(sorted(P)) if N != P)
        Ks[P] = s / (1 - pP / 4)
    return Ks[fs(PRIMES)]
print("conjecture's upper end, primes to 23:", dec(conj(PR), 10), "  {5}:", dec(conj([5]), 10))
# the counterexample to the loose wording 'one class modulo q' (x_1 = x_2 mod 5 but not mod 25), with residues
from members import K_pairs
L = 75
good = [crt([(1, 3), (1, 25)]), crt([(2, 3), (1, 25)])] + [crt([(0, 3), (c, 25)]) for c in (2, 3, 4)] + [crt([(0, 3), (5 * c, 25)]) for c in (1, 2, 3, 4)]
lit = [crt([(1, 3), (1, 25)]), crt([(2, 3), (6, 25)])] + [crt([(0, 3), (c, 25)]) for c in (2, 3, 4)] + [crt([(0, 3), (5 * c, 25)]) for c in (1, 2, 3, 4)]
print("Z_75 pairs at", good, ":", K_pairs(L, good), "\nZ_75 pairs at", lit, ":", K_pairs(L, lit))
# what (R) gives for it: 3/4 + (5/8)/64 + (7/8)[1/4 + 1/8] + (1/8)[K(D_1 mod 75)/4 + K(D_1 mod 25)/8], D_1 = one chain layer of 5: K = 1 + 1/128
print("(R) for Lambda({5}) over one chain layer of 5:", F(3, 4) + F(5, 8) / 64 + F(7, 8) * F(3, 8) + F(1, 8) * (F(129, 128) / 4 + F(129, 128) / 8))
