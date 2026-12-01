"""W18, after the reports: two small enumerations used as steps of proof.
(1) Statement 6+ (the second referee's 5.3), case (4), N_7: X u Y one full group (4,4,2,2,2) or (6,2,2,2,2) modulo 5^i, X eight and Y six
    elements; for a signing xi of X and u = +-1 the number of signings eta with five equal sums 2u and eta|X = xi is the product over
    the classes of C(y_t, (y_t + 2u - sigma_t)/2), sigma_t the sum of xi on X in the class.  Largest value for xi constant, and for xi not constant.
(2) Remark E2 (the first referee's): the largest F (the function of Proposition 7 (d)) when one of the three sets has at most four and the
    two others at most three elements, and when all three have at most three."""
import itertools
from math import comb
def C(nn, k2):
    # number of signings of nn elements with sum k2
    if (nn + k2) % 2 or abs(k2) > nn: return 0
    return comb(nn, (nn + k2) // 2)
best_const = (0, None); best_non = (0, None)
for L in ((4, 4, 2, 2, 2), (6, 2, 2, 2, 2)):
    for perm in set(itertools.permutations(L)):
        for y in itertools.product(range(7), repeat=5):
            if sum(y) != 6 or any(y[t] > perm[t] for t in range(5)): continue
            x = tuple(perm[t] - y[t] for t in range(5))
            for sig in itertools.product(*[range(-x[t], x[t] + 1, 2) for t in range(5)]):
                const = any(all(sig[t] == w * x[t] for t in range(5)) for w in (1, -1))
                for u in (1, -1):
                    v = 1
                    for t in range(5): v *= C(y[t], 2 * u - sig[t])
                    if const and v > best_const[0]: best_const = (v, (perm, y, sig, u))
                    if not const and v > best_non[0]: best_non = (v, (perm, y, sig, u))
print('(1) largest number of eta with five equal sums and a given part xi on X: xi constant:', best_const[0], 'at (sizes, y, sums of xi, u) =', best_const[1])
print('    xi not constant:', best_non[0], 'at', best_non[1])
# both u for one xi?
both = 0
for L in ((4, 4, 2, 2, 2), (6, 2, 2, 2, 2)):
    for perm in set(itertools.permutations(L)):
        for y in itertools.product(range(7), repeat=5):
            if sum(y) != 6 or any(y[t] > perm[t] for t in range(5)): continue
            x = tuple(perm[t] - y[t] for t in range(5))
            for sig in itertools.product(*[range(-x[t], x[t] + 1, 2) for t in range(5)]):
                a = 1; b = 1
                for t in range(5): a *= C(y[t], 2 - sig[t]); b *= C(y[t], -2 - sig[t])
                if a and b: both += 1
print('    cases in which one xi has such eta for both u:', both)
def F(p1, p2, q1, q3, r2, r3): return q1 * r2 + min(q3, r3) + p1 * r3 + min(p2, r2) + p2 * q3 + min(p1, q1)
b43 = 0; b33 = 0
for p1, p2, q1, q3, r2, r3 in itertools.product(range(5), repeat=6):
    s = sorted((p1 + p2, q1 + q3, r2 + r3))
    if s[2] <= 4 and s[1] <= 3: b43 = max(b43, F(p1, p2, q1, q3, r2, r3))
    if s[2] <= 3: b33 = max(b33, F(p1, p2, q1, q3, r2, r3))
print('(2) largest F with one set of at most four and two of at most three elements:', b43, '; with three sets of at most three:', b33)
