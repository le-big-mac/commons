"""Referee's test of Theorem 5, Lemma N and Lemma T (ten elements), from the definition (core.py).
For every multiset visited: Bad, F0 = bad at 1 (= signs add up to 0), N = bad at some e prime to 3, N' = N \\ F0,
II = bad at some d with 3^j0 || d, III = bad at some d with 3^(j0+1) | d.  Asserted:
  T1   bad at 3^j e (j < j0, or no split) implies bad at e                      (Lemma T, first case)
  N    |N'| <= 2                                                                (Lemma N)
  P2   |II \\ F0| <= 2*IIB[split], P3 |III \\ F0| <= 2*IIIB[split]               (the two parts of each row of the proof)
  T5   |Bad \\ F0| <= 2*T5[split]                                               (Theorem 5)
  MAX  |Bad| <= 292
  55   split (5,5): in III every class has sum +-3 or +-5, and not both mixed orders occur
usage: ten.py ex N | cls SEED SECONDS [MODULI] | climb SEED SECONDS [MODULI] | tree SEED SECONDS | unif SEED SECONDS
counts are signings of 1024."""
import sys, time, random, itertools
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n1b')
from core import *
m = 10; E = sg(m); SUM = E.sum(1).astype(int)
T5 = {(10,): 1, (9, 1): 1, (8, 2): 9, (7, 3): 19, (6, 4): 7, (5, 5): 17, (8, 1, 1): 14, (7, 2, 1): 1, (6, 3, 1): 13,
      (5, 4, 1): 11, (6, 2, 2): 20, (5, 3, 2): 15, (4, 4, 2): 17, (4, 3, 3): 19}
IIB = {(10,): 0, (9, 1): 0, (8, 2): 0, (7, 3): 0, (6, 4): 0, (5, 5): 1, (8, 1, 1): 13, (7, 2, 1): 0, (6, 3, 1): 12,
       (5, 4, 1): 10, (6, 2, 2): 15, (5, 3, 2): 4, (4, 4, 2): 16, (4, 3, 3): 12}
IIIB = {(10,): 0, (9, 1): 0, (8, 2): 8, (7, 3): 18, (6, 4): 6, (5, 5): 16, (8, 1, 1): 0, (7, 2, 1): 0, (6, 3, 1): 0,
        (5, 4, 1): 0, (6, 2, 2): 4, (5, 3, 2): 10, (4, 4, 2): 0, (4, 3, 3): 6}
SPLITS = list(T5)
stats = Counter(); fails = []; rec = {}; bymod = Counter(); mixed55 = Counter()
def fail(kind, B, n, extra=''):
    stats['FAIL ' + kind] += 1
    if len(fails) < 30: fails.append((kind, list(B), n, extra))
    print('FAILURE', kind, list(B), n, extra, flush=True)
def analyse(B, n, kind=''):
    M = mod(n); bm = M.badmat(B, E); divs = M.divs; v3 = M.v3
    F0 = bm[:, 0]
    if not np.array_equal(F0, SUM == 0): fail('bad at 1 is not sum 0', B, n)
    j0, pat, cls = split3(B, n)
    bad = bm.any(axis=1)
    N = bm[:, v3 == 0].any(axis=1); Np = N & ~F0
    # Lemma T, first case, divisor by divisor
    for k, d in enumerate(divs):
        j = v3[k]
        if j >= 1 and (j0 == 0 or j < j0):
            e = d // 3 ** j
            if (bm[:, k] & ~bm[:, divs.index(e)]).any(): fail('T1', B, n, d)
    if j0:
        II = bm[:, v3 == j0].any(axis=1); III = bm[:, v3 > j0].any(axis=1)
    else:
        II = np.zeros(len(E), bool); III = II
    nN = 2 * int(Np.sum()); nII = 2 * int((II & ~F0).sum()); nIII = 2 * int((III & ~F0).sum())
    nout = 2 * int((bad & ~F0).sum()); nbad = 2 * int(bad.sum())
    if (bad & ~(F0 | Np | II | III)).any(): fail('cover', B, n)
    if nN > 2: fail('N', B, n, nN)
    if nII > 2 * IIB[pat]: fail('P2', B, n, (pat, nII))
    if nIII > 2 * IIIB[pat]: fail('P3', B, n, (pat, nIII))
    if nout > 2 * T5[pat]: fail('T5', B, n, (pat, nout))
    if nbad > 292: fail('MAX', B, n, nbad)
    if pat == (5, 5) and III.any():
        s0 = np.abs(E[:, cls[0]].sum(1)).astype(int); s1 = np.abs(E[:, cls[1]].sum(1)).astype(int)
        t = III
        if not np.isin(s0[t], (3, 5)).all() or not np.isin(s1[t], (3, 5)).all(): fail('55 sums', B, n)
        o1 = bool((t & (s0 == 3) & (s1 == 5)).any()); o2 = bool((t & (s0 == 5) & (s1 == 3)).any())
        mixed55[(o1, o2)] += 1
        if o1 and o2: fail('55 both mixed orders', B, n)
    stats['multisets'] += 1; stats['kind ' + kind] += 1
    if nN: stats["with N' nonempty"] += 1
    if nbad == 292: stats['with exactly 292'] += 1
    r = rec.setdefault(pat, [0, 0, 0, 0, 0, 0]); r[0] += 1
    for q, v in enumerate((nII, nIII, nout, nN, nbad)): r[q + 1] = max(r[q + 1], v)
    bymod[(pat, n)] += 1
    return nout, nbad, pat
def report():
    print('--- stats'); [print(' ', k, v) for k, v in sorted(stats.items())]
    print('--- by split: multisets | max II\\F0 (allowed) | max III\\F0 (allowed) | max Bad\\F0 (allowed) | max N\' | max Bad')
    for p in SPLITS:
        if p in rec:
            r = rec[p]; print(' ', p, r[0], '|', r[1], '(%d)' % (2 * IIB[p]), '|', r[2], '(%d)' % (2 * IIIB[p]), '|', r[3], '(%d)' % (2 * T5[p]), '|', r[4], '|', r[5])
        else: print(' ', p, 0)
    print('--- (5,5): multisets with III nonempty, by (order X-L occurs, order L-X occurs):', dict(mixed55))
    print('--- by split and modulus:')
    for p in SPLITS:
        print(' ', p, ' '.join('%d:%d' % (n, c) for (q, n), c in sorted(bymod.items()) if q == p))
    print('--- failures:', len(fails)); [print(' ', f) for f in fails]
    sys.stdout.flush()
MODS = [9, 27, 45, 135, 63, 189, 315, 945, 225, 675, 1575, 75, 525, 99, 495, 4725]
if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'ex':
        n = int(sys.argv[2])
        for c in itertools.combinations_with_replacement(range(n), m - 1): analyse((0,) + c, n, 'all containing 0 on Z_%d' % n)
    elif mode in ('tree', 'unif'):
        rng = random.Random(int(sys.argv[2])); secs = float(sys.argv[3])
        mods = [9, 27, 15, 45, 135, 21, 63, 105, 315, 75, 225, 35, 175, 945, 1575, 525, 33, 165] if mode == 'tree' else [9, 15, 21, 27, 45, 63, 75, 105]
        while time.time() - t0 < secs:
            n = rng.choice(mods)
            for _ in range(50):
                B = gen_tree(n, m, rng)[0] if mode == 'tree' else [rng.randrange(n) for _ in range(m)]
                analyse(B, n, mode)
    elif mode in ('cls', 'climb'):
        rng = random.Random(int(sys.argv[2])); secs = float(sys.argv[3])
        mods = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else MODS
        only = [tuple(int(x) for x in s.split('.')) for s in sys.argv[5].split(',')] if len(sys.argv) > 5 else SPLITS[2:]
        best = {}
        while time.time() - t0 < secs:
            n = rng.choice(mods); pat = rng.choice(only)
            B, comp = gen_split_first(n, pat, rng)
            nout, nbad, p = analyse(B, n, mode + ' start'); cur = (nout - 2 * T5[p]) if mode == 'cls' else nbad
            steps = 60 if n < 1000 else 25
            for _ in range(steps):
                B2, comp2 = mutate(n, comp, rng)
                nout2, nbad2, p2 = analyse(B2, n, mode + ' step')
                val = (nout2 - 2 * T5[p2]) if mode == 'cls' else nbad2
                if mode == 'cls' and p2 != pat: continue           # stay in the split
                if val >= cur: B, comp, cur = B2, comp2, val
            key = pat if mode == 'cls' else 'all'
            if key not in best or cur > best[key][0]: best[key] = (cur, list(B), n)
        print('--- best end points (value = Bad\\F0 minus allowed for cls; = Bad for climb):')
        for k, v in best.items(): print(' ', k, v)
    print(mode, sys.argv[2:], 'seconds', round(time.time() - t0, 1))
    report()
