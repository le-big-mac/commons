# Referee of section 5: Theorem B (with the term |G|), Theorem A (a), (b), (c), the two remarks,
# by exact counts over all signings.  Definitions from the text.
import itertools, random, sys, time
from fractions import Fraction as F
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

random.seed(5)
t0 = time.time()


def b_(u):
    r = 1
    for p in range(5, 2 * u + 2):
        if all(p % q for q in range(2, int(p ** 0.5) + 1)):
            r *= 1 + (2 * u) // (p - 1)
    return r


W40 = sum(F(b_(u) - b_(u - 1), 4 ** u) for u in range(1, 41))  # a lower bound for W'


def pm(m):
    return F(1, 3) + F(2, 3) * F(-1, 2) ** m


def split2(n):
    K = 0
    while n % 2 == 0:
        n //= 2
        K += 1
    return K, n


def Gset(exps, K, nodd):
    m = len(exps)
    S = signs(m)
    out = np.zeros(2 ** m, dtype=bool)
    e = np.asarray(exps, dtype=np.int64)
    for c in divisors(nodd):
        ok = np.ones(2 ** m, dtype=bool)
        T = tableZ(c)
        for r in range(2 ** K):
            idx = np.nonzero(e % 2 ** K == r)[0]
            if len(idx) == 0:
                continue  # the zero polynomial is divisible by Phi_c
            ok &= ~((S[:, idx] @ T[e[idx] % c]) != 0).any(axis=1)
        out |= ok
    return out


stats = {'B_cases': 0, 'B_equal': 0, 'A_cases': 0, 'exc_pairs': 0}
minshare = {}
bycase = {}


def check(exps, n, tag):
    m = len(exps)
    K, nodd = split2(n)
    badn = bad_on(exps, n)
    badodd = bad_on(exps, nodd)
    G = Gset(exps, K, nodd)
    lhs, rhs = int(badn.sum()), 2 * int(badodd.sum()) - int(G.sum())
    stats['B_cases'] += 1
    bycase[tag] = bycase.get(tag, 0) + 1
    if lhs > rhs:
        print("THEOREM B FAILS", exps, n, lhs, rhs)
        sys.exit(1)
    if lhs == rhs:
        stats['B_equal'] += 1
    # G is a subset of Bad_{n'} (sum of the class masks) -- sanity
    assert not (G & ~badodd).any()
    if m >= 1:
        stats['A_cases'] += 1
        good = 2 ** m - lhs
        exc = (m == 2 and (exps[0] - exps[1]) % 2 ** K != 0)
        if exc:
            stats['exc_pairs'] += 1
            if good != 0:
                print("THEOREM A (b) FAILS", exps, n)
                sys.exit(1)
        else:
            if good == 0:
                print("THEOREM A (a) FAILS", exps, n)
                sys.exit(1)
        share = F(good, 2 ** m)
        if m == 1 and share != 1:
            print("m=1 share", exps, n); sys.exit(1)
        if m == 2 and not exc and share != F(1, 2):
            print("m=2 share", exps, n); sys.exit(1)
        if m == 3 and share < F(1, 2):
            print("THEOREM A (c) FAILS m=3", exps, n, share); sys.exit(1)
        if m == 4 and share < F(1, 4):
            print("THEOREM A (c) FAILS m=4", exps, n, share); sys.exit(1)
        if m >= 5 and share < pm(m - 1) - 2 * W40:
            print("THEOREM A (c) FAILS m>=5", exps, n, share); sys.exit(1)
        if not exc:
            key = m
            if key not in minshare or share < minshare[key][0]:
                minshare[key] = (share, exps, n)


# exhaustive: all multisets of m elements of Z_n
plan = {}
for n in range(1, 13):
    plan[n] = 6
for n in [14, 15, 16, 18]:
    plan[n] = 5
for n in [20, 21, 24, 28, 30, 32]:
    plan[n] = 4
for n in [36, 40, 48, 60, 64, 72]:
    plan[n] = 3
for n in sorted(plan):
    for m in range(0, plan[n] + 1):
        for ms in multisets(n, m):
            check(ms, n, 'exhaustive')
    if time.time() - t0 > 400:
        print("time limit reached in the exhaustive part at n =", n)
        break
print("exhaustive part: moduli", sorted(plan), "sizes up to", plan, "; cases:", bycase.get('exhaustive'))
# m = 7, 8 on a few small even moduli (exhaustive)
for n, m in [(2, 7), (2, 8), (4, 7), (6, 7), (4, 8), (8, 7), (6, 8)]:
    if time.time() - t0 > 480:
        break
    for ms in multisets(n, m):
        check(ms, n, 'exhaustive-large-m n=%d m=%d' % (n, m))
# random exponents, not reduced modulo n, with repetitions
for _ in range(3000):
    if time.time() - t0 > 540:
        break
    n = random.choice([2, 4, 6, 8, 10, 12, 16, 18, 20, 24, 30, 36, 40, 42, 48, 60, 80, 90, 96, 120])
    m = random.randrange(0, 9)
    base = random.sample(range(3 * n), k=min(3 * n, random.randrange(1, 5)))
    exps = tuple(random.choice(base) if random.random() < 0.6 else random.randrange(3 * n) for _ in range(m))
    check(exps, n, 'random, exponents below 3n')
print("cases by kind:", bycase)
print("Theorem B with |G|: holds in all", stats['B_cases'], "cases; equality in", stats['B_equal'])
print("Theorem A (a), (b), (c): hold in all", stats['A_cases'], "cases with m >= 1; exceptional pairs met:", stats['exc_pairs'])
print("least share of good signings found, by m (not exceptional pairs):")
for m in sorted(minshare):
    print("  m =", m, ":", minshare[m][0], "at", minshare[m][1], "n =", minshare[m][2])

# Remark (sharpness on pairs) and Remark (attained shares)
e = (0, 1, 2)
bad = bad_on(e, 12)
S = signs(3)
print("exponents 0,1,2, n = 12: bad signings", int(bad.sum()), [tuple(int(x) for x in S[i]) for i in np.nonzero(bad)[0]],
      " Phi_3 =", cyclo(3), " Phi_6 =", cyclo(6), " Phi_4 =", cyclo(4), " Phi_12 =", cyclo(12))
print("  bad at 3:", int(bad_at(e, 3).sum()), " at 6:", int(bad_at(e, 6).sum()), " at 1, 2, 4, 12:",
      [int(bad_at(e, d).sum()) for d in (1, 2, 4, 12)])
e = (0, 0, 0, 1)
print("exponents 0,0,0,1, n = 2: bad signings", int(bad_on(e, 2).sum()), "of 16")
# pairs: |Bad_n|, |Bad_n'|, |G|
okp = True
for n in range(1, 65):
    K, nodd = split2(n)
    for a in range(n):
        for b in range(a + 1):
            e = (a, b)
            bn, bo, g = int(bad_on(e, n).sum()), int(bad_on(e, nodd).sum()), int(Gset(e, K, nodd).sum())
            if (a - b) % 2 ** K == 0:
                okp &= (bn, bo, g) == (2, 2, 2)
            else:
                okp &= (bn, bo, g) == (4, 2, 0)
print("pairs on Z_n, n <= 64: (|Bad_n|, |Bad_n'|, |G|) = (2,2,2) if 2^K | a-b, (4,2,0) otherwise:", okp)
print("seconds:", round(time.time() - t0))
