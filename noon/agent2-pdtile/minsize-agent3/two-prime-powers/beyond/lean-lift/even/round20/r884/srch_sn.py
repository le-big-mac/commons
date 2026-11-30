"""R884: a climb for |S'| + |N'| among multisets with classes (8,8,4) modulo 3 on Z_525 = Z_(3*25*7) and Z_3675 = Z_(3*25*49)
(III is empty there, so the number of bad signings outside F_0 is |E u S' u N'|, E = 26656).  Starts: the residues of the built
multiset with 33456 (cand12.py), of the brief's multiset, and random structures of 5.  Moves: one element or one pair gets, modulo
25 or modulo 7 (49), the residue of another element or a random one; or two elements of different classes modulo 3 exchange their
residues modulo 3.  usage: srch_sn.py SEED SECONDS"""
import sys, time, random
import lib20
from pieces import pieces
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x % M
C12 = [135, 135, 650, 650, 1351, 1351, 1627, 1627, 1678, 1678, 1729, 1729, 2655, 2655, 3350, 3350, 3690, 3690, 4320, 4320]
BR = [82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307]
def val(B, n):
    p = pieces(B, n)
    if sorted(p['split']) != [4, 8, 8]: return None, p
    return p['bad'] - p['E'], p
def move(B, n):
    qs = [q for p, q in lib20.ppfac(n) if p != 3]; B = list(B); u = rng.random()
    if u < 0.15:
        a, b = rng.sample(range(20), 2)
        if B[a] % 3 == B[b] % 3: return B
        ra, rb = B[a] % 3, B[b] % 3
        for t in [x for x in range(20) if B[x] == B[a]][:1] + [a]: pass
        B[a] = crt([(n // 3, B[a] % (n // 3)), (3, rb)]); B[b] = crt([(n // 3, B[b] % (n // 3)), (3, ra)]); return B
    q = rng.choice(qs); t = rng.randrange(20)
    grp = [x for x in range(20) if B[x] == B[t]] if rng.random() < 0.7 else [t]
    r = B[rng.randrange(20)] % q if rng.random() < 0.6 else rng.randrange(q)
    for x in grp: B[x] = crt([(n // q, B[x] % (n // q)), (q, r)])
    return B
best = (0, None, None); t0 = time.time(); cnt = 0; starts = 0
while time.time() - t0 < secs:
    n = rng.choice([525, 525, 3675]); starts += 1
    u = rng.random()
    if u < 0.5: B = [b % n for b in C12]
    elif u < 0.7: B = [crt([(3, b % 3), (25, (b % 5) + 5 * rng.randrange(5)), (n // 75, b % 7)]) for b in BR]
    else:
        s5 = rng.choice([(12, 2, 2, 2, 2), (10, 4, 2, 2, 2), (8, 6, 2, 2, 2), (8, 4, 4, 2, 2), (6, 6, 4, 2, 2), (6, 4, 4, 4, 2)])
        l5 = [t for t in range(5) for _ in range(s5[t])]; pr = list(range(10)); rng.shuffle(pr)
        r3 = [0] * 8 + [1] * 8 + [2] * 4; l7 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]; p7 = list(range(10)); rng.shuffle(p7)
        B = [crt([(3, r3[2 * i + e]), (25, l5[2 * pr[i] + e] + 5 * rng.randrange(5) * 0), (n // 75, l7[2 * p7[i] + e])]) for i in range(10) for e in (0, 1)]
    cur, p = val(B, n); cnt += 1
    if cur is None: continue
    stall = 0
    while stall < 60 and time.time() - t0 < secs:
        B2 = move(B, n); v2, p2 = val(B2, n); cnt += 1
        if v2 is not None and v2 >= cur:
            if v2 > cur: stall = 0
            B, cur, p = B2, v2, p2
        stall += 1
        if cur > best[0]:
            best = (cur, n, sorted(B)); print('%d s: |E u S\' u N\'| - |E| = %d on Z_%d %s  S\' %d  N\' %d  classes mod 5 %s mod 25 %s mod 7 %s' % (time.time() - t0, cur, n, sorted(B), p['S'], p['Np'], lib20.classes(B, 5), lib20.classes(B, 25), lib20.classes(B, 7)), flush=True)
print('seed %d: %d starts, %d counts, %d seconds; the largest |S\'| + |N\'| met: %d on Z_%d %s' % (seed, starts, cnt, int(time.time() - t0), best[0], best[1], best[2]))
