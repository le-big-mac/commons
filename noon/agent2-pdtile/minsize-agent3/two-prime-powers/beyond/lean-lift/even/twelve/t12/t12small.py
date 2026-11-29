"""Role T12: the smaller statements, tested directly (exact, all signings, "bad at d" from the definition).
 r11   (8.11): eleven elements, N(A) = bad at some d prime to 3: at most 94 signings of 2048
 nine  Lemma 9: nine elements; (a) a signing bad at 3^i, i >= 1, has sum +-3 or nine equal signs;
       (b) #Bad + #{bad, sum not +-3} <= 126 and #{bad, sum not +-3} <= 30 (signings of 512)
 seven Lemma 7s: seven elements; a bad signing has sum +-1, +-3, +-5 or +-7; at most 20 with +-3, 6 with +-1 or +-5, 2 with +-7;
       those with +-3 are bad at a power of 3, the others are not
 mix   Lemma X: C of 7 or 5 elements and C' of 5 elements on one modulus; pairs (eta, eta') bad at a common d (any d):
       M1 = "eta has sum +-3, eta' five equal signs", M2 = "eta has sum +-1 or +-5 (|C| = 7) or five equal signs (|C| = 5), eta' has sum +-3":
       not both nonempty; the pairs whose sums do not add up to 0 number at most 128 (7 and 5) or 32 (5 and 5)
usage: t12small.py MODE SEED SECONDS"""
import sys, random, time, itertools
from collections import Counter
import numpy as np
from t12lib import *
SG = {r: signs(r) for r in (5, 7, 9, 11)}; SM = {r: SG[r].sum(1) for r in SG}
stats = Counter(); fails = []; big = Counter()
def fail(kind, B, n, extra=''):
    stats['FAIL ' + kind] += 1
    if len(fails) < 12: fails.append((kind, list(B), n, extra))
def bads(B, n):
    r = len(B); S = SG[r]; Bm = np.array(B); out = {}
    for d, R, f in info(n): out[d] = ~np.any(S @ R[Bm % d], axis=1)
    return out
def r11(B, n):
    bd = bads(B, n); Nn = np.zeros(2048, dtype=bool)
    for d in bd:
        if d % 3: Nn |= bd[d]
    c = int(Nn.sum()); stats['multisets'] += 1; big['N'] = max(big['N'], c)
    if c: stats['multisets with N nonempty'] += 1
    if c > 94: fail('N above 94', B, n, c)
    if c >= 90: stats['multisets with |N| >= 90'] += 1
def nine(B, n):
    bd = bads(B, n); sm = np.abs(SM[9]); X = np.zeros(512, dtype=bool); al = np.zeros(512, dtype=bool)
    for d in bd:
        al |= bd[d]
        if d > 1 and set(facs(d)) == {3}: X |= bd[d]
    stats['multisets'] += 1
    if X.any(): stats['multisets with X nonempty'] += 1
    if (X & (sm != 3) & (sm != 9)).any(): fail('X: a sum other than +-3, +-9', B, n)
    if (X & (sm == 9)).any(): stats['multisets with nine equal signs in X'] += 1
    a = int(al.sum()); b = int((al & (sm != 3)).sum()); big['bad'] = max(big['bad'], a); big['other'] = max(big['other'], b); big['both'] = max(big['both'], a + b)
    if a + b > 126: fail('#Bad + #other above 126', B, n, (a, b))
    if b > 30: fail('#other above 30', B, n, b)
def seven(B, n):
    bd = bads(B, n); sm = np.abs(SM[7]); X = np.zeros(128, dtype=bool); al = np.zeros(128, dtype=bool)
    for d in bd:
        al |= bd[d]
        if d > 1 and set(facs(d)) == {3}: X |= bd[d]
    stats['multisets'] += 1
    c3 = int((al & (sm == 3)).sum()); c15 = int((al & ((sm == 1) | (sm == 5))).sum()); c7 = int((al & (sm == 7)).sum())
    big[3] = max(big[3], c3); big[15] = max(big[15], c15); big[7] = max(big[7], c7)
    if c15: stats['multisets with a bad signing of sum +-1 or +-5'] += 1
    if (al & (sm == 1)).any(): stats['multisets with a bad signing of sum +-1'] += 1
    if c3 > 20 or c15 > 6 or c7 > 2: fail('counts by sum', B, n, (c3, c15, c7))
    if not np.array_equal(X, al & (sm == 3)): fail('sum +-3 is not the same as bad at a power of 3', B, n)
def mix(C, C2, n):
    b1 = bads(C, n); b2 = bads(C2, n); r = len(C); s1 = SM[r]; s2 = SM[5]; a1 = np.abs(s1); a2 = np.abs(s2)
    t3 = a1 == 3; tl = ((a1 == 1) | (a1 == 5)) if r == 7 else (a1 == 5)
    P = np.zeros((1 << r, 32), dtype=bool); m1 = m2 = False
    for d in b1:
        x = b1[d]; y = b2[d]
        if not x.any() or not y.any(): continue
        P |= np.outer(x, y)
        if (x & t3).any() and (y & (a2 == 5)).any(): m1 = True
        if (x & tl).any() and (y & (a2 == 3)).any(): m2 = True
    stats['pairs of multisets (%d and 5 elements)' % r] += 1
    if m1: stats['%d and 5: with M1 nonempty' % r] += 1
    if m2: stats['%d and 5: with M2 nonempty' % r] += 1
    if m1 and m2: fail('M1 and M2 both nonempty', list(C) + ['|'] + list(C2), n)
    c = int((P & ((s1[:, None] + s2[None, :]) != 0)).sum()); big[r] = max(big[r], c)
    if c > (128 if r == 7 else 32): fail('pairs outside sum 0 above the number', list(C) + ['|'] + list(C2), n, c)
def gen_heavy11(n, rng):
    """(7,1,1,1,1) at 5, (5,1^6) at 7, (1^11) at 11, laid at random, with near misses"""
    f, mods, coef = crt_maker(n); res = {}
    for p, a in f.items():
        r = None
        if p in (5, 7, 11) and rng.random() < 0.85:
            idx = list(range(11)); rng.shuffle(idx); g = [idx[:12 - p]] + [[i] for i in idx[12 - p:]]; r = place(p, a, [g], 11, rng)
        if r is None: r = tree_res(p, a, 11, rng) if rng.random() < 0.6 else [0] * 11
        res[p] = r
    if rng.random() < 0.3:
        i = rng.randrange(11); p = rng.choice(list(f)); res[p][i] = rng.randrange(p ** f[p])
    return combine(n, res, 11)
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time(); per = Counter(); note = ''
    if mode == 'r11':
        for n in (5, 7):
            for rest in itertools.combinations_with_replacement(range(n), 10): r11((0,) + rest, n)
        note = 'ALL multisets of eleven elements containing 0 on Z_5 and Z_7: %d; then tree-shaped random (2 of 3) and built heavy (1 of 3)' % stats['multisets']
        mods = [25, 35, 35, 55, 77, 175, 245, 385, 385, 15, 45, 105, 105, 315, 1155, 165]
        while time.time() - t0 < lim:
            for n in mods:
                for k in range(3): r11(gen_struct(n, 11, rng) if k else gen_heavy11(n, rng), n); per[n] += 1
    elif mode == 'nine':
        for rest in itertools.combinations_with_replacement(range(9), 8): nine((0,) + rest, 9)
        note = 'ALL multisets of nine elements containing 0 on Z_9: %d; then tree-shaped random' % stats['multisets']
        mods = [27, 27, 81, 243, 15, 21, 45, 45, 63, 75, 105, 105, 135, 225, 315, 315, 525]
        while time.time() - t0 < lim:
            for n in mods:
                for k in range(3): nine(gen_struct(n, 9, rng), n); per[n] += 1
    elif mode == 'seven':
        for rest in itertools.combinations_with_replacement(range(15), 6): seven((0,) + rest, 15)
        note = 'ALL multisets of seven elements containing 0 on Z_15: %d; then tree-shaped random' % stats['multisets']
        mods = [9, 27, 21, 35, 45, 45, 63, 75, 105, 105, 135, 225, 315, 315, 525, 735]
        while time.time() - t0 < lim:
            for n in mods:
                for k in range(3): seven(gen_struct(n, 7, rng), n); per[n] += 1
    elif mode == 'mix':
        mods = [15, 45, 45, 75, 105, 135, 135, 225, 225, 315, 525, 675]
        while time.time() - t0 < lim:
            for n in mods:
                for k in range(4):
                    r = 7 if k % 2 else 5
                    C = gen_struct(n, r, rng); C2 = gen_struct(n, 5, rng)
                    if rng.random() < 0.5:                       # the same residues modulo the 3-part for the first three elements, to make common divisors likelier
                        pass
                    mix(C, C2, n); per[n] += 1
    print('== %s, seed %d. %s; by modulus %s' % (mode, seed, note, dict(sorted(per.items()))))
    for k in sorted(stats): print('  %-58s %d' % (k, stats[k]))
    print('  largest met:', dict(big)); print('  FAILURES:', len(fails), fails[:5]); print('seconds: %.0f' % (time.time() - t0))
