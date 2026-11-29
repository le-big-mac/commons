"""Ten elements, the proof by the 3-tree first (Lemma T, Lemma N, Theorem 9).  Exact: all 1024 signings, "bad at d"
from the definition (eng.redmat).  For every multiset: with j0 the split level and F0 = "sum 0",
  N'  = bad at some d > 1 prime to 3, not in F0            (claim: at most 2 signings)
  II  = bad at some d with 3^j0 || d, III = bad at some d with 3^(j0+1) | d
  claim: |(II u III) \\ F0| <= 2*(BOUND[split] - 1), |Bad \\ F0| <= 2*BOUND[split] <= 40, and Bad = F0 u N' u II u III.
usage: test10b.py ex N [SECONDS] | rand SEED SECONDS | unif SEED SECONDS | cls SEED SECONDS (added later: split first)"""
import sys, random, time, itertools
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/signspicture')
from eng import redmat, divisors, values
from test9 import signs, facs, info, crt_maker, tree_res
m = 10; A = signs(m); SUM = A.sum(1); N = 1 << m; F0 = SUM == 0
BOUND = {(10,): 1, (9, 1): 1, (8, 2): 9, (7, 3): 19, (6, 4): 7, (5, 5): 17, (8, 1, 1): 14, (7, 2, 1): 1, (6, 3, 1): 13,
         (6, 2, 2): 20, (5, 4, 1): 11, (5, 3, 2): 15, (4, 4, 2): 17, (4, 3, 3): 19}       # units of 1/512; (5,3,2) was 19 in the first six runs
stats = Counter(); fails = []; rec = {}
def fail(kind, B, n, extra=''):
    stats['FAIL ' + kind] += 1
    if len(fails) < 20: fails.append((kind, list(B), n, extra))
def analyse(B, n):
    Bm = np.array(B); j0 = 0; pat = (m,); j = 1
    while n % 3 ** j == 0:
        cl = Counter(b % 3 ** j for b in B)
        if len(cl) > 1: pat = tuple(sorted(cl.values(), reverse=True)); j0 = j; break
        j += 1
    allbad = np.zeros(N, dtype=bool); Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    low = np.zeros(N, dtype=bool)
    for d, R, f in info(n):
        bd = ~np.any(A @ R[Bm % d], axis=1); allbad |= bd; v3 = f.get(3, 0)
        if d == 1:
            if not np.array_equal(bd, F0): fail('bad at 1 is not sum 0', B, n)
        elif v3 == 0: Np |= bd
        elif j0 == 0 or v3 < j0: low |= bd
        elif v3 == j0: II |= bd
        else: III |= bd
    Np &= ~F0; stats['multisets'] += 1
    if (low & ~(F0 | Np)).any(): fail('Lemma T (N): bad at 3^j e, j < j0, but not at a divisor prime to 3', B, n)
    nN = int(Np.sum()); nI = int(((II | III) & ~F0).sum()); nout = int((allbad & ~F0).sum())
    if nN: stats['multisets with N\' nonempty'] += 1
    if nN > 2: fail("N' has more than 2 signings", B, n, nN)
    if nI > 2 * (BOUND[pat] - 1): fail('II u III outside F0 above its bound', B, n, (pat, nI))
    if nout > 2 * BOUND[pat]: fail('bad outside F0 above the bound of its split', B, n, (pat, nout))
    if nout > 40: fail('MORE THAN 146/512 BAD', B, n, nout)
    if nout == 40: stats['multisets with exactly 146/512 bad'] += 1
    r = rec.setdefault(pat, [0, 0, 0, 0]); r[0] += 1; r[1] = max(r[1], nI); r[2] = max(r[2], nout); r[3] = max(r[3], nN)
    return int(allbad.sum())
def gen_struct(n, rng):
    f, mods, coef = crt_maker(n); B = [0] * m
    for (p, a), cf in zip(f.items(), coef):
        r = tree_res(p, a, m, rng) if rng.random() < 0.9 else [rng.randrange(p ** a) for _ in range(m)]
        for k in range(m): B[k] = (B[k] + cf * r[k]) % n
    return B
SPLITS = [p for p in BOUND if len(p) > 1]
def gen_cls(n, rng):
    """the 3-split chosen first, then every class gets trees of its own for 3, 5 and 7 (or a common tree)"""
    f, mods, coef = crt_maker(n); a3 = f[3]; pat = rng.choice(SPLITS)
    lv = rng.randint(1, a3); base = rng.randrange(3 ** (lv - 1)); digs = rng.sample(range(3), len(pat))
    idx = list(range(m)); rng.shuffle(idx); cls = []; k = 0
    for sz in pat: cls.append(idx[k:k + sz]); k += sz
    res = {p: [0] * m for p in f}
    for c, dg in zip(cls, digs):
        sub = tree_res(3, a3 - lv, len(c), rng) if a3 > lv else [0] * len(c)
        for t, i in enumerate(c): res[3][i] = base + dg * 3 ** (lv - 1) + 3 ** lv * sub[t]
    for p in f:
        if p == 3: continue
        if rng.random() < 0.3: res[p] = tree_res(p, f[p], m, rng)
        else:
            for c in cls:
                sub = tree_res(p, f[p], len(c), rng)
                for t, i in enumerate(c): res[p][i] = sub[t]
    B = [0] * m
    for (p, a), cf in zip(f.items(), coef):
        for i in range(m): B[i] = (B[i] + cf * res[p][i]) % n
    return B
def report(tag):
    print('==', tag)
    for k in sorted(stats): print('  %-50s %d' % (k, stats[k]))
    print('  by 3-split: multisets; largest |(II u III) \\ F0| met (bound); largest |Bad \\ F0| met (bound); largest |N\'| met; all in signings of 1024')
    for pat in sorted(rec, key=lambda p: (len(p), tuple(-x for x in p))):
        r = rec[pat]; print('   %-12s %8d   %3d (%2d)   %3d (%2d)   %d' % (pat, r[0], r[1], 2 * (BOUND[pat] - 1), r[2], 2 * BOUND[pat], r[3]))
    print('  FAILURES:', len(fails), fails[:6]); sys.stdout.flush()
if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'ex':
        n = int(sys.argv[2]); lim = float(sys.argv[3]) if len(sys.argv) > 3 else 780; done = True
        for rest in itertools.combinations_with_replacement(range(n), m - 1):
            analyse((0,) + rest, n)
            if stats['multisets'] % 4096 == 0 and time.time() - t0 > lim: done = False; break
        report('all multisets of ten elements containing 0 on Z_%d: %s' % (n, 'COMPLETE' if done else 'STOPPED BY THE CLOCK'))
    else:
        seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); per = Counter()
        mods = [9, 15, 21, 27, 35, 45, 45, 63, 75, 105, 105, 135, 147, 175, 225, 315, 315, 525, 735, 945, 1575] if mode == 'rand' else ([9, 15, 21, 27, 35, 45, 63, 75, 105] if mode == 'unif' else [15, 45, 45, 75, 105, 135, 225, 315, 315, 525, 675, 945, 1575])
        while time.time() - t0 < lim:
            for n in mods:
                for _ in range(10):
                    B = gen_struct(n, rng) if mode == 'rand' else (gen_cls(n, rng) if mode == 'cls' else [rng.randrange(n) for _ in range(m)])
                    analyse(B, n); per[n] += 1
        report('ten elements, %s, seed %d; multisets by modulus %s' % (mode, seed, dict(sorted(per.items()))))
        rng2 = random.Random(seed + 1); ok = 0
        for _ in range(40):
            n = rng2.choice([15, 21, 35, 45, 63]); B = gen_struct(n, rng2); cnt, r = values(B, n)
            if cnt.get(0, 0) == analyse(B, n): ok += 1
        print('  cross-check with eng.values (bad count equal): %d of 40' % ok)
    print('seconds: %.0f' % (time.time() - t0))
