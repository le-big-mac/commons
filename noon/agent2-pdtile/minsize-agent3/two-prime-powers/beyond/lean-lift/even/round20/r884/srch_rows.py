"""R884, a by-product for the other rows (a look, nothing proved): a climb for the number of bad signings outside F_0 among multisets
with classes of sizes (x, y, z) modulo 3 on Z_525 = Z_(3*25*7) and Z_3675 = Z_(3*25*49), where III is empty and the number is
|E u S' u N'|.  Starts: structures of 5 from a list with the classes modulo 25 drawn by pair; the brief's multiset of the row with
random lifts to 25.  Moves as in srch_sn.py.  usage: srch_rows.py X Y Z SEED SECONDS"""
import sys, time, random
from math import comb
import lib20
from pieces import pieces
x, y, z, seed, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); rng = random.Random(seed)
E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-z, z + 1, 2) if s)
def crt(res):
    v, M = 0, 1
    for q, r in res:
        t = ((r - v) * pow(M, -1, q)) % q; v += M * t; M *= q
    return v % M
BRIEF = {(10, 6, 4): [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430],
         (8, 6, 6): [779, 779, 780, 780, 1156, 1156, 1633, 1633, 1940, 1940, 1967, 1967, 2238, 2238, 2307, 2307, 2569, 2569, 2736, 2736],
         (12, 4, 4): [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533],
         (8, 8, 4): [82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307],
         (16, 2, 2): [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]}
want = sorted((x, y, z))
def val(B, n):
    p = pieces(B, n)
    if sorted(p['split']) != want: return None, p
    return p['bad'] - p['E'], p
def move(B, n):
    qs = [q for p, q in lib20.ppfac(n) if p != 3]; B = list(B); u = rng.random()
    if u < 0.2:
        a, b = rng.sample(range(20), 2)
        if B[a] % 3 == B[b] % 3: return B
        ga = [t for t in range(20) if B[t] == B[a]][:2]; gb = [t for t in range(20) if B[t] == B[b]][:2]
        if len(ga) != len(gb): ga, gb = [a], [b]
        ra, rb = B[a] % 3, B[b] % 3
        for t in ga: B[t] = crt([(n // 3, B[t] % (n // 3)), (3, rb)])
        for t in gb: B[t] = crt([(n // 3, B[t] % (n // 3)), (3, ra)])
        return B
    q = rng.choice(qs); t = rng.randrange(20)
    grp = [v for v in range(20) if B[v] == B[t]] if rng.random() < 0.7 else [t]
    r = B[rng.randrange(20)] % q if rng.random() < 0.6 else rng.randrange(q)
    for v in grp: B[v] = crt([(n // q, B[v] % (n // q)), (q, r)])
    return B
S5 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (12, 2, 2, 2, 2), (10, 4, 2, 2, 2)]
best = (0, None, None, None); t0 = time.time(); cnt = 0; starts = 0
while time.time() - t0 < secs:
    n = rng.choice([525, 525, 3675]); starts += 1; q7 = n // 75
    if rng.random() < 0.3 and (x, y, z) in BRIEF:
        B = [crt([(3, b % 3), (25, (b % 5) + 5 * rng.choice((0, 0, 1, 2))), (q7, b % 7)]) for b in BRIEF[(x, y, z)]]
        B = [B[2 * (i // 2)] for i in range(20)]
    else:
        s5 = rng.choice(S5); l5 = [t for t in range(5) for _ in range(s5[t] // 2)]; rng.shuffle(l5)
        sub = {}   # residues modulo 25 by pair: inside a class of 5 the pairs get sub-residues from a small palette
        l25 = [c + 5 * rng.choice((0, 0, 1, 2, 3, 4) if rng.random() < 0.6 else (0,)) for c in l5]
        l7 = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]; rng.shuffle(l7)
        r3 = [0] * (x // 2) + [1] * (y // 2) + [2] * (z // 2)
        B = [crt([(3, r3[i]), (25, l25[i]), (q7, l7[i])]) for i in range(10) for e in (0, 1)]
    cur, p = val(B, n); cnt += 1
    if cur is None: continue
    stall = 0
    while stall < 80 and time.time() - t0 < secs:
        B2 = move(B, n); v2, p2 = val(B2, n); cnt += 1
        if v2 is not None and v2 >= cur:
            if v2 > cur: stall = 0
            B, cur, p = B2, v2, p2
        stall += 1
        if cur > best[0]:
            best = (cur, n, sorted(B), dict(p)); print('%d s: %d on Z_%d %s  S\' %d  N\' %d  classes mod 5 %s mod 25 %s mod 7 %s' % (time.time() - t0, cur, n, sorted(B), p['S'], p['Np'], lib20.classes(B, 5), lib20.classes(B, 25), lib20.classes(B, 7)), flush=True)
print('sizes (%d,%d,%d), E = %d, seed %d: %d starts, %d counts, %d seconds; the largest |E u S\' u N\'| - |E| met: %d (S\' %d, N\' %d) on Z_%d %s; classes mod 5 %s, mod 25 %s, mod 7 %s' % (x, y, z, E, seed, starts, cnt, int(time.time() - t0), best[0], best[3]['S'], best[3]['Np'], best[1], best[2], lib20.classes(best[2], 5), lib20.classes(best[2], 25), lib20.classes(best[2], 7)))
