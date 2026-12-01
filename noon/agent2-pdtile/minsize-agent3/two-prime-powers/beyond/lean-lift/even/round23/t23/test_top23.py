"""Role T23.  Theorem 2's count against exact counts: multisets with the conditions (i) to (viii) (the largest
structures at 3, 5, 7, 11, 13, 17, 19, each at its first level) and random positions of T_13, T_17, T_19; the modulus is
4849845 = 3.5.7.11.13.17.19, or times 23 with twenty-three different residues modulo 23.
ASSERTED: the exact count (lib23, all divisors) = 947100 - 4b - 2C(a+b,3) - 2C(a+b,2) - 2C(h,2) - 2[S_3 in T_19],
and (every third multiset) the exact set of bad signings = the set of the description (desc23).
usage: test_top23.py SEED SECONDS"""
import sys, time, random
from math import comb
import numpy as np
import lib23, desc23, build23
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time(); M = 23; done = 0; vals = {}; with23 = 0; sets = 0
while time.time() - t0 < SECS:
    els = list(range(M)); rng.shuffle(els)
    S3, S5, S7, y, S11 = els[0:2], els[2:6], els[6:12], els[12], els[13:]
    mode = rng.random()
    if mode < 0.35:      # the conditions (ix), (x) hold
        a = rng.choice([0, 1]); b = 0
        T13 = S3 + S5 + rng.sample(S7, a) + rng.sample(S11, 5 - a)
        while True:
            T19 = rng.sample(els, 5)
            if not set(S3) <= set(T19) and len(set(T19) & (set(S7) | {y})) <= 1: break
    else:
        T13 = S3 + S5 + rng.sample(S7 + [y] + S11, 5) if rng.random() < 0.5 else S3 + S5 + rng.sample(S7 + [y], 3) + rng.sample(S7 + [y] + S11, 5)[:2]
        T13 = list(dict.fromkeys(T13))
        while len(T13) < 11: 
            x = rng.choice(S7 + [y] + S11)
            if x not in T13: T13.append(x)
        T19 = rng.sample(els, 5) if rng.random() < 0.5 else list(dict.fromkeys(S3 + rng.sample(S7 + [y], 3)))
    T17 = S3 + S5 + [rng.choice(S7 + [y] + S11)]
    cols = {}
    cols[3] = build23.by_classes(rng, 3, [[t for t in els if t not in S3]] + [[t] for t in S3])
    cols[5] = build23.by_classes(rng, 5, [[t for t in els if t not in S5]] + [[t] for t in S5])
    cols[7] = build23.by_classes(rng, 7, [[t for t in els if t not in S7]] + [[t] for t in S7])
    cols[11] = build23.by_classes(rng, 11, [S3 + S5 + S7 + [y]] + [[t] for t in S11])
    for q, T in ((13, T13), (17, T17), (19, T19)):
        cols[q] = build23.by_classes(rng, q, [T] + [[t] for t in els if t not in T])
    if rng.random() < 0.3: cols[23] = build23.by_classes(rng, 23, [[t] for t in els]); with23 += 1
    B, n = desc23.crt_build(cols)
    a = len(set(T13) & set(S7)); b = int(y in T13); h = len(set(T19) & (set(S7) | {y})); s3 = int(set(S3) <= set(T19))
    formula = 947100 - 4 * b - 2 * comb(a + b, 3) - 2 * comb(a + b, 2) - 2 * comb(h, 2) - 2 * s3
    if done % 3 == 0:
        bad = lib23.badset(B, n); cnt = 2 * int(bad.sum()); pr = desc23.predict(B, n)
        assert np.array_equal(bad, pr['all']), ('SETS', B, n); sets += 1
    else: cnt = lib23.count(B, n)
    assert cnt == formula, ('FORMULA', B, n, cnt, formula, a, b, h, s3)
    done += 1; vals[cnt] = vals.get(cnt, 0) + 1
    print('n = %d a = %d b = %d h = %d [S_3 in T_19] = %d: count %d = formula' % (n, a, b, h, s3, cnt), flush=True)
print('DONE: %d multisets (%d with the prime 23; %d with the sets compared), no failure; counts: %s; seconds %.0f' % (done, with23, sets, sorted(vals.items(), reverse=True), time.time() - t0))
