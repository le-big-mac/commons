"""Referee's test of Lemma S ((S2) to (S9)), Lemma N and Lemma 3 (a), from the definition (core.py).
N(A) = signings bad at some e | n with 3 not dividing e (e = 1 included); N'(A) = N(A) minus "signs add up to 0".
Asserted (counts are signings of 2^r):
  r=2: bad => opposite signs.   r=3: N = empty, bad => three equal signs.   r=4: bad => sum 0.
  r=5: N inside "five equal signs"; every bad signing has sum +-3 or five equal signs (fact (beta)).
  r=6: N' empty.   r=7: |N| <= 8; every signing bad at a power of 3 has sum +-3 (fact (alpha)); |L_5| <= 6, |L_7| <= 2.
  r=8: N' empty.   r=9: |N| <= 26; Lemma 3 (a): |L_5| <= 22, <= 18 unless the first live level of 5 is ((5,1,1,1,1);0);
  |L_7| <= 6, <= 4 unless the live level of 7 is ((3,1,..,1);0).   r=10: |N'| <= 2.
usage: les.py ex N R | rand SEED SECONDS R [MODULI] | climb SEED SECONDS R [MODULI]"""
import sys, time, random, itertools
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n1b')
from core import *
stats = Counter(); fails = []; rec = {}
def fail(kind, B, n, extra=''):
    stats['FAIL ' + kind] += 1
    if len(fails) < 30: fails.append((kind, list(B), n, extra))
    print('FAILURE', kind, list(B), n, extra, flush=True)
def live_levels(B, q, a):
    """list of (level, structures) for the live levels of q: structure = (sizes of a full group largest first, R)."""
    out = []
    for i in range(1, a + 1):
        groups = {}
        for b in B: groups.setdefault(b % q ** (i - 1), Counter())[b % q ** i] += 1
        st = [(tuple(sorted(g.values(), reverse=True)), len(B) - sum(g.values())) for g in groups.values() if len(g) == q]
        if st: out.append((i, st))
    return out
def vp(d, p):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k
def analyse(B, n):
    r = len(B); E = sg(r); M = mod(n); bm = M.badmat(B, E); divs = M.divs; SUM = E.sum(1).astype(int)
    F0 = bm[:, 0]; bad = bm.any(axis=1); N = bm[:, M.v3 == 0].any(axis=1); Np = N & ~F0
    nN = 2 * int(N.sum()); nNp = 2 * int(Np.sum()); eq = np.abs(SUM) == r
    stats['multisets r=%d' % r] += 1
    if nN: stats['with N nonempty r=%d' % r] += 1
    if nNp: stats["with N' nonempty r=%d" % r] += 1
    key = 'largest |N| r=%d' % r; stats[key] = max(stats[key], nN)
    key = "largest |N'| r=%d" % r; stats[key] = max(stats[key], nNp)
    if r == 2 and (bad & (SUM != 0)).any(): fail('S2', B, n)
    if r == 3:
        if nN: fail('S3 N', B, n)
        if (bad & ~eq).any(): fail('S3 equal', B, n)
    if r == 4 and (bad & (SUM != 0)).any(): fail('S4', B, n)
    if r == 5:
        if (N & ~eq).any(): fail('S5', B, n)
        if (bad & ~eq & (np.abs(SUM) != 3)).any(): fail('beta', B, n)
    if r in (6, 8) and nNp: fail('S%d' % r, B, n, nNp)
    if r == 7 and nN > 8: fail('S7', B, n, nN)
    if r == 9 and nN > 26: fail('S9', B, n, nN)
    if r == 10 and nNp > 2: fail('N', B, n, nNp)
    if r in (7, 9):
        f = M.f; p3 = np.array([all(p == 3 for p in factor(d)) for d in divs])
        X = bm[:, p3].any(axis=1) & ~F0
        if r == 7 and (X & (np.abs(SUM) != 3)).any(): fail('alpha: sum on X', B, n)
        for q, c1, c2, heavy in ((5, 22, 18, (5, 1, 1, 1, 1)), (7, 6, 4, (3, 1, 1, 1, 1, 1, 1))) if r == 9 else ((5, 6, 6, None), (7, 2, 2, None)):
            if q not in f: continue
            ll = live_levels(B, q, f[q])
            if not ll: continue
            i, st = ll[0]
            cols = np.array([max(factor(d)) == q and vp(d, q) == i if d > 1 else False for d in divs])
            L = 2 * int(bm[:, cols].any(axis=1).sum())
            stats['live first levels of %d, r=%d' % (q, r)] += 1
            isheavy = heavy is not None and (heavy, 0) in st
            key = 'largest |L_%d| r=%d %s' % (q, r, 'heavy structure' if isheavy else 'other structures'); stats[key] = max(stats[key], L)
            if L > (c1 if isheavy else c2): fail('Lemma 3(a)/Prop 5 L_%d' % q, B, n, (st, L))
            if len(ll) > 1:
                i2 = ll[1][0]; cols2 = np.array([max(factor(d)) == q and vp(d, q) == i2 if d > 1 else False for d in divs])
                stats['two live levels of %d, r=%d' % (q, r)] += 1
                if bm[:, cols2].any(): fail('Remark 6.1: deeper level not empty', B, n)
    return nN, nNp
def report():
    print('--- stats'); [print(' ', k, v) for k, v in sorted(stats.items())]
    print('--- failures:', len(fails)); [print(' ', f) for f in fails]; sys.stdout.flush()
if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'ex':
        n = int(sys.argv[2])
        for r in [int(x) for x in sys.argv[3].split(',')]:
            for c in itertools.combinations_with_replacement(range(n), r - 1): analyse((0,) + c, n)
            print('all multisets of', r, 'elements containing 0 on Z_%d done' % n, round(time.time() - t0, 1), flush=True)
    else:
        rng = random.Random(int(sys.argv[2])); secs = float(sys.argv[3]); rs = [int(x) for x in sys.argv[4].split(',')]
        mods = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else [5, 7, 25, 35, 49, 125, 175, 245, 55, 77, 385, 875, 1225, 15, 21, 45, 105, 75, 315, 525, 225, 63]
        bymod = Counter()
        while time.time() - t0 < secs:
            n = rng.choice(mods); r = rng.choice(rs)
            B, comp = gen_tree(n, r, rng); nN, nNp = analyse(B, n); bymod[(r, n)] += 1
            if mode == 'climb':
                cur = nNp if r in (6, 8, 10) else nN
                for _ in range(40):
                    B2, comp2 = mutate(n, comp, rng); a, b = analyse(B2, n); bymod[(r, n)] += 1
                    val = b if r in (6, 8, 10) else a
                    if val >= cur: B, comp, cur = B2, comp2, val
        print('--- multisets by r and modulus:')
        for r in rs: print('  r=%d:' % r, ' '.join('%d:%d' % (n, c) for (q, n), c in sorted(bymod.items()) if q == r))
    print(mode, sys.argv[2:], 'seconds', round(time.time() - t0, 1)); report()
