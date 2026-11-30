r"""R1064, a test of (U10) of Lemma A+: for a multiset X of ten elements on a modulus prime to 3 and every signing of N'(X),
the gcd of the divisors at which the signing is bad is itself such a divisor (ASSERTED).  Families: five pairs in the five
classes modulo 5 (ten equal signs are bad at 5), with the residues at the other primes equal inside pairs, equal for all, or
random; a full group (4,1^6) at 7 whose class of four is (1,1,1,1) modulo 5 with the single elements in the fifth class.
usage: t_u10.py SEED SECONDS"""
import sys, time, random
from math import gcd
from functools import reduce
import numpy as np
import lib20, t_pairs
def crtm(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods): x += r * (n // q) * pow(n // q, -1, q)
    return x % n
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
cnt = 0; nonempty = 0; multi = 0; maxdiv = 0
forms = {}
MODS = [(5, 7), (5, 7, 11), (5, 7, 13), (25, 7), (5, 49), (5, 7, 11, 13), (5, 11, 13), (25, 7, 11)]
while time.time() - t0 < secs:
    mods = rng.choice(MODS); n = 1
    for q in mods: n *= q
    kind = rng.random(); X = []
    if kind < 0.6:
        how = [rng.choice(['pair', 'all', 'rand']) for _ in mods]
        allr = [rng.randrange(q) for q in mods]
        for t in range(5):
            pr = [rng.randrange(q) for q in mods]
            for _ in (0, 1):
                res = []
                for k, q in enumerate(mods):
                    if q % 5 == 0: res.append(t if q == 5 else (5 * t + 2) % 25 if rng.random() < 0.5 else t + 5 * rng.randrange(5))
                    elif how[k] == 'pair': res.append(pr[k])
                    elif how[k] == 'all': res.append(allr[k])
                    else: res.append(rng.randrange(q))
                X.append(crtm(res, mods))
    elif 7 in mods or 49 in mods:
        for i in range(10):
            res = []
            for q in mods:
                if q % 7 == 0: res.append(0 if i < 4 else i - 3)
                elif q % 5 == 0: res.append(i + 1 if i < 4 else 0)
                else: res.append(rng.choice([0, 0, 1]))
            X.append(crtm(res, mods))
    else: continue
    bx = t_pairs.bad_all(X, n, t_pairs.SX); sums = t_pairs.SX.sum(axis=1)
    divs = [d for d in bx if d > 1]
    M = np.array([bx[d] for d in divs]); bad_any = M.any(axis=0) & (sums != 0)
    cnt += 1
    if bad_any.any(): nonempty += 1
    for idx in np.nonzero(bad_any)[0]:
        D = [d for d, row in zip(divs, M) if row[idx]]
        g = reduce(gcd, D)
        assert g in D, (X, n, D)
        gg = g; k5 = 0; l7 = 0
        while gg % 5 == 0: gg //= 5; k5 += 1
        while gg % 7 == 0: gg //= 7; l7 += 1
        assert gg == 1 and k5 >= 1, (X, n, D)      # after the reports: the least divisor is 5^i or 7^l * 5^k, k >= 1
        forms[(l7 > 0)] = forms.get((l7 > 0), 0) + 1
        if len(D) > 1: multi += 1
        maxdiv = max(maxdiv, len(D))
print('multisets of ten elements checked: %d in %.0f s; with N\' not empty: %d; signings of N\' bad at more than one divisor: %d (the largest number of divisors of one signing: %d); the gcd of its divisors was one of them every time (asserted)' % (cnt, time.time() - t0, nonempty, multi, maxdiv))
print('the least divisor of each signing of N\' was a power of 5 (%d signings) or 7^l * 5^k with k >= 1 (%d signings) (asserted)' % (forms.get(False, 0), forms.get(True, 0)))
