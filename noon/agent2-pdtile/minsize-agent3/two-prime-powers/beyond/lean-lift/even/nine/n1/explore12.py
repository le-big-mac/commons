"""Twelve elements: RECORDS ONLY, nothing is asserted but "bad at 1 = sum 0".  Exact: all 4096 signings, "bad at d"
from the definition (eng.redmat).  By 3-split: the largest numbers met of |N'| (bad at a divisor > 1 prime to 3, not
sum 0), |(II u III) \\ F0| and |Bad \\ F0|, in signings of 4096; 539/2048 means |Bad \\ F0| = 154.
usage: explore12.py rand|cls|unif SEED SECONDS"""
import sys, random, time
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/signspicture')
from eng import redmat, divisors, values
from test9 import signs, facs, info, crt_maker, tree_res
m = 12; A = signs(m); SUM = A.sum(1); N = 1 << m; F0 = SUM == 0
SPLITS = [(a, b) for a in range(11, 5, -1) for b in [12 - a]] + [(a, b, 12 - a - b) for a in range(10, 3, -1) for b in range(a, 0, -1) if 0 < 12 - a - b <= b]
stats = Counter(); rec = {}; top = []
def analyse(B, n):
    Bm = np.array(B); j0 = 0; pat = (m,); j = 1
    while n % 3 ** j == 0:
        cl = Counter(b % 3 ** j for b in B)
        if len(cl) > 1: pat = tuple(sorted(cl.values(), reverse=True)); j0 = j; break
        j += 1
    allbad = np.zeros(N, dtype=bool); Np = np.zeros(N, dtype=bool); I23 = np.zeros(N, dtype=bool)
    for d, R, f in info(n):
        bd = ~np.any(A @ R[Bm % d], axis=1); allbad |= bd; v3 = f.get(3, 0)
        if d == 1: assert np.array_equal(bd, F0)
        elif v3 == 0: Np |= bd
        elif j0 and v3 >= j0: I23 |= bd
    Np &= ~F0; stats['multisets'] += 1
    nN = int(Np.sum()); nI = int((I23 & ~F0).sum()); nout = int((allbad & ~F0).sum())
    r = rec.setdefault(pat, [0, 0, 0, 0]); r[0] += 1; r[1] = max(r[1], nI); r[2] = max(r[2], nout); r[3] = max(r[3], nN)
    if nout > 154: stats['ABOVE 539/2048'] += 1; top.append((nout, list(B), n))
    if nout == 154: stats['with exactly 539/2048'] += 1
    return int(allbad.sum())
def gen_struct(n, rng):
    f, mods, coef = crt_maker(n); B = [0] * m
    for (p, a), cf in zip(f.items(), coef):
        r = tree_res(p, a, m, rng) if rng.random() < 0.9 else [rng.randrange(p ** a) for _ in range(m)]
        for k in range(m): B[k] = (B[k] + cf * r[k]) % n
    return B
def gen_cls(n, rng):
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
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time(); per = Counter()
    mods = {'rand': [9, 15, 21, 27, 45, 45, 63, 75, 105, 135, 225, 315], 'cls': [9, 15, 27, 45, 45, 75, 105, 135, 225, 315], 'unif': [9, 15, 21, 27, 45, 63]}[mode]
    gen = {'rand': gen_struct, 'cls': gen_cls, 'unif': lambda n, r: [r.randrange(n) for _ in range(m)]}[mode]
    while time.time() - t0 < lim:
        for n in mods:
            for _ in range(5): analyse(gen(n, rng), n); per[n] += 1
    print('== twelve elements, records only, %s, seed %d; multisets by modulus %s' % (mode, seed, dict(sorted(per.items()))))
    for k in sorted(stats): print('  %-40s %d' % (k, stats[k]))
    print('  by 3-split: multisets; largest |(II u III) \\ F0|; largest |Bad \\ F0|; largest |N\'|   (signings of 4096; 539/2048 is 154)')
    for pat in sorted(rec, key=lambda p: (len(p), tuple(-x for x in p))):
        r = rec[pat]; print('   %-12s %8d   %4d   %4d   %3d' % (pat, r[0], r[1], r[2], r[3]))
    print('  above 154:', top[:5])
    rng2 = random.Random(seed + 1); ok = 0
    for _ in range(10):
        n = rng2.choice([15, 21, 45]); B = gen_struct(n, rng2); cnt, r = values(B, n)
        if cnt.get(0, 0) == analyse(B, n): ok += 1
    print('  cross-check with eng.values (bad count equal): %d of 10' % ok); print('seconds: %.0f' % (time.time() - t0))
