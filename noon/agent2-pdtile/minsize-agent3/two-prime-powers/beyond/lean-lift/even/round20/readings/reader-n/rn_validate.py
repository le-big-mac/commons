# Checks rn_core.bad_set against a slow count that shares nothing with it but the list of divisors:
# division of the signed polynomial by the cyclotomic polynomial, in integers, for every signing and every divisor.
import sys, itertools, random
import numpy as np
from rn_core import bad_set, divisors


def polydiv(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for k in range(len(num) - len(den), -1, -1):
        c = num[k + len(den) - 1]
        assert den[-1] == 1
        q[k] = c
        for i, a in enumerate(den):
            num[k + i] -= c * a
    return q, num[:len(den) - 1]


CYC = {}


def cyclotomic(d):
    if d in CYC:
        return CYC[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num, rem = polydiv(num, cyclotomic(e))
            assert not any(rem)
    CYC[d] = num
    return num


def slow_bad(B, n):
    m = len(B)
    out = np.zeros(1 << m, dtype=bool)
    ds = divisors(n)
    for idx in range(1 << m):
        for d in ds:
            f = [0] * d
            for i, b in enumerate(B):
                f[b % d] += -1 if (idx >> i) & 1 else 1
            phi = cyclotomic(d)
            if len(f) < len(phi):
                bad = not any(f)
            else:
                _, rem = polydiv(f, phi)
                bad = not any(rem)
            if bad:
                out[idx] = True
                break
    return out


random.seed(20261130)
rng = np.random.default_rng(5)
cases = 0
for n in (9, 15, 21, 27, 30, 45, 63, 90, 105, 126, 135, 210, 225, 315, 12, 36, 60, 100):
    for m in (5, 8, 10, 11):
        for rep in range(3):
            if rep == 0:
                B = [random.randrange(n) for _ in range(m)]
            elif rep == 1:
                half = [random.randrange(n) for _ in range(m // 2)]
                B = sorted(half + half + ([random.randrange(n)] if m % 2 else []))
            else:
                g = random.choice([d for d in divisors(n) if d > 1])
                B = [(random.randrange(n // g) * g + random.choice([0, 1])) % n for _ in range(m)]
            a, per = bad_set(B, n, rng)
            b = slow_bad(B, n)
            assert (a == b).all(), (n, B)
            cases += 1
            if rep == 1 and m == 10:
                print(n, B, int(a.sum()), flush=True)
print("cases agreed (whole bad sets equal):", cases)
