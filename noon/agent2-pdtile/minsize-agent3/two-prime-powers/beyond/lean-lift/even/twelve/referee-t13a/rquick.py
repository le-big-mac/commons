import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t13a')
from rlib import *
t = time.time()
B = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]
print('brief multiset on Z_15015:', count_bad(B, 15015), 'time', round(time.time() - t, 2))
# examples with known counts from the earlier texts (as quoted in the author's quick.out): ten elements on Z_45: 292
print('ten elements on Z_45 (first text: 292):', count_bad([2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45))
# small sanity: psi against a direct product for small d
import numpy as np
for d in (1, 3, 5, 9, 15, 45, 105):
    P = psi(d)
    # P must vanish at every e-th primitive root, e | d, e < d, and not at primitive d-th roots
    for e in divisors(d):
        z = np.exp(2j * np.pi / e)
        val = abs(sum(P[k] * z ** k for k in range(d)))
        assert (val < 1e-7) == (e < d), (d, e, val)
print('psi checks passed')
# brute force cross-check of bad_sets against exact arithmetic by sympy-free integer reduction on a tiny case
import itertools, random
random.seed(5)
def brute(B, n):
    # exact: reduce sum eps X^b modulo Phi_d by long division with Python integers
    def cyclo(d):
        # Phi_d by dividing X^d-1 by all Phi_e, e|d, e<d
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                den = cyclo(e); q = [0] * (len(num) - len(den) + 1); r = num[:]
                for k in range(len(q) - 1, -1, -1):
                    q[k] = r[k + len(den) - 1]
                    for j, c in enumerate(den): r[k + j] -= q[k] * c
                assert not any(r); num = q
        return num
    cnt = 0
    cy = {d: cyclo(d) for d in divisors(n)}
    for eps in itertools.product((1, -1), repeat=len(B)):
        isbad = False
        for d in divisors(n):
            r = [0] * d
            for e, b in zip(eps, B): r[b % d] += e
            den = cy[d]
            for k in range(d - 1, len(den) - 2, -1):
                c = r[k]
                if c:
                    for j, cc in enumerate(den): r[k - len(den) + 1 + j] -= c * cc
            if not any(r): isbad = True; break
        cnt += isbad
    return cnt
for n, m in ((45, 8), (105, 8), (75, 9), (63, 9), (225, 7)):
    for _ in range(6):
        B = [random.randrange(n) for _ in range(m)]
        if random.random() < .5: B = [3 * b % n for b in B[:m - 2]] + B[m - 2:]
        a, b = count_bad(B, n)[0], brute(B, n)
        assert a == b, (B, n, a, b)
print('brute-force comparison passed (30 multisets)')
