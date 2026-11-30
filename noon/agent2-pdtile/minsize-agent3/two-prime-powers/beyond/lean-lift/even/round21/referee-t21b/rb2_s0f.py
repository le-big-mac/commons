# Second look: Remark S0 (the first referee's): for every multiset of twenty-one elements and q in {11, 13, 17, 19}
# with a live level, no signing is bad at a divisor in which the exponent of q is above a_q, whatever the cofactor.
# Random multisets on moduli q^3 * q2^2 * 3 * 5 * 7 with a planted full group of q at level 1 or 2 and few classes
# at the deeper levels and at the other primes.  usage: rb2_s0.py SEED SECONDS      (referee's own)
import sys, time, random
from math import prod
import numpy as np
import rb_cnt as C

seed = int(sys.argv[1])
limit = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
M = 21


def surj(k, q):
    """k labels onto all of range(q) (k >= q), at random"""
    lab = list(range(q)) + [rng.randrange(q) for _ in range(k - q)]
    rng.shuffle(lab)
    return lab


def crt(resid, mods):
    n = prod(mods)
    out = [0] * M
    for r, mo in zip(resid, mods):
        c = n // mo
        inv = pow(c, -1, mo)
        for i in range(M):
            out[i] = (out[i] + r[i] * c * inv) % n
    return out, n


def few(mo):
    cl = rng.sample(range(mo), rng.choice([1, 1, 2, 3]))
    return [rng.choice(cl) for _ in range(M)]


n_ms = 0
n_div = 0
n_at = 0
two_live = 0
by_q = {}
while time.time() - t0 < limit:
    q = rng.choice([11, 13, 17, 19])
    L = rng.choice([1, 1, 2])
    idx = list(range(M))
    rng.shuffle(idx)
    d = [[0] * M for _ in range(3)]
    if L == 1:
        lab = surj(M, q)
        for i, x in zip(idx, lab):
            d[0][i] = x
        for lev in (1, 2):
            # deeper digits: constant on the classes of the level above with a chance, so that slices can vanish;
            # for 11 sometimes a second full group inside a class of eleven
            cl = rng.sample(range(q), rng.choice([1, 2, 3]))
            for i in range(M):
                d[lev][i] = rng.choice(cl)
    else:
        g = rng.randrange(q, M + 1)
        a, b = rng.sample(range(q), 2)
        ins, outs = idx[:g], idx[g:]
        lab = surj(g, q)
        for i, x in zip(ins, lab):
            d[0][i] = a
            d[1][i] = x
        cl = rng.sample(range(q), rng.choice([1, 2]))
        for i in outs:
            d[0][i] = b
            d[1][i] = rng.choice(cl)
        cl = rng.sample(range(q), rng.choice([1, 2, 3]))
        for i in range(M):
            d[2][i] = rng.choice(cl)
    if q == 11 and L == 1 and rng.random() < 0.5:
        # the structure ((11,1^10); 0) with the class of eleven split into eleven classes at level 2: two live levels
        big = idx[:11]
        labs = rng.sample(range(11), 11)
        for i in range(M):
            d[0][i] = labs[0]
        for x, i in zip(labs[1:], idx[11:]):
            d[0][i] = x
        for x, i in zip(range(11), big):
            d[1][i] = x
    rq = [d[0][i] + q * d[1][i] + q * q * d[2][i] for i in range(M)]
    q2 = rng.choice([p for p in (11, 13, 17, 19) if p != q])
    mods = [q ** 3, q2 * q2, 3, 5, 7]
    res = [rq, [x + q2 * y for x, y in zip(few(q2), few(q2))], few(3), few(5), few(7)]
    B, n = crt(res, mods)
    live = C.live_levels(B, q, n)
    assert live and live[0] == L, (q, L, live)
    aq = live[0]
    two_live += len(live) > 1
    hit = False
    for dv in C.divisors(n):
        f = C.factor(dv)
        e = f.get(q, 0)
        if e > aq:
            n_div += 1
            assert not C.mask_float(B, dv).any(), ("REFUTATION of Remark S0 (floating point)", q, aq, dv, B, n)
        elif e == aq and not hit and len(f) <= 2:
            if C.mask_at(B, dv) is not None:
                hit = True
    n_at += hit
    n_ms += 1
    by_q[q] = by_q.get(q, 0) + 1
print("seed %d: %d multisets of twenty-one elements (by q: %s; first live level 1 or 2; two live levels of q: %d); %d divisors with the exponent of q above a_q: no signing bad at any of them BY THE FLOATING-POINT EVALUATION of the sum (asserted); in %d of the multisets some signing is bad at a divisor with the exponent a_q (the test is not empty); seconds %.0f"
      % (seed, n_ms, sorted(by_q.items()), two_live, n_div, n_at, time.time() - t0))
