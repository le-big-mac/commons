# t_ineq.py: the elementary inequalities used in the proof of Theorem 2 (exact fractions).
from fractions import Fraction as F
from math import comb
import random
def P(n, t):
    if abs(t) > n or (n + t) % 2: return F(0)
    return F(comb(n, (n + t) // 2), 2 ** n)
ok1 = all(P(n, c) <= F(1, 4) for n in range(2, 201, 2) for c in range(-n, n + 1) if c != 0)
ok2 = all(P(n, 0) + P(n, 4) <= F(1, 2) for n in range(2, 401, 2))
ok3 = all(P(n, a) + P(n, b) <= F(1, 2) for n in range(1, 61) for a in range(-n, n + 1) for b in range(-n, n + 1) if a != 0 and b != 0 and a != b and a != -b)
print('(s3) P_n(c) <= 1/4, n even <= 200, c != 0:', ok1, '; P_n(0) + P_n(4) <= 1/2, n even <= 400:', ok2, '; P_n(a) + P_n(b) <= 1/2 for a, b != 0, a != +-b, n <= 60:', ok3)
rng = random.Random(7)
def symm(par, zero_ok):
    # a random symmetric sub-probability on the integers of parity par in [-9, 9], every value <= 1/2
    pts = [t for t in range(1, 10) if t % 2 == par]
    k = rng.randrange(1, 4); ch = rng.sample(pts, min(k, len(pts)))
    w = [rng.randrange(1, 10) for _ in ch]; tot = sum(w)
    mass = F(rng.randrange(5, 11), 10)
    mu = {}
    m0 = F(0)
    if par == 0 and zero_ok and rng.random() < .5:
        m0 = F(rng.randrange(0, 6), 10) * mass; mu[0] = m0
    for t, x in zip(ch, w):
        mu[t] = mu[-t] = (mass - m0) * F(x, tot) / 2
    return mu
def conv(a, b):
    out = {}
    for x, p in a.items():
        for y, q in b.items(): out[x + y] = out.get(x + y, 0) + p * q
    return out
worst1 = F(0); worst2 = F(0); n1 = n2 = 0
for _ in range(20000):
    # (L1): c even != 0, rho symmetric (any parity), mass <= 1: sum_w rho(w) P_n(c + w) <= 1/4
    par = rng.randrange(2); rho = symm(par, True)
    n = rng.randrange(1, 9); c = rng.choice([-6, -4, -2, 2, 4, 6])
    val = sum(p * P(n, c + w) for w, p in rho.items()); worst1 = max(worst1, val); n1 += 1
    assert val <= F(1, 4), (rho, n, c)
    # (L2): rho = mu_1 * ... * mu_j, j >= 2, mu_i symmetric, mu_i(0) = 0, values <= 1/2: rho(-c) <= 3/8 for c != 0
    j = rng.randrange(2, 5)
    mus = [symm(rng.randrange(2), False) for _ in range(j)]
    r = mus[0]
    for m in mus[1:]: r = conv(r, m)
    for c in range(-12, 13):
        if c != 0:
            worst2 = max(worst2, r.get(-c, 0)); n2 += 1
            assert r.get(-c, 0) <= F(3, 8), (mus, c)
print('(L1) on %d random cases: largest value %s (bound 1/4); (L2) on %d random cases: largest value %s (bound 3/8)' % (n1, worst1, n2, worst2))
