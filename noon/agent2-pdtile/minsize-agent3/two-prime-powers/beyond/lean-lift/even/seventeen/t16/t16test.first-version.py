"""T16.  Tests of the table of first splits and of Lemma N16 on built and random multisets of sixteen elements.
Two instruments: 'exact' = t16lib.analyse (integer remainders modulo Phi_d, as T14's library); 'hash' = for each divisor d
the signed sum at an element of order d modulo a prime P = 1 mod n near 2^50 (a necessary condition for "bad at d"; a
nonzero sum passes with chance about phi(d)/P).  All signings with first sign +, doubled.
usage: t16test.py MODE SEED SECONDS KIND     MODE: exact | hash    KIND: rows | prime3 (moduli prime to 3) | row664 | row1222 | row862"""
import sys, time, random
import numpy as np
from collections import Counter
MODE, seed, secs, KIND = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
rng = random.Random(seed)
def v(p, d):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k
src = open('s16slots.py').read()
exec(src.split("CM = {}")[0].split("rng = random.Random(seed)")[1])   # is_prime, factor, divisors, modinfo
idx = np.arange(1 << 15, dtype=np.int64)
AI = np.ones((len(idx), 16), dtype=np.int64); AI[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(15)[None, :]) & 1)
SUM = AI.sum(axis=1)
def masks(B, n):
    if MODE == 'exact':
        import t16lib
        A, bm = t16lib.badmasks(B, n); return bm
    P, divs, w, f, pk, idem = modinfo(n); h = AI @ w[np.array(B) % n]; z = (h % P) == 0
    return {d: z[:, j] for j, d in enumerate(divs)}
def split3(B, n):
    k = 1
    while n % 3 ** k == 0:
        cl = Counter(b % 3 ** k for b in B)
        if len(cl) > 1: return k, cl
        k += 1
    return None, None
def struct5(B, n):
    """first live level of 5 and its structure: (sorted sizes of full groups, sizes of the other classes)"""
    i = 1
    while n % 5 ** i == 0:
        groups = {}
        for b in B: groups.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
        full = sorted((tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == 5), reverse=True)
        if full: return i, tuple(full)
        i += 1
    return None, ()
TABLE = {  # split: (bound for II outside F_0 [None: two classes, not added], bound for III outside F_0, row); * = outside N'(B) too
 (16,): (0, 0, 136), (15, 1): (None, 0, 136), (14, 2): (None, 1228, 1364), (13, 3): (None, 1886, 2022), (12, 4): (None, 924, 1060),
 (11, 5): (None, 2092, 2228), (10, 6): (None, 1384, 1520), (9, 7): (None, 2028, 2164), (8, 8): (None, 1184, 1320),
 (14, 1, 1): (1202, 0, 1338), (13, 2, 1): (0, 0, 136), (12, 3, 1): (990, 0, 1126), (12, 2, 2): ('1618*', '584*', 2338),
 (11, 4, 1): (932, 0, 1068), (11, 3, 2): (694, 936, 1766), (10, 5, 1): (920, 0, 1056), (10, 4, 2): (1728, 480, 2344),
 (10, 3, 3): (990, 664, 1790), (9, 6, 1): (1016, 0, 1152), (9, 5, 2): (368, 1140, 1644), (9, 4, 3): (1136, 756, 2028),
 (8, 7, 1): (910, 0, 1046), (8, 6, 2): (1720, 448, 2304), (8, 5, 3): (920, 828, 1884), (8, 4, 4): (1880, 288, 2304),
 (7, 7, 2): (338, 924, 1398), (7, 6, 3): (936, 832, 1904), (7, 5, 4): (1038, 768, 1942), (6, 6, 4): (1892, 336, 2364), (6, 5, 5): (1012, 768, 1916)}
def analyse(B, n):
    bm = masks(B, n); F0 = SUM == 0; z = np.zeros(len(idx), dtype=bool); N, II, III = z.copy(), z.copy(), z.copy()
    j0, cl = split3(B, n)
    for d, m in bm.items():
        k = v(3, d)
        if k == 0: N |= m
        elif j0 is None or k < j0: assert not (m & ~N).any(), ('Lemma T, low level', B, n, d)
        elif k == j0: II |= m
        else: III |= m
    c2 = lambda m: 2 * int(m.sum())
    r = dict(split=tuple(sorted(cl.values(), reverse=True)) if cl else (16,), Np=c2(N & ~F0), II=c2(II & ~F0), III=c2(III & ~F0), IIx=c2(II & ~F0 & ~N), IIIx=c2(III & ~F0 & ~N),
             beyond=c2((N | II | III) & ~F0))
    if cl and len(cl) == 3:
        sums = [AI[:, [i for i, b in enumerate(B) if b % 3 ** j0 == c]].sum(axis=1) for c in cl]
        eq = (sums[0] == sums[1]) & (sums[1] == sums[2]); r['S'] = c2(II & ~F0 & ~N & ~eq); r['T'] = c2(II & ~F0 & eq)
    i1, st = struct5(B, n); r['st5'] = st
    if i1: r['N5'] = c2(bm[5 ** i1] & ~F0)
    return r
def pool(k, m): return [rng.randrange(m) for _ in range(k)]
def gen_rows(target=None):
    n = rng.choice([135, 135, 405, 945, 945, 315, 2835] if MODE == 'hash' else [135, 135, 315, 945]); m = n // 27 if n % 27 == 0 else n // 9
    three = 27 if n % 27 == 0 else 9
    if target is None: target = rng.choice(list(TABLE))
    B = []
    pm = pool(rng.randint(2, 7), n // three)   # residues modulo the part prime to 3 (times what is left of 3)
    for t, s in enumerate(target):
        deep = [a + 3 * b for a in rng.sample(range(3), rng.choice([1, 1, 2, 3, 3])) for b in rng.sample(range(3), rng.choice([1, 1, 2, 3]))] if three == 27 else rng.sample(range(3), rng.choice([1, 2, 3, 3])); k = 0
        while k < s:
            x = t + 3 * rng.choice(deep); y = rng.choice(pm) if rng.random() < 0.85 else rng.randrange(n // three)
            b = next(z for z in range(x, n, three) if (z - y) % (n // three) == 0) if np.gcd(three, n // three) == 1 else (x + three * y) % n
            rep = 2 if (k + 2 <= s and rng.random() < 0.5) else 1
            B += [b] * rep; k += rep
    if target == (16,): B = [(b - b % 3) % n for b in B]
    return B, n
def gen_prime3():
    n = rng.choice([35, 35, 175, 245, 385, 455, 55, 77, 1225, 5005] if MODE == 'hash' else [35, 35, 175, 245, 385])
    k = rng.randint(4, 12); pts = pool(k, n) if rng.random() < 0.5 else [(rng.randrange(5) * (n // 5) * pow(n // 5, -1, 5) + rng.choice(pool(3, n // 5)) * 5 * pow(5, -1, n // 5)) % n for _ in range(k)]
    B = [rng.choice(pts) for _ in range(16)]
    if rng.random() < 0.6:   # built: classes of even size modulo 5
        sizes = rng.choice([(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (4, 4, 4, 2, 2), (7, 1, 1, 1, 1, 5), (5, 3, 1, 1, 1, 5), (5, 5, 2, 2, 2), (10, 1, 1, 1, 1, 1, 1), (12, 1, 1, 1, 1), (6, 2, 2, 2, 2, 2)])
        m = n // 5; e5 = m * pow(m, -1, 5) % n; em = (1 - e5) % n; B = []; pm = pool(rng.randint(1, 8), m)
        for c, s in enumerate(sizes):
            k = 0
            while k < s:
                y = rng.choice(pm); rep = 2 if (k + 2 <= s and rng.random() < 0.6) else 1
                B += [((c % 5) * e5 + y * em) % n] * rep; k += rep
    return B, n
t0 = time.time(); count = Counter(); fails = 0; top = {}; topN = (0, None); cnt = 0
while time.time() - t0 < secs:
    if KIND == 'rows': B, n = gen_rows()
    elif KIND == 'row664': B, n = gen_rows((6, 6, 4))
    elif KIND == 'row1222': B, n = gen_rows((12, 2, 2))
    elif KIND == 'row862': B, n = gen_rows((8, 6, 2))
    else: B, n = gen_prime3()
    r = analyse(B, n); sp = r['split']; cnt += 1; count[sp] += 1
    ok = r['Np'] <= 136 and r['beyond'] <= TABLE[sp][2]
    if r['Np'] > 128: ok = ok and r['st5'] == ((4, 4, 4, 2, 2),)
    if r.get('N5', 0) > 0:
        lim = r['N5'] + 8; ok = ok and r['Np'] <= lim and r['N5'] <= 128
    else: ok = ok and r['Np'] <= 118
    b2, b3, row = TABLE[sp]
    if isinstance(b2, str): ok = ok and r['IIx'] <= int(b2[:-1])
    elif b2 is not None: ok = ok and r['II'] <= b2
    if isinstance(b3, str): ok = ok and r['IIIx'] <= int(b3[:-1])
    else: ok = ok and r['III'] <= b3
    if sp == (6, 6, 4): ok = ok and r['S'] <= 20 and r['T'] <= 1872
    if sp == (12, 2, 2): ok = ok and r['S'] <= 34
    if not ok: fails += 1; print('FAILURE', B, n, r, flush=True)
    t = top.setdefault(sp, dict(beyond=(0, None), II=(0, None), III=(0, None), S=(0, None), Np=(0, None)))
    for key in t:
        if r.get(key, 0) > t[key][0]: t[key] = (r[key], (B, n))
print('mode %s kind %s seed %d: %d multisets in %.0f s; failures %d' % (MODE, KIND, seed, cnt, time.time() - t0, fails))
for sp in sorted(top, reverse=True):
    t = top[sp]; print('  %s: %d multisets; largest met: beyond F_0 %d (row %d), II %d, III %d, S %d, N\' %d' % (sp, count[sp], t['beyond'][0], TABLE[sp][2], t['II'][0], t['III'][0], t['S'][0], t['Np'][0]))
for sp in sorted(top, reverse=True):
    t = top[sp]; print('  %s: the multiset with the largest count beyond F_0: %s;  with the largest S: %s; with the largest N\': %s' % (sp, t['beyond'][1], t['S'][1] if t['S'][0] else '-', t['Np'][1] if t['Np'][0] else '-'))
