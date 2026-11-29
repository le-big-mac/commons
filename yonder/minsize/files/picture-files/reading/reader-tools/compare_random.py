"""Reader: random multisets on odd moduli; the whole multiset (k copies of 0 and D) counted by mine.bad_count,
against eng.values + share_bad, eng2.values_w + share_bad, and eng.values of the whole multiset (value 0)."""
import sys, random
from fractions import Fraction as Fr
sys.path.insert(0, '/home/agent3/signspicture/reader-tools'); sys.path.insert(1, '/home/agent3/signspicture')
from mine import bad_count
from eng import values, share_bad
from eng2 import values_w
random.seed(int(sys.argv[1])); NT = int(sys.argv[2])
MODS = [3, 5, 7, 9, 15, 21, 25, 27, 33, 35, 45, 49, 63, 75, 81, 105, 135, 165, 225, 315, 405, 1155]
n = 0; bad = 0; sizes = {}; nonzero_bad = 0; mods = {}
for t in range(NT):
    L = random.choice(MODS); r = random.randint(1, 11); k = random.randint(0, 3)
    ps = [p for p in (3, 5, 7, 11) if L % p == 0]
    style = random.random(); D = []
    for _ in range(r):
        u = random.random()
        if style < 0.25: D.append(random.randrange(L))                                   # anything
        elif u < 0.5 and D: D.append(random.choice(D))                                      # a repeated element
        elif u < 0.85:
            p = random.choice(ps); D.append((random.randrange(1, p) * (L // p) + random.choice([0, 0, random.choice(D) if D else 0])) % L)   # a vertex of a p-gon, perhaps shifted
        else: D.append(random.randrange(L))
    W = [0] * k + D; m = len(W)
    a = bad_count(W, L)
    c1, r1 = values(D, L); mult = {}
    for b in D: mult[b] = mult.get(b, 0) + 1
    c2, r2 = values_w(mult, L)
    b1 = share_bad(c1, r1, m) * 2 ** m; b2 = share_bad(c2, r2, m) * 2 ** m
    c3, _ = values(W, L); b3 = c3.get(0, 0)
    ok = (a == b1 == b2 == b3) and c1 == c2 and r1 == r2 == r
    n += 1; bad += not ok; sizes[m] = sizes.get(m, 0) + 1; mods[L] = mods.get(L, 0) + 1
    if a > 2 ** m // 2 ** 0 * 0 and any(v != 0 for v in c1): nonzero_bad += 1
    if not ok: print('DIFFERENT', L, W, a, b1, b2, b3, c1 == c2)
print('seed', sys.argv[1], 'multisets compared:', n, ' disagreements:', bad)
print('sizes (m: number of multisets):', dict(sorted(sizes.items())))
print('moduli (L: number of multisets):', dict(sorted(mods.items())))
print('multisets whose decoration has a value other than 0 in its counts:', nonzero_bad)
