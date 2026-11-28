# Referee of section 5: Theorem B with |G| and Theorem A on larger m (up to 11), powers of 2 up to 64, structured random multisets.
import random, sys, time
from fractions import Fraction as F
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *
random.seed(77)
t0 = time.time()

def b_(u):
    r = 1
    for p in range(5, 2 * u + 2):
        if all(p % q for q in range(2, int(p ** 0.5) + 1)):
            r *= 1 + (2 * u) // (p - 1)
    return r
W40 = sum(F(b_(u) - b_(u - 1), 4 ** u) for u in range(1, 41))
def pm(m):
    return F(1, 3) + F(2, 3) * F(-1, 2) ** m
def split2(n):
    K = 0
    while n % 2 == 0:
        n //= 2; K += 1
    return K, n
def Gset(exps, K, nodd):
    m = len(exps); S = signs(m); out = np.zeros(2 ** m, dtype=bool); e = np.asarray(exps, dtype=np.int64)
    for c in divisors(nodd):
        ok = np.ones(2 ** m, dtype=bool); T = tableZ(c)
        for r in range(2 ** K):
            idx = np.nonzero(e % 2 ** K == r)[0]
            if len(idx):
                ok &= ~((S[:, idx] @ T[e[idx] % c]) != 0).any(axis=1)
        out |= ok
    return out
cases = {}; eq = 0; strict_gain = 0; minshare = {}
while time.time() - t0 < 150:
    n = random.choice([4, 8, 16, 32, 64, 12, 24, 48, 96, 20, 40, 80, 36, 72, 60, 120, 28, 56, 18, 30, 90])
    K, nodd = split2(n)
    m = random.randrange(5, 12)
    kind = random.choice(['few residues', 'cosets', 'uniform'])
    if kind == 'few residues':
        base = [random.randrange(n) for _ in range(random.randrange(1, 4))]
        exps = [random.choice(base) for _ in range(m)]
    elif kind == 'cosets':
        step = n // random.choice([d for d in divisors(n) if d > 1])
        c0 = random.randrange(n)
        exps = [(c0 + step * random.randrange(n) + (random.randrange(n) if random.random() < 0.1 else 0)) % n for _ in range(m)]
    else:
        exps = [random.randrange(2 * n) for _ in range(m)]
    badn = bad_on(exps, n); bo = bad_on(exps, nodd); G = Gset(exps, K, nodd)
    lhs, rhs = int(badn.sum()), 2 * int(bo.sum()) - int(G.sum())
    if lhs > rhs:
        print("THEOREM B FAILS", exps, n, lhs, rhs); sys.exit(1)
    eq += (lhs == rhs); strict_gain += (int(G.sum()) > 0 and lhs > int(bo.sum()))
    share = F(2 ** m - lhs, 2 ** m)
    if share < pm(m - 1) - 2 * W40:
        print("THEOREM A (c) FAILS", exps, n, share); sys.exit(1)
    if m not in minshare or share < minshare[m][0]:
        minshare[m] = (share, sorted(x % n for x in exps), n)
    cases[kind] = cases.get(kind, 0) + 1
print("Theorem B with |G| and Theorem A (c) (m = 5..11): no failure; cases by kind:", cases, "; equality in B:", eq,
      "; cases with G not empty and Bad_n larger than Bad_n':", strict_gain)
for m in sorted(minshare):
    print("  least share of good signings met, m =", m, ":", minshare[m][0], "=", float(minshare[m][0]), "at", minshare[m][1], "n =", minshare[m][2],
          " bound of (c):", float(pm(m - 1) - 2 * W40))
