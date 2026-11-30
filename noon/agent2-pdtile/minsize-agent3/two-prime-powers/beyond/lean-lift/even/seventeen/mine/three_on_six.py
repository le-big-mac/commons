"""agent3, 29 November 2026.  Three elements on Z_6, from the definition, by integers: the signed sum sum eps_b x^b is
reduced modulo each cyclotomic polynomial Phi_d, d | 6 (Phi_1 = x - 1, Phi_2 = x + 1, Phi_3 = x^2 + x + 1,
Phi_6 = x^2 - x + 1; all monic, so the remainder is over the integers); a signing is bad if some remainder is 0.
Printed: every multiset of three elements of Z_6 with four bad signings of eight (twice the largest odd count 2 of 8),
and for {0, 4, 5} the divisors at which each signing is bad.  usage: three_on_six.py"""
from itertools import combinations_with_replacement, product
PHI = {1: [1, -1], 2: [1, 1], 3: [1, 1, 1], 6: [1, -1, 1]}          # coefficients from the leading one down
def rem(poly, phi):                                                     # poly: coefficients from the leading one down
    p = poly[:]
    while len(p) >= len(phi):
        c = p[0]
        for i in range(len(phi)): p[i] -= c * phi[i]
        p.pop(0)
    return p
def bad_at(B, eps):
    co = [0] * 6
    for b, e in zip(B, eps): co[5 - b] += e
    return [d for d in PHI if not any(rem(co, PHI[d]))]
best = []
for B in combinations_with_replacement(range(6), 3):
    n = sum(1 for eps in product((1, -1), repeat=3) if bad_at(B, eps))
    if n == 4: best.append(B)
    assert n <= 4
print('multisets of three elements of Z_6 with four bad signings of eight (none has more): %d of %d: %s' % (len(best), len(list(combinations_with_replacement(range(6), 3))), best))
B = (0, 4, 5)
for eps in product((1, -1), repeat=3):
    print('   {0, 4, 5}, signs %s: bad at %s' % (''.join('+' if e > 0 else '-' for e in eps), bad_at(B, eps) or 'no divisor'))
