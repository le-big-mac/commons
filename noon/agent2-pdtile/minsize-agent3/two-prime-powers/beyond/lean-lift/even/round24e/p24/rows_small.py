"""P24: Statement C tested in the form in which its proof gives it, on SIXTEEN elements with first split (x, y, 2),
(x, y) = (8,6), (10,4), (12,2), by exact counts over all 65536 signings (tlibp24.bad_table).   usage: rows_small.py SEED SECONDS
The proof of Statement C does not use the sizes: for classes X, Y of even sizes x, y and a class Z of two elements
 (C1) every bad signing outside F_0 lies in E, S', III \\ F_0 or N'(B);
 (C2) |E| = 2 C(x, x/2+1) C(y, y/2+1), and E lies in II;
 (C3) |S'| <= NP(x+2) Z(y) + NP(y+2) Z(x) + NP(x+2) NP(y+2)/2   (NP(4) = NP(6) = NP(8) = 0, NP(10) = 2, NP(12) = 8, NP(14) = 34);
 (C4) |III \\ F_0| <= 2 * (the pairs of (X, Y): both bad at one common divisor, not both of sum 0).
All four are ASSERTED on every multiset met.  (For twenty-four elements the like count is made on the three multisets of named24p.py rows.)"""
import sys, time, random
from math import comb
import numpy as np
import libp24 as lib, tlibp24 as tl, pairs24p as P
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
NP = {4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34}
MODS = [27, 81, 45, 135, 405, 63, 189, 315, 225, 99]
S = tl.signs(16); sums_all = S.sum(axis=1)
stat = {}; nb = 0
N10 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]; T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
NAMED = [([3 * x for x in T12] + [1, 1, 2, 2], 135), ([3 * x for x in T12] + [1, 1, 1, 1], 135), ([3 * x for x in N10] + [1, 1, 1, 1, 2, 2], 135), ([3 * x for x in N10] + [1, 1, 46, 46, 2, 2], 135),
         ([3 * x for x in N10] + [1, 4, 1, 4, 2, 2], 135), ([9 * x for x in N10] + [3, 3, 3, 3, 6, 6], 405), ([0] * 8 + [1] * 6 + [2, 2], 27), ([0, 0, 9, 9, 18, 18, 3, 3] + [1] * 6 + [2, 2], 27)]
def one(B, n):
    global nb
    j0, sp, parts = tl.split3(B, n)
    if j0 is None or len(sp) != 3 or sp[2] != 2 or sp[1] % 2: return
    nb += 1; x, y = sp[0], sp[1]
    divs = [d for d in lib.divisors(n) if d > 1]; T = tl.bad_table(B, divs); v = {d: tl.v3(d) for d in divs}
    f0 = sums_all == 0
    def anyof(ds):
        out = np.zeros(len(S), dtype=bool)
        for d in ds: out |= T[d]
        return out
    Nall = anyof([d for d in divs if v[d] == 0]); Npr = Nall & ~f0
    II = anyof([d for d in divs if v[d] == j0]); III = anyof([d for d in divs if v[d] > j0]); low = anyof([d for d in divs if 0 < v[d] < j0])
    bad = anyof(divs) | f0
    sx = S[:, parts[0]].sum(axis=1); sy = S[:, parts[1]].sum(axis=1); sz = S[:, parts[2]].sum(axis=1)
    E = (sx == sy) & (sy == sz) & (sx != 0); Sp = II & ~f0 & ~E
    assert not (low & ~f0 & ~Npr).any(), ('Lemma T (T<)', B, n)
    assert not (bad & ~f0 & ~(E | Sp | (III & ~f0) | Npr)).any(), ('(C1)', B, n)
    assert int(E.sum()) == 2 * comb(x, x // 2 + 1) * comb(y, y // 2 + 1) and not (E & ~II).any(), ('(C2)', B, n)
    capS = NP[x + 2] * comb(y, y // 2) + NP[y + 2] * comb(x, x // 2) + NP[x + 2] * NP[y + 2] // 2
    assert int(Sp.sum()) <= capS, ('(C3)', B, n, int(Sp.sum()), capS)
    X = [B[i] for i in parts[0]]; Y = [B[i] for i in parts[1]]
    prs = P.count([X, Y], n); iii = int((III & ~f0).sum())
    assert iii <= 2 * prs, ('(C4)', B, n, iii, prs)
    st = stat.setdefault((x, y, 2), [0, 0, capS, 0, 0, None]); st[0] += 1
    if int(Sp.sum()) > st[1]: st[1] = int(Sp.sum()); st[5] = (n, sorted(B))
    st[3] = max(st[3], iii); st[4] = max(st[4], int(Npr.sum()))
for B, n in NAMED: one(B, n)
while time.time() - t0 < secs:
    n = rng.choice(MODS); sp = rng.choice([(8, 6, 2), (10, 4, 2), (12, 2, 2), (8, 6, 2), (10, 4, 2)])
    if rng.random() < 0.5: B = tl.built_class(rng, n, 16, force=sp, palsize=rng.choice([1, 2, 3]), pairs=rng.choice([0.6, 1.0]))
    else:
        qs = [q for p, q in lib.ppfac(n) if p != 3]; B = []
        for r, k in zip(rng.sample(range(3), 3), sp):
            pal = [tl.crt([(3 ** tl.v3(n), (r + 3 * rng.randrange(3 ** tl.v3(n) // 3)) % 3 ** tl.v3(n))] + [(q, rng.randrange(q)) for q in qs]) for _ in range(rng.randint(1, 3))]
            while k: 
                t = 2 if k >= 2 and rng.random() < 0.8 else 1; B += [rng.choice(pal)] * t; k -= t
    one(B, n)
print('rows_small.py: seed %d, moduli %s: %d multisets of sixteen elements with first split (x, y, 2) in %.0f seconds; (C1), (C2), (C3), (C4) asserted on each, no assertion failed' % (seed, MODS, nb, time.time() - t0))
for sp, st in sorted(stat.items()): print('   %s: %d multisets; the largest |S\'| met %d (the number of (C3): %d) at %s; the largest |III \\ F_0| met %d; the largest |N\'(B)| met %d' % (sp, st[0], st[1], st[2], st[5], st[3], st[4]))
