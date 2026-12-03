# Role R, Statement 3, clause by clause, by exact counts (every signing, every divisor):
#  (i)   odd m: every signing of N(B) is bad at a fully live divisor d > 1 prime to 3 (even m: every signing of N'(B));
#  (ii)  the fully live divisors have different patterns; the level v_p(d) is live for every prime p of a fully live d;
#  (iii) for every fully live d: the number of signings bad at d is 0 if m < need(e), and at most 2^m*T3 and at most 2^m*T1
#        (each term separately, exact fractions); Q2's Lemma 5: at least 1 + s(e) cells.
# The clauses (ii), (iii) are checked for every fully live divisor, also those divisible by 3 (said apart in the output).
# usage: live_r.py SEED NCASES MMIN MMAX
import sys, random
from fractions import Fraction as Fr
from math import comb
import numpy as np
from count_r import bad_at, divisors, sum_array

def c_one(r): return Fr(1) if r <= 0 else Fr(comb(r, r // 2), 2 ** r)
def c_star(r): return Fr(1, 2) if r <= 0 else Fr(comb(r, r // 2), 2 ** r)
def gamma(m, N): return max(2 * c_one(r) * c_one(max(m - 2 * r, r) - 2 * (N - 3)) for r in range(1, (m - 1) // 2 + 1))
def prime_factors(d):
    out = {}; p = 3
    while d > 1:
        while d % p == 0: out[p] = out.get(p, 0) + 1; d //= p
        p += 2
    return out

def live_levels(B, n, p):
    v = prime_factors(n).get(p, 0); out = []
    for i in range(1, v + 1):
        cl = {}
        for b in B: cl.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(s) == p for s in cl.values()): out.append(i)
    return out

def analyse(B, n):
    # for every divisor d > 1: (fully live?, pattern or None, number of cells)
    res = {}
    for d in divisors(n):
        if d == 1: continue
        pf = prime_factors(d); g = 1
        for p in pf: g *= p
        d0 = d // g; cells = {}
        for b in B: cells.setdefault(b % d0, []).append(b)
        full = True
        for p in pf:
            if not any(len(set(b % (d0 * p) for b in c)) == p for c in cells.values()): full = False
        if not full: res[d] = (False, None, len(cells)); continue
        pat = []
        for p in sorted(pf):
            ll = live_levels(B, n, p)
            assert pf[p] in ll, ('level not live', B, n, d, p)        # clause (ii), first half
            pat.append((p, ll.index(pf[p]) + 1))
        res[d] = (True, tuple(pat), len(cells))
    return res

ST = {'multisets': 0, 'fully live d': 0, 'fully live d prime to 3': 0, 'with a bad signing': 0, 'with a bad signing, prime to 3': 0,
      'T3 smaller': 0, 'T1 smaller': 0, 'equal': 0, 'need: m < need and a signing': 0, 'viol': 0, 'two primes or more, with a signing': 0}
MAXR = {'T3': (Fr(0), None), 'T1': (Fr(0), None), 'min': (Fr(0), None), 'T3, prime to 3': (Fr(0), None), 'T1, prime to 3': (Fr(0), None)}
VIOL = []
def run(B, n, tag):
    m = len(B); ST['multisets'] += 1
    res = analyse(B, n); divs = divisors(n)
    bad = {d: bad_at(B, d) for d in divs}
    pats = [r[1] for r in res.values() if r[0]]
    if len(pats) != len(set(pats)): ST['viol'] += 1; VIOL.append(('(ii) patterns not different', n, B))
    cover = np.zeros(1 << m, dtype=bool); N = np.zeros(1 << m, dtype=bool)
    for d in divs:
        if d % 3: N |= bad[d]
        if d > 1 and d % 3 and res[d][0]: cover |= bad[d]
    tot = sum_array(m, set(range(m)))
    target = N & (tot != 0)       # N'(B); for odd m this is N(B)
    if (target & ~cover).any(): ST['viol'] += 1; VIOL.append(('(i) a signing of N (N\') bad at no fully live d prime to 3', n, B))
    for d, (fl, pat, ncell) in res.items():
        if not fl: continue
        ST['fully live d'] += 1; p3 = d % 3 != 0
        if p3: ST['fully live d prime to 3'] += 1
        q = pat[-1][0]; s = max((j - 1) * (p - 1) for p, j in pat); npr = len(pat)
        need = q + 2 * s if (s > 0 or npr == 1) else q + 1
        kap = s + q - 1; kp = kap + (1 if npr >= 2 else 0); Nst = s + q
        cnt = int(bad[d].sum())
        if ncell < 1 + s: ST['viol'] += 1; VIOL.append(('Lemma 5: cells', n, B, d))
        if cnt == 0: continue
        ST['with a bad signing'] += 1
        if p3: ST['with a bad signing, prime to 3'] += 1
        if npr >= 2: ST['two primes or more, with a signing'] += 1
        if m < need: ST['need: m < need and a signing'] += 1; ST['viol'] += 1; VIOL.append(('need', n, B, d)); continue
        t3 = Fr(1, 2 ** (kp - 1)) * c_star(m - 2 * kp + 2); t1 = Fr(1, 2 ** (Nst - 2)) * gamma(m, Nst)
        sh = Fr(cnt, 2 ** m)
        if sh > t3: ST['viol'] += 1; VIOL.append(('T3 exceeded', n, B, d, pat, cnt))
        if sh > t1: ST['viol'] += 1; VIOL.append(('T1 exceeded', n, B, d, pat, cnt))
        ST['T3 smaller' if t3 < t1 else 'T1 smaller' if t1 < t3 else 'equal'] += 1
        for key, val in (('T3', sh / t3), ('T1', sh / t1), ('min', sh / min(t3, t1))):
            if val > MAXR[key][0]: MAXR[key] = (val, (n, tuple(sorted(B)), d, pat, cnt))
        if p3:
            for key, val in (('T3, prime to 3', sh / t3), ('T1, prime to 3', sh / t1)):
                if val > MAXR[key][0]: MAXR[key] = (val, (n, tuple(sorted(B)), d, pat, cnt))

seed, nc, lo, hi = (int(a) for a in sys.argv[1:5]); rng = random.Random(seed)
for i in range(nc):
    n = rng.choice([5, 25, 35, 35, 125, 175, 245, 385, 15, 45, 75, 105, 225, 55, 65, 49])
    m = rng.randint(lo, hi); r = rng.random()
    if r < 0.4:
        sup = [rng.randrange(n) for _ in range(rng.randint(2, 9))]; B = [rng.choice(sup) for _ in range(m)]
    elif r < 0.6:
        # a heavy class with single elements at the primes of n
        pf = list(prime_factors(n)); base = rng.randrange(n); B = [base] * m
        for t in range(m):
            if rng.random() < 0.6:
                p = rng.choice(pf); B[t] = (base + (n // p) * rng.randrange(p)) % n if rng.random() < 0.7 else (base + (n // p ** prime_factors(n)[p]) * rng.randrange(p ** prime_factors(n)[p])) % n
    elif r < 0.75 or len(prime_factors(n)) < 2 or any(v > 1 for v in prime_factors(n).values()):
        # every residue of a prime, with repetitions
        p = rng.choice(list(prime_factors(n))); B = [(rng.randrange(n // p) * p + (t % p)) % n if rng.random() < 0.3 else (t % p) * (n // p) % n for t in range(m)]
    else:
        # lines: n squarefree with two primes or more; a union of signed lines {c + k*n/p}, cancelling pairs taken out at random
        pf = list(prime_factors(n)); signed = []
        for _ in range(rng.randint(2, 4)):
            p = rng.choice(pf); c = rng.randrange(n) if rng.random() < 0.5 else 0; sg = rng.choice([1, -1])
            signed += [((c + k * (n // p)) % n, sg) for k in range(p)]
        for b in set(x[0] for x in signed):
            while (b, 1) in signed and (b, -1) in signed and rng.random() < 0.7:
                signed.remove((b, 1)); signed.remove((b, -1))
        B = [x[0] for x in signed] + [rng.randrange(n) for _ in range(rng.randint(0, 1))]
        if not (lo <= len(B) <= hi): continue
    if False:
        p = rng.choice(list(prime_factors(n))); B = [(rng.randrange(n // p) * p + (t % p)) % n if rng.random() < 0.3 else (t % p) * (n // p) % n for t in range(m)]
    run(B, n, i)
print(f"seed {seed}, {nc} multisets of {lo} to {hi} elements on Z_5, ..., Z_385 (some moduli divisible by 3); every signing, every divisor")
for k, v in ST.items(): print(f"  {k}: {v}")
for k, (v, w) in MAXR.items(): print(f"  largest count / (2^m * {k}): {float(v):.4f} = {v} at {w}")
print("VIOLATIONS:", len(VIOL))
for v in VIOL[:20]: print("  ", v)
