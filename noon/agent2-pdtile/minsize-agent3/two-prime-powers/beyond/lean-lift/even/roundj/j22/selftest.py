# Self-test of cnt22.py against another criterion: the remainder modulo the cyclotomic polynomial Phi_d
# (exact integers; Phi_d by exact division of x^d - 1), over ALL signings of small multisets, divisor by divisor.
# Stops on the first difference.
import sys, random
import numpy as np
import cnt22


def polydiv_exact(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]
        assert c % b[-1] == 0
        c //= b[-1]
        q[i] = c
        for k, bk in enumerate(b):
            a[i + k] -= c * bk
    assert all(x == 0 for x in a), "division not exact"
    return q


PHI = {}


def phi(d):
    if d not in PHI:
        p = [-1] + [0] * (d - 1) + [1]
        for e in cnt22.divisors(d):
            if e < d:
                p = polydiv_exact(p, phi(e))
        PHI[d] = p
    return PHI[d]


RED = {}


def red(d):
    """row r: the coefficients of x^r modulo Phi_d, r = 0..d-1 (integers)"""
    if d not in RED:
        ph = phi(d)
        deg = len(ph) - 1
        assert ph[-1] == 1
        low = np.array(ph[:-1], dtype=np.int64)
        R = np.zeros((d, max(deg, 1)), dtype=np.int64)
        if deg == 0:
            raise ValueError
        cur = np.zeros(deg, dtype=np.int64)
        cur[0] = 1
        for r in range(d):
            R[r] = cur
            lead = cur[-1]
            nxt = np.zeros(deg, dtype=np.int64)
            nxt[1:] = cur[:-1]
            nxt -= lead * low
            cur = nxt
        RED[d] = R
    return RED[d]


def brute(B, n):
    m = len(B)
    S = cnt22.signs(m)
    tot = np.zeros(1 << m, dtype=bool)
    per = {}
    for d in cnt22.divisors(n):
        R = red(d)
        V = S @ R[[b % d for b in B]]
        bd = ~V.any(axis=1)
        per[d] = int(bd.sum())
        tot |= bd
    s = S.sum(axis=1)
    return int(tot.sum()), int((tot & (s != 0)).sum()), per


random.seed(20261202)
tests = 0
moduli = [9, 15, 21, 27, 33, 35, 45, 63, 75, 81, 105, 135, 165, 189, 225, 243, 315, 385, 405, 495, 945, 1155, 2835, 3465]
for n in moduli:
    for m in [4, 6, 7, 8, 9, 10, 12]:
        for kind in range(4):
            if kind == 0:
                B = [random.randrange(n) for _ in range(m)]
            elif kind == 1:
                half = [random.randrange(n) for _ in range((m + 1) // 2)]
                B = (half + half)[:m]
            else:
                base = random.randrange(n)
                steps = [n // p for p in cnt22.factor(n)] + [n // (p * p) for p, a in cnt22.factor(n).items() if a > 1]
                B = [(base + random.choice(steps) * random.randrange(7) + random.choice(steps) * random.randrange(7)) % n
                     for _ in range(m)]
                if kind == 3:
                    B = (B[: (m + 1) // 2] * 2)[:m]
            r = cnt22.count(B, n)
            b2 = brute(B, n)
            if (r["bad"], r["outside"]) != b2[:2] or r["per"] != b2[2]:
                print("DIFFERENCE", n, B, r["bad"], r["outside"], b2)
                sys.exit(1)
            tests += 1
print("self-test: %d multisets on %d moduli, every signing and every divisor, cnt22 against the remainder modulo Phi_d: no difference"
      % (tests, len(moduli)))
