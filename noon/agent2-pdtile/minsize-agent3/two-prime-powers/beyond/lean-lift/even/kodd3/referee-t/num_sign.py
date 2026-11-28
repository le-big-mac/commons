# Referee: the family's K_other from the DEFINITION (all signings, every L-th root of unity, exact integer arithmetic
# modulo the cyclotomic polynomials), against Road C's formula C1 (a) as programmed in num_lib.K_formula.
import sys, time
from fractions import Fraction as Fr
import numpy as np
from num_lib import K_formula


def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def polydiv_exact(a, b):   # a / b, b monic, exact; coefficients low to high
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]
        q[i] = c
        if c:
            for j, y in enumerate(b):
                a[i + j] -= c * y
    assert not any(a), 'not exact'
    return q


def cyclotomic(n, cache={}):
    if n in cache:
        return cache[n]
    p = [-1] + [0] * (n - 1) + [1]     # x^n - 1
    for d in range(1, n):
        if n % d == 0:
            p = polydiv_exact(p, cyclotomic(d))
    cache[n] = p
    return p


def xpow_table(d, L):
    phi = cyclotomic(d)
    deg = len(phi) - 1
    tab = []
    cur = [1] + [0] * (deg - 1) if deg >= 1 else []
    for b in range(L):
        tab.append(cur[:])
        # multiply by x and reduce
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            for j in range(deg):
                cur[j] -= top * phi[j]
    return np.array(tab, dtype=np.int64)


def K_other_by_signings(L, D):
    r = len(D)
    divs = [d for d in range(1, L + 1) if L % d == 0]
    tabs = {d: xpow_table(d, L) for d in divs}
    vec = {d: sum(tabs[d][b % L] for b in D) for d in divs}     # all signs +1
    sign = [1] * r
    total = 0
    n = 2 ** r
    for step in range(n):
        vals = set()
        for d in divs:
            v = vec[d]
            if not v[1:].any():
                vals.add(-int(v[0]))
        total += sum(1 for v in vals if (v - r) % 2)
        if step + 1 < n:
            i = ((step + 1) & -(step + 1)).bit_length() - 1      # Gray code: flip element i
            sign[i] = -sign[i]
            for d in divs:
                vec[d] = vec[d] + 2 * sign[i] * tabs[d][D[i] % L]
    return Fr(total, n)


t0 = time.time()
for Q in ([3], [3, 5], [3, 7], [5, 7], [3, 5, 7], [3, 11], [5, 11], [3, 5, 11], [3, 13], [3, 5, 13]):
    L = 1
    for p in Q:
        L *= p
    D = [(L // p) * k for p in Q for k in range(1, p)]
    a = K_other_by_signings(L, D)
    b = K_formula(Q)
    print('family on the primes %s (Z_%d, %d elements, %d signings): K_other by the definition %s ; C1 (a) %s ; equal %s  [%.0f s]' % (Q, L, len(D), 2 ** len(D), a, b, a == b, time.time() - t0))
    sys.stdout.flush()
