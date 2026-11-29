"""Lemma S tested directly: for multisets A of r = 3, 5, 6, 7, 8, 9 elements on an odd modulus n,
N(A) = signings bad at some d | n with 3 not dividing d (d = 1 included), all 2^r signings, from the definition.
Asserted: r=3: N empty; r=5: every signing of N has five equal signs; r=6, 8: N inside "sum 0";
r=7: |N| <= 8 (of 128); r=9: |N| <= 26 (of 512).      usage: test_S.py SEED SECONDS"""
import sys, random, time, itertools
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/signspicture')
from eng import redmat, divisors
from test9 import signs, facs, info, crt_maker, tree_res
SG = {r: signs(r) for r in (3, 5, 6, 7, 8, 9)}
stats = Counter(); fails = []; big = Counter()
def check(A, n):
    r = len(A); S = SG[r]; Am = np.array(A); N = np.zeros(1 << r, dtype=bool)
    for d, R, f in info(n):
        if d % 3: N |= ~np.any(S @ R[Am % d], axis=1)
    sm = S.sum(1); cnt = int(N.sum()); stats['r=%d multisets' % r] += 1
    if cnt and r % 2: stats['r=%d multisets with N nonempty' % r] += 1
    if r % 2 == 0 and (N & (sm != 0)).any(): bad = 'N outside sum 0'
    elif r == 3 and cnt: bad = 'N nonempty'
    elif r == 5 and (N & (np.abs(sm) != 5)).any(): bad = 'N not all equal'
    elif r == 7 and cnt > 8: bad = 'N above 8'
    elif r == 9 and cnt > 26: bad = 'N above 26'
    else: bad = None
    if r in (7, 9): big[r] = max(big[r], cnt)
    if bad:
        stats['FAIL r=%d %s' % (r, bad)] += 1
        if len(fails) < 10: fails.append((r, list(A), n, cnt))
def gen(n, r, rng):
    f, mods, coef = crt_maker(n); B = [0] * r
    for (p, a), cf in zip(f.items(), coef):
        x = tree_res(p, a, r, rng) if rng.random() < 0.9 else [rng.randrange(p ** a) for _ in range(r)]
        for k in range(r): B[k] = (B[k] + cf * x[k]) % n
    return B
if __name__ == '__main__':
    seed = int(sys.argv[1]); lim = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    for n in (5, 7):
        for r in (3, 5, 6, 7, 8, 9):
            for rest in itertools.combinations_with_replacement(range(n), r - 1): check((0,) + rest, n)
    ex = dict(stats)
    mods = [25, 35, 35, 49, 125, 175, 175, 245, 1225, 15, 21, 45, 75, 105, 105, 315, 525, 735]
    while time.time() - t0 < lim:
        for n in mods:
            for r in (3, 5, 6, 7, 7, 8, 8, 9, 9):
                check(gen(n, r, rng), n)
    print('== Lemma S: exhaustive on Z_5 and Z_7 (multisets containing 0):', {k: v for k, v in sorted(ex.items()) if 'multisets' in k and 'with' not in k})
    print('   then tree-shaped random multisets on', sorted(set(mods)), 'seed', seed)
    for k in sorted(stats): print('  %-40s %d' % (k, stats[k]))
    print('  largest |N| met: r=7: %d (bound 8), r=9: %d (bound 26)' % (big[7], big[9]))
    print('  FAILURES:', len(fails), fails[:5]); print('seconds: %.0f' % (time.time() - t0))
