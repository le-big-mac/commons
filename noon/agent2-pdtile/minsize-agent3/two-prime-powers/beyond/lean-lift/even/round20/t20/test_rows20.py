"""T20: tests of the Rules and of the table (Theorem A20) by exact counts over all 2^20 signings (fast20.bad_sets).
usage: test_rows20.py SEED SECONDS KIND [MOD ...]     KIND: named | all | even | odd | built (the classes from random trees of 3-splits; added after the first runs)
For a multiset B with first split s at level j_0: F_0 = sum 0; N' = outside F_0, bad at some e > 1 prime to 3;
II = bad at some d with 3^j_0 || d; III = bad at some d with 3^(j_0+1) | d; E = three equal class sums other than 0;
S' = II outside F_0 and outside E.  ASSERTED for every multiset: (R0) every bad signing outside F_0 is in N', II or III;
|E| equals the column 'equal sums' when the three classes have even sizes, and E lies in II; |II \\ (F_0 + E)| (even
classes) or |II| (a class of one element, classes of mixed parity) is at most the column 'II other'; for two classes
II \\ F_0 lies in N'; |III \\ F_0| is at most the column III; |N'| <= 2178; the number of bad signings outside F_0 is
at most the row."""
import sys, time, random
import numpy as np
import fast20, lib20
from tables20 import row2 as row, ROW2 as ROW, SPLITS, NSTAR, S884H      # after the reports: the columns and rows as they now stand
seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
MODS = [int(x) for x in sys.argv[4:]] or [135, 405, 945, 2835]
rng = random.Random(seed)
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def first_split(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for b in B: cl.setdefault(b % 3 ** j, []).append(b)
        if len(cl) > 1: return j, cl
        j += 1
    return None, None
MAXP = {}; CNT = {}; H884 = [0, 0]
def check(B, n, tag=''):
    j0, cl = first_split(B, n)
    if j0 is None: s = (20,)
    else: s = tuple(sorted((len(v) for v in cl.values()), reverse=True))
    bs = fast20.bad_sets(B, n); F0 = bs[1]; N = 1 << 19; Bn = np.array(B)
    U = lambda ds: (np.any([bs[d] for d in ds], axis=0)) if ds else np.zeros(N, dtype=bool)
    ds = [d for d in bs if d > 1]
    bad = U(ds) & ~F0; Np = U([d for d in ds if d % 3]) & ~F0
    II = U([d for d in ds if j0 and v3(d) == j0]); III = U([d for d in ds if j0 and v3(d) > j0])
    assert not (bad & ~Np & ~II & ~III).any(), ('R0', B, n)
    e, ii, iii = row(s); c = lambda x: 2 * int(x.sum())
    assert c(Np) <= NSTAR and c(III & ~F0) <= iii and c(bad) <= ROW[s], (B, n, s, c(Np), c(III & ~F0), c(bad))
    A = fast20.signsf(20)
    if len(s) == 3:
        sums = [A[:, [i for i in range(20) if B[i] % 3 ** j0 == r]].sum(axis=1) for r in cl]
        E = (sums[0] == sums[1]) & (sums[1] == sums[2]) & (sums[0] != 0)
        if all(x % 2 == 0 for x in s):
            assert c(E) == e and not (E & ~II).any() and c(II & ~F0 & ~E) <= ii, (B, n, s, c(E), c(II & ~F0 & ~E))
            other = c(II & ~F0 & ~E)
            if s == (8, 8, 4) and len({b % 5 for b in B}) == 5 and all(sum(1 for b in B if b % 5 == r) == 4 for r in range(5)):   # (4,4,4,4,4) at level 1 of 5
                assert other <= S884H, (B, n, other); H884[0] += 1; H884[1] = max(H884[1], other)
        else:
            assert c(II) <= ii, (B, n, s, c(II)); other = c(II)
    else:
        assert not (II & ~F0 & ~Np).any(), (B, n, s); other = 0
    CNT[s] = CNT.get(s, 0) + 1
    m = MAXP.setdefault(s, [0, 0, 0, 0, None])
    m[0] = max(m[0], other); m[1] = max(m[1], c(III & ~F0)); m[2] = max(m[2], c(Np))
    if c(bad) > m[3]: m[3] = c(bad); m[4] = (n, sorted(B))
    if tag: print('%s: Z_%d %s first split %s at level %s: bad %d = %d + %d; N\' %d, II other %d, III outside F_0 %d, equal sums %s; row %d' % (tag, n, sorted(B), s, j0, c(bad) + c(F0), c(F0), c(bad), c(Np), other, c(III & ~F0), e if len(s) == 3 and all(x % 2 == 0 for x in s) else '-', ROW[s]), flush=True)
    return s
NAMED = [('the brief\'s multiset', 2835, [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]),
         ('my search C, with two single elements', 19845, [1662, 1662, 2925, 2925, 9060, 9639, 9639, 10253, 10253, 11895, 14676, 14676, 15328, 15328, 18621, 18621, 19587, 19587, 19749, 19749]),
         ('my search B, (12,4,4)', 2835, [215, 276, 972, 972, 1071, 1071, 1160, 1160, 1269, 1269, 2034, 2034, 2105, 2166, 2388, 2388, 2455, 2455, 2455, 2455]),
         ('my search B, (8,6,6)', 8505, [137, 231, 231, 1075, 1075, 1142, 1633, 1633, 2255, 2255, 2299, 2299, 2337, 2337, 6144, 6144, 6698, 6698, 6941, 7946]),
         ('the third referee\'s multiset for III of (16,2,2)', 8505, [1647, 1647, 1656, 1656, 2133, 2133, 2988, 2988, 3654, 3654, 5580, 5580, 6300, 6300, 8172, 8172, 1, 1, 2, 2]),
         ('my search A, (13,4,3)', 2835, [143, 390, 390, 399, 399, 521, 521, 946, 946, 1150, 1150, 1294, 1294, 1957, 1957, 2212, 2212, 2383, 2428, 2428]),
         ('my search A, (9,6,5)', 945, [52, 52, 405, 443, 443, 474, 474, 476, 476, 533, 533, 611, 611, 615, 615, 650, 889, 889, 907, 907])]
def gen(n, s):
    """a multiset with the classes of sizes s modulo 3 (j_0 = 1): pairs where the size allows, residues from small palettes"""
    qs = [q for p, q in lib20.ppfac(n)]; q3 = qs[0]; assert q3 % 3 == 0
    res = rng.sample(range(3), len(s)); B = []
    pal = {q: rng.sample(range(q), rng.randint(1, min(q, 6))) for q in qs if q % 3}
    pal3 = [3 * x for x in rng.sample(range(q3 // 3), rng.randint(1, min(q3 // 3, 6)))]
    for r, k in zip(res, s):
        left = k
        while left:
            x = lib_crt([(q3, (r + rng.choice(pal3)) % q3)] + [(q, rng.choice(pal[q]) if rng.random() < 0.9 else rng.randrange(q)) for q in pal])
            t = 2 if left >= 2 and rng.random() < 0.8 else 1
            B += [x] * t; left -= t
    return B
def lib_crt(res):
    x, Mm = 0, 1
    for q, r in res:
        t = ((r - x) * pow(Mm, -1, q)) % q; x += Mm * t; Mm *= q
    return x
def tree(m, level, maxlevel):
    """m digit strings for the levels level .. maxlevel-1 of the 3-tree, from random splits (test_l1715.py's)"""
    if level >= maxlevel: return [[] for _ in range(m)]
    if m <= 1 or rng.random() < (0.15 if m > 5 else 0.4):
        d = rng.randrange(3); return [[d] + t for t in tree(m, level + 1, maxlevel)] if m > 1 and rng.random() < 0.3 else [[d] + [rng.randrange(3) for _ in range(maxlevel - level - 1)]] * m
    r = rng.random()
    if m >= 3 and r < 0.35: parts = (m - 2, 1, 1)
    elif m >= 4 and r < 0.5: parts = (m - 2, 2)
    elif m >= 3 and r < 0.7: parts = (m - 2 * (m // 3), m // 3, m // 3)
    elif m >= 6 and r < 0.8: parts = (m - 4, 2, 2)
    else:
        a = rng.randint(1, m - 1); b = rng.randint(0, m - a); parts = tuple(x for x in (a, b, m - a - b) if x)
    out = []
    for d, k in zip(rng.sample(range(3), len(parts)), parts): out += [[d] + t for t in tree(k, level + 1, maxlevel)]
    return out
def gen_built(n, s):
    """first split s at level 1; inside each class the 3-adic digits from a random tree of splits; other primes by palette"""
    a = v3(n); rest = [q for p, q in lib20.ppfac(n) if q % 3]; B = []
    for r, k in zip(rng.sample(range(3), len(s)), s):
        pal = {q: rng.sample(range(q), rng.randint(1, min(q, 4))) for q in rest}; memo = {}
        for dg in tree(k, 1, a):
            key = tuple(dg) if rng.random() < 0.85 else (tuple(dg), rng.random())
            if key not in memo: memo[key] = [(q, rng.choice(pal[q])) for q in rest]
            B.append(lib_crt([(3 ** a, (r + sum(d * 3 ** (i + 1) for i, d in enumerate(dg))) % 3 ** a)] + memo[key]))
    return B
def gen_h(n, s):
    """after the reports: ten pairs with the classes s modulo 3 and, two times in three, (4,4,4,4,4) modulo 5; (4,4,4,2,2,2,2) modulo 7 half the time"""
    qs = [q for p, q in lib20.ppfac(n)]; q3 = qs[0]; res3 = rng.sample(range(3), 3); lab3 = [res3[t] for t, k in enumerate(s) for _ in range(k // 2)]
    lab5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] if rng.random() < 0.67 else [rng.randrange(5) for _ in range(10)]; rng.shuffle(lab5)
    lab7 = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6] if rng.random() < 0.5 else [rng.randrange(7) for _ in range(10)]; rng.shuffle(lab7)
    pal3 = [3 * x for x in rng.sample(range(q3 // 3), rng.randint(1, min(q3 // 3, 5)))]; B = []
    for u in range(10):
        res = [(q3, (lab3[u] + rng.choice(pal3)) % q3)] + [(q, (lab5[u] if q == 5 else lab7[u] if q == 7 else 0) % q) for q in qs[1:]]
        x = lib_crt(res); B += [x, x]
    return B
t0 = time.time()
if kind == 'named':
    for name, n, B in NAMED: check(B, n, name)
else:
    pool = [s for s in SPLITS if len(s) > 1 and (kind in ('all', 'built') or (kind == 'even') == all(x % 2 == 0 for x in s))]
    if kind == 'changed': pool = [(8, 8, 4), (8, 8, 4), (10, 6, 4), (10, 8, 2), (8, 8, 4)]
    if kind == 'built': pool = [s for s in pool if not all(x % 2 == 0 for x in s)] * 3 + pool
    k = 0
    while time.time() - t0 < secs:
        s = pool[k % len(pool)]; k += 1; n = rng.choice(MODS)
        B = gen(n, s) if kind not in ('built', 'changed') else (gen_built(n, s) if kind == 'built' else gen_h(n, s))
        if kind not in ('built', 'changed') and rng.random() < 0.3:                       # a neighbour of a named multiset instead
            name, n, B = rng.choice(NAMED[:1] + NAMED[2:3]); B = list(B)
            for _ in range(rng.randint(1, 2)):
                i = rng.randrange(20); x = rng.randrange(n)
                for jx in [jj for jj in range(20) if B[jj] == B[i]][:2]: B[jx] = x
        check(B, n)
    print('seed %d kind %s moduli %s: %d multisets in %.0f seconds; no assertion failed' % (seed, kind, MODS, sum(CNT.values()), time.time() - t0))
    if H884[0]: print('(8,8,4) under (4,4,4,4,4) at 5: %d multisets, the largest |S\'| met %d, asserted at most %d' % (H884[0], H884[1], S884H))
    print('| first split | multisets | II other: met / column | III: met / column | N\': met | bad outside F_0: met / row |'); print('|---|---|---|---|---|---|')
    for s in SPLITS:
        if s in MAXP:
            e, ii, iii = row(s); m = MAXP[s]
            print('|', str(s).replace(' ', ''), '|', CNT[s], '|', m[0], '/', ii, '|', m[1], '/', iii, '|', m[2], '|', m[3], '/', ROW[s], '|')
