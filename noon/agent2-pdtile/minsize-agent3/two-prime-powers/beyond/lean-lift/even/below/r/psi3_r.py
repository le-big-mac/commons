# Role R, Statement 3: the bound U(m) for |N(B)|, m odd, as an exact sum over the patterns prime to 3
# (min of root/three's Lemma B / B+ term and root/one's Lemma C term), in fractions; held against the numbers
# NU(m) of the texts for m <= 23 and against exact counts on moduli prime to 3 (every signing, every divisor).
# usage: psi3_r.py MMAX NCASES SEED
import sys, random
from fractions import Fraction as Fr
from math import comb
import numpy as np
from rules_r import NUo
from count_r import bad_at, divisors

def c_one(r):    # root/one: c_r = 1 for r <= 0
    return Fr(1) if r <= 0 else Fr(comb(r, r // 2), 2 ** r)
def c_star(r):   # root/three: c*_r = 1/2 for r <= 0
    return Fr(1, 2) if r <= 0 else Fr(comb(r, r // 2), 2 ** r)

def gamma(m, N):
    return max(2 * c_one(r) * c_one(max(m - 2 * r, r) - 2 * (N - 3)) for r in range(1, (m - 1) // 2 + 1))

def primes_from5(top):
    return [p for p in range(5, top + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def patterns(m):
    # all patterns prime to 3 (prime -> rank) with need <= m, as (q, s, number of primes)
    out = []; ps = primes_from5(m)
    for qi, q in enumerate(ps):
        smax = (m - q) // 2
        def rec(i, s, npr, jq):
            if i < 0:
                sq = (jq - 1) * (q - 1); st = max(s, sq)
                out.append((q, st, npr + 1)); return
            p = ps[i]
            rec(i - 1, s, npr, jq)
            j = 1
            while (j - 1) * (p - 1) <= smax:
                rec(i - 1, max(s, (j - 1) * (p - 1)), npr + 1, jq); j += 1
        j = 1
        while (j - 1) * (q - 1) <= smax:
            rec(qi - 1, 0, 0, j); j += 1
    return out

def U(m):
    tot = Fr(0); n_pat = 0; by = {}
    for q, s, npr in patterns(m):
        need = q + 2 * s if (s > 0 or npr == 1) else q + 1
        if m < need: continue
        kap = s + q - 1; kp = kap + (1 if npr >= 2 else 0); Nst = s + q
        t3 = Fr(1, 2 ** (kp - 1)) * c_star(m - 2 * kp + 2)
        t1 = Fr(1, 2 ** (Nst - 2)) * gamma(m, Nst)
        t = min(t3, t1); tot += t; n_pat += 1
        by[(q, s, npr >= 2)] = by.get((q, s, npr >= 2), 0) + t
    return tot, n_pat, by

MMAX = int(sys.argv[1]); NC = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
Uval = {}
print("m (odd): patterns prime to 3 with need <= m; floor(2^m * sum); the texts' NU(m); not below; sum * sqrt(m)... as a share of M(m)")
for m in range(5, MMAX + 1, 2):
    tot, n_pat, by = U(m); Uval[m] = int(tot * 2 ** m)
    nu = NUo.get(m)
    big = sorted(by.items(), key=lambda kv: -kv[1])[:3]
    print(f"m={m:2d}: patterns {n_pat:5d}; U(m) = {Uval[m]:12d}; NU(m) in the texts: {nu}; not below: {None if nu is None else Uval[m] >= nu};"
          f" U/M(m) = {float(tot * 2 ** m / comb(m, m // 2)):.4f}; largest (q, s, composite): " + ", ".join(f"{k}: {float(v * 2 ** m / comb(m, m // 2)):.4f}" for k, v in big))

# exact counts of N(B) on moduli prime to 3
def count_N(n, elems):
    m = len(elems); N = np.zeros(1 << m, dtype=bool)
    for d in divisors(n): N |= bad_at(elems, d)
    return int(N.sum())
best = {}
def note(m, cnt, what):
    if cnt > best.get(m, (-1, None))[0]: best[m] = (cnt, what)
ncase = 0
for m in range(5, 20, 2):
    # designed: heavy at 5; heavy at 5 and 7; heavy at 5, 7, 11
    el = [0] * (m - 4) + [1, 2, 3, 4]; note(m, count_N(5, el), 'heavy at 5 on Z_5'); ncase += 1
    if m >= 7:
        el = [0] * (m - 10) + [7, 14, 21, 28] + [5 * k for k in range(1, 7)] if m >= 11 else [0] * (m - 6) + list(range(1, 7))
        note(m, count_N(35 if m >= 11 else 7, el), 'heavy at 5 and 7 on Z_35' if m >= 11 else 'heavy at 7 on Z_7'); ncase += 1
    if m >= 11:
        el = [0] * (m - 8) + [7, 14, 21, 28] + [5, 10, 15, 20]   # 4 singles of 5 inside; 7: classes
        note(m, count_N(35, el), 'designed on Z_35'); ncase += 1
for i in range(NC):
    n = rng.choice([5, 25, 35, 35, 55, 175, 385]); m = rng.choice([5, 7, 9, 11, 13, 15, 17])
    if rng.random() < 0.5:
        sup = [rng.randrange(n) for _ in range(rng.randint(2, 8))]; el = [rng.choice(sup) for _ in range(m)]
    else:
        h = rng.randint(max(1, m - 12), m - 4); base = rng.randrange(n)
        el = [base] * h + [(base + rng.choice([n // p for p in (5, 7, 11) if n % p == 0]) * rng.randrange(1, 11)) % n for _ in range(m - h)]
    note(m, count_N(n, el), (n, tuple(sorted(el)))); ncase += 1
print(f"exact counts of |N(B)| on moduli prime to 3: {ncase} multisets")
viol = 0
for m in sorted(best):
    ok = best[m][0] <= Uval[m]; viol += (not ok)
    print(f"m={m:2d}: largest |N(B)| counted {best[m][0]:8d} ({best[m][1]}); U(m) = {Uval[m]}; count <= U: {ok}; NU(m) of the texts {NUo.get(m)}")
print("VIOLATIONS:", viol)
