"""R884: test of the row (8,8,4) on moduli with the full 3-tree: exact pieces over all 2^20 signings (pieces.py, fast20.bad_sets).
usage: test_row884.py SEED SECONDS
ASSERTED for every multiset with first split (8,8,4): (R0) every bad signing outside F_0 lies in N', II or III; |E| = 26656;
|III \\ F_0| <= 4512; |S'| <= 800; |N'| <= 2178; |S'| + |N'| <= 2876; bad outside F_0 <= 34044;
if B is one full group (4,4,4,4,4) at a level of 5: |S'| <= 72 and bad outside F_0 <= 33418.
ADDED AFTER THE REPORT (third run): otherwise |N'| <= 2048, |S'| + |N'| <= 2848 and bad outside F_0 <= 34016 (Theorem R884 (ii'), given the
table text's Remark R1).
Families: walk = a random walk of moves from the best multiset known (one element or one pair gets, modulo one prime power of
the modulus, the residue of another element or a random residue; the residues modulo 3 are kept; in the second run also from the built multiset with 33456 on Z_4725); built = classes from 3-trees
with residues of 5 by vectors and of 7 by structures; climb = a climb for the number of bad signings from a built multiset."""
import sys, time, random
import numpy as np
import fast20, lib20
from pieces import pieces, first_split
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
BEST = (2835, [82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307])
C12 = (4725, [135, 135, 650, 650, 1351, 1351, 1627, 1627, 1678, 1678, 1729, 1729, 2655, 2655, 3350, 3350, 3690, 3690, 4320, 4320])   # cand12.py: 33456 (added for the second run)
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x % M
def is444(B, n):
    i = 1
    while n % 5 ** i == 0:
        cl = {}
        for b in B: cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) > 1: return sorted(cl.values()) == [4, 4, 4, 4, 4]
        i += 1
    return False
MAXV = {}; CNT = {}
def note(key, val, B, n):
    if val > MAXV.get(key, (-1,))[0]: MAXV[key] = (val, n, sorted(B))
def check(B, n, fam):
    j0, cl = first_split(B, n)
    if j0 is None or sorted(len(x) for x in cl.values()) != [4, 8, 8]: return None
    p = pieces(B, n); q = is444(B, n); CNT[fam] = CNT.get(fam, 0) + 1
    # (R0): bad outside F_0 = N' u (II \ F_0) u (III \ F_0); II \ F_0 = E u S' (disjoint)
    assert p['E'] == 26656 and p['III'] <= 4512 and p['S'] <= 800 and p['Np'] <= 2178 and p['S'] + p['Np'] <= 2876 and p['bad'] <= 34044, (B, n, p)
    assert p['bad'] <= p['E'] + p['SuN'] + p['III'], (B, n, p)
    if q: assert p['S'] <= 72 and p['bad'] <= 33418, (B, n, p)
    else: assert p['Np'] <= 2048 and p['S'] + p['Np'] <= 2848 and p['bad'] <= 34016, ('second form, added after the report', B, n, p)
    for k, val in (('bad outside F_0', p['bad']), ('III outside F_0', p['III']), ("S'", p['S']), ("S' + N'", p['S'] + p['Np'])):
        note(k + ' (all)', val, B, n); note(k + (' under (4,4,4,4,4)' if q else ' not under (4,4,4,4,4)'), val, B, n)
    return p['bad']
def move(B, n):
    qs = [q for p, q in lib20.ppfac(n)]; B = list(B); q = rng.choice(qs); t = rng.randrange(20)
    grp = [u for u in range(20) if B[u] == B[t]] if rng.random() < 0.7 else [t]
    if q % 3 == 0:
        r = B[t] % 3 + 3 * (B[rng.randrange(20)] % q // 3 if rng.random() < 0.6 else rng.randrange(q // 3))
    else: r = B[rng.randrange(20)] % q if rng.random() < 0.6 else rng.randrange(q)
    for u in grp: B[u] = crt([(n // q, B[u] % (n // q)), (q, r)])
    return B
def tree(k, a, lvl=1):
    if lvl > a or k == 0: return [0] * k
    if k == 1 or rng.random() < 0.4: parts = [k]
    else:
        x = rng.randint(0, k); y = rng.randint(0, k - x) if rng.random() < 0.6 else 0
        if rng.random() < 0.8: x -= x % 2; y -= y % 2
        parts = [pp for pp in (x, y, k - x - y) if pp > 0]
    digs = rng.sample(range(3), len(parts)); out = []
    for dg, pp in zip(digs, parts): out += [dg + 3 * t for t in tree(pp, a, lvl + 1)]
    return out
def lab(k): return [t for t in range(len(k)) for _ in range(k[t])]
def built():
    n = rng.choice([2835, 2835, 945, 405, 8505, 2025]); pp = dict((p, q) for p, q in lib20.ppfac(n)); q3 = pp[3]; a = len(str(q3)) and {3: 1, 9: 2, 27: 3, 81: 4, 243: 5}[q3]
    r3 = []
    for cls, k in ((0, 8), (1, 8), (2, 4)):
        if rng.random() < 0.6:   # shaped (4,2,2) at a chosen level, parts of equal elements or trees
            j = rng.randint(1, a - 1); digs = rng.sample(range(3), 3) if k == 8 else rng.sample(range(3), 2); sub = []
            for dg, pz in zip(digs, (4, 2, 2) if k == 8 else (2, 2)):
                s = tree(pz, a - 1 - j) if rng.random() < 0.5 else [rng.randrange(3 ** (a - 1 - j))] * pz
                sub += [3 ** (j - 1) * (dg + 3 * t) for t in s]
        else: sub = tree(k, a - 1)
        r3 += [cls + 3 * (t % (q3 // 3)) for t in sub]
    if rng.random() < 0.7:
        kX = rng.choice([(0, 2, 2, 2, 2), (2, 0, 2, 2, 2), (4, 0, 0, 2, 2), (2, 2, 2, 2, 0)]); kZ = rng.choice([(2, 2, 0, 0, 0), (0, 2, 2, 0, 0), (2, 0, 0, 0, 2), (1, 1, 1, 1, 0)])
        kY = [4 - kX[t] - kZ[t] for t in range(5)]
        if min(kY) < 0 or sum(kY) != 8: kX, kY, kZ = (0, 2, 2, 2, 2), (2, 0, 2, 2, 2), (2, 2, 0, 0, 0)
        l5 = lab(kX) + lab(kY) + lab(kZ)
    else:
        l5 = lab(rng.choice([(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (8, 4, 4, 2, 2), (6, 6, 4, 2, 2), (4, 4, 4, 4, 2, 2)])[:5]); l5 = (l5 + [0] * 20)[:20]; rng.shuffle(l5)
    s7 = rng.choice([(4, 4, 4, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (20,)]); r = rng.sample(range(7), len(s7)); l7 = sorted(r[t] for t in lab(s7))
    pos = list(range(10)); rng.shuffle(pos); m7 = [0] * 20
    for i, p_ in enumerate(pos): m7[2 * p_] = l7[2 * i]; m7[2 * p_ + 1] = l7[2 * i + 1]
    res = lambda t: [(q3, r3[t])] + ([(pp[5], l5[t] % pp[5])] if 5 in pp else []) + ([(pp[7], m7[t])] if 7 in pp else [])
    return [crt(res(t)) for t in range(20)], n
t0 = time.time()
n, B = BEST; b = check(B, n, 'named'); print('the brief\'s multiset: bad outside F_0', b, pieces(B, n), flush=True)
n, B = C12; b = check(B, n, 'named'); print('the built multiset under (12,2,2,2,2): bad outside F_0', b, pieces(B, n), flush=True)
while time.time() - t0 < secs:
    u = rng.random()
    if u < 0.4:
        n, B = BEST if rng.random() < 0.4 else C12; cur = check(B, n, 'walk')
        for _ in range(12):
            B2 = move(B, n); v2 = check(B2, n, 'walk')
            if v2 is not None and (v2 >= cur - 600 or rng.random() < 0.2): B, cur = B2, v2
    elif u < 0.75:
        B, n = built(); check(B, n, 'built')
    else:
        B, n = built(); cur = check(B, n, 'climb')
        if cur is None: continue
        for _ in range(15):
            B2 = move(B, n); v2 = check(B2, n, 'climb')
            if v2 is not None and v2 >= cur: B, cur = B2, v2
print('seed %d, %d seconds; multisets with first split (8,8,4) counted by family: %s; no assertion failed' % (seed, int(time.time() - t0), CNT))
for k in sorted(MAXV): print('   largest %s: %d on Z_%d %s' % (k, MAXV[k][0], MAXV[k][1], MAXV[k][2]))
