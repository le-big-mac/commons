"""T14.  Random built multisets of fourteen elements, every one analysed exactly (t14lib) and set against
mode n14:  Lemma R14 and Lemma N14 (moduli prime to 3, or any; only divisors prime to 3 are used);
mode rows: the rows of Theorem A14 (as rowsrch.check).
usage: test14.py MODE SEED SECONDS MOD [MOD ...]"""
import sys, time, random
import numpy as np
from collections import Counter
from t14lib import analyse, live_levels, v
from rows import ROWS, NP, total
import eng
mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); MODS = [int(x) for x in sys.argv[4:]]
rng = random.Random(seed); m = 14
S5 = [(2,2,2,2,2,4), (4,2,2,2,2,2), (6,2,2,2,2), (4,4,2,2,2), (3,1,1,1,1,1,1,1,1,1,2), (3,1,1,1,1,3,1,1,1,1), (5,1,1,1,1,1,1,1,1,1), (3,3,1,1,1,1,1,1,1,1),
      (10,1,1,1,1), (6,5,1,1,1), (6,2,2,2,1,1), (8,2,2,1,1), (7,4,1,1,1), (6,4,2,1,1), (5,5,2,1,1), (14,), (12,2), (6,3,2,2,1)]
S7 = [(2,)*7, (1,)*14, (8,1,1,1,1,1,1), (6,1,1,1,1,1,1,2), (4,1,1,1,1,1,1,4), (3,1,1,1,1,1,1,5), (6,3,1,1,1,1,1), (5,4,1,1,1,1,1), (4,3,1,1,1,1,1,2),
      (4,3,3,1,1,1,1), (1,1,1,1,1,1,1,7), (1,1,1,1,1,1,1,5,2), (14,), (7,7), (12,2), (10,4)]
def digits(p, shapes):
    """first-level digits for the m elements: classes of a group from a shape (the first p parts are the classes of one group
    when the shape has more than p parts the rest go to other groups: second-level handled by the caller), shuffled"""
    sh = list(rng.choice(shapes)) if rng.random() < 0.7 else None
    if sh is None:
        k = rng.randint(1, p); pool = rng.sample(range(p), k); return [(rng.choice(pool), 0) for _ in range(m)]
    out = []; cls = list(range(p)); rng.shuffle(cls)
    for t, size in enumerate(sh):
        if t < p: out += [(cls[t], 0)] * size                 # group 0
        else: out += [(cls[(t - p) % p], 1 + (t - p) // p)] * size   # other groups (told apart at the level below)
    rng.shuffle(out); return out
def build(n):
    B = [0] * m; mod = 1
    for p in (3, 5, 7, 11):
        a = v(p, n)
        if a == 0: continue
        if p in (5, 7) and a >= 1:
            dg = digits(p, S5 if p == 5 else S7)
            if a == 1: res = [d[0] for d in dg]
            else:
                lvl = rng.randint(1, a)                        # the level at which the shape sits
                res = []
                for (c, g) in dg:
                    x = (g % p ** (lvl - 1)) + p ** (lvl - 1) * c if lvl > 1 else c
                    if lvl < a: x += p ** lvl * (rng.randrange(p ** (a - lvl)) if rng.random() < 0.3 else 0)
                    res.append(x % p ** a)
                if lvl == 1 and a == 2 and rng.random() < 0.5:   # groups told apart: other groups need another first digit: redo simply
                    res = [(c + p * g) % p ** a for (c, g) in dg]
                    if rng.random() < 0.5: res = [((g % p) + p * c) % p ** a for (c, g) in dg]
        else:
            k = rng.randint(1, min(4, p ** a)); pool = rng.sample(range(p ** a), k); res = [rng.choice(pool) for _ in range(m)]
        # CRT
        q = p ** a; inv = pow(mod, -1, q)
        B = [(b + mod * (((r - b) * inv) % q)) % (mod * q) for b, r in zip(B, res)]; mod *= q
    if rng.random() < 0.35:                                     # pairs
        B.sort(); k = rng.randint(1, 7)
        for t in range(k): B[2 * t + 1] = B[2 * t]
    return B
def build_rows(n):
    split = rng.choice(sorted(ROWS)); sizes = list(split) + [0] * (3 - len(split)); rng.shuffle(sizes)
    cl3 = [c for c, k in enumerate(sizes) for _ in range(k)]
    B = build(n // 3 if rng.random() < 0.5 else n)
    B = [b % (n // 3) for b in B]
    out = []
    for b, c in zip(B, cl3):
        x = next(t for t in range(b, n, n // 3) if t % 3 == c) if (n // 3) % 3 else None
        if x is None:                                            # n divisible by 9: keep b modulo n/3^a, set the 3-digits
            a = v(3, n); q = n // 3 ** a; low = c + 3 * rng.choice([0, 0, 1, 2]) + (9 * rng.choice([0, 0, 1, 2]) if a > 2 else 0)
            low %= 3 ** a; x = next(t for t in range(low, n, 3 ** a) if t % q == b % q)
        out.append(x)
    if rng.random() < 0.4:
        out.sort(key=lambda x: (x % 3, x)); i = 0
        while i + 1 < m:
            if out[i] % 3 == out[i + 1] % 3 and rng.random() < 0.7: out[i + 1] = out[i]; i += 2
            else: i += 1
    return out, tuple(sorted(Counter(x % 3 for x in out).values(), reverse=True))
t0 = time.time(); done = 0; fails = 0; hist = Counter(); mx = Counter(); persplit = Counter(); best = {}
while time.time() - t0 < secs:
    n = rng.choice(MODS)
    if mode == 'n14':
        B = build(n); a = analyse(B, n); done += 1; A, s, bm, N, II, III = a['masks']; bad = []
        Np = a['Np']; hist[Np] += 1
        if Np > 34: bad.append("N' = %d > 34" % Np)
        const7 = any(bm[d][0] for d in bm if d > 1 and v(7, d) > 0 and d == 7 ** v(7, d))
        if Np > 32 and not const7: bad.append("N' = %d > 32 and fourteen equal signs not bad at a power of 7" % Np)
        l5 = live_levels(B, n, 5); l7 = live_levels(B, n, 7)
        N5 = 0
        if l5:
            i1 = min(l5); N5 = 2 * int((bm[5 ** i1] & (s != 0)).sum())
            if N5 > 32: bad.append('N_5 = %d > 32' % N5)
            if N5 > 0 and Np > N5 + 2: bad.append("N_5 = %d > 0 and N' = %d > N_5 + 2" % (N5, Np))
            if N5 > 0 and Np > N5 and not const7: bad.append("N_5 > 0, N' > N_5, and equal signs not bad at a power of 7")
            mx[('N_5', tuple(l5[i1][0]), l5[i1][1])] = max(mx[('N_5', tuple(l5[i1][0]), l5[i1][1])], N5)
        if N5 == 0 and Np > 30: bad.append("N_5 empty and N' = %d > 30" % Np)
        for d in bm:                                              # Lemma R14
            if d % 3 == 0 or not bm[d].any(): continue
            k = v(5, d)
            if k >= 1 and k in l5 and min(l5) < k: bad.append('R14 (i): bad at %d, levels of 5 live: %s' % (d, sorted(l5)))
            k = v(7, d)
            if k >= 1 and k in l7 and min(l7) < k: bad.append('R14 (ii): bad at %d, levels of 7 live: %s' % (d, sorted(l7)))
        if bad: fails += 1; print('FAILURE', n, sorted(B), bad, flush=True)
        if Np >= 30 and (n, Np) not in best: best[(n, Np)] = sorted(B)
    else:
        B, split = build_rows(n); a = analyse(B, n); done += 1; bad = []
        split = a['split']                                       # the true 3-split, at whatever level (a multiset built in one class modulo 3 splits lower)
        II, III = ROWS[split]; persplit[split] += 1
        if a['II'] > II: bad.append('II %d > %d' % (a['II'], II))
        if a['III'] > III: bad.append('III %d > %d' % (a['III'], III))
        if a['Np'] > NP: bad.append("N' %d > %d" % (a['Np'], NP))
        if a['beyond'] > total(split): bad.append('beyond %d > %d' % (a['beyond'], total(split)))
        if a['low_outside_N']: bad.append('Lemma T')
        if len(split) == 2 and a['IIx']: bad.append('two classes: II outside F_0 and N')
        if split == (10, 2, 2) and a['IIIx'] > 152: bad.append('IIIx %d > 152' % a['IIIx'])
        if split == (10, 2, 2) and a['IIx'] > 428: bad.append('IIx %d > 428' % a['IIx'])
        for key in ('II', 'III', 'beyond'): mx[(split, key)] = max(mx[(split, key)], a[key])
        if bad: fails += 1; print('FAILURE', split, n, sorted(B), bad, flush=True)
print('mode %s seed %d moduli %s: multisets %d, failures %d, seconds %.0f' % (mode, seed, MODS, done, fails, time.time() - t0))
if mode == 'n14':
    print("   N' met (value: multisets):", sorted(hist.items()))
    print('   largest N_5 met by structure of the first live level of 5 (full groups; elements outside):')
    for k in sorted(mx, key=lambda k: -mx[k]):
        if mx[k] > 0: print('      %s outside %d: %d' % (list(k[1]), k[2], mx[k]))
    for k in sorted(best): print("   example N' = %d on Z_%d: %s" % (k[1], k[0], best[k]))
else:
    for split in sorted(ROWS, reverse=True):
        print('   %s: multisets %d; largest met II %d (row %d), III %d (row %d), whole %d (row %d)' % (split, persplit[split], mx[(split, 'II')], ROWS[split][0], mx[(split, 'III')], ROWS[split][1], mx[(split, 'beyond')], total(split)))
