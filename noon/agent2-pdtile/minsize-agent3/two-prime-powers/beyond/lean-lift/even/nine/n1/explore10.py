"""Ten elements (role N1, second part): exact counts over all 1024 signings; tests the bounds of the partial
statement for ten elements and records, by structure, the largest joint counts met (the records are leads, no proof).
usage: explore10.py MODE SEED SECONDS      MODE = rand | unif"""
import sys, random, time
from collections import Counter
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, '/home/agent3/signspicture')
from eng import redmat, divisors, values
from test9 import signs, facs, info, crt_maker, tree_res, c, P
m = 10; A = signs(m); SUM = A.sum(1); N = 1 << m
F0 = SUM == 0
B1 = {5: {2: Fr(1, 4), 3: Fr(3, 8), 4: Fr(3, 16), 5: Fr(11, 32), 6: Fr(5, 32)}, 7: {2: Fr(1, 4), 3: Fr(3, 8), 4: Fr(1, 4)}}
OUT = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4)}
def bound(q, sizes, R):
    k = sum(1 for r in sizes if r == 1)
    if k == 0: return Fr(2, 1024)
    v = Fr(1, 2 ** (k - 1))
    for r in sizes:
        if r >= 2: v *= B1[q][r]
    return v * OUT[R]
XT = {(10,): 0, (9, 1): 0, (8, 2): 8, (7, 3): 10, (6, 4): 6, (5, 5): 9, (8, 1, 1): 0, (7, 2, 1): 0, (6, 3, 1): 0, (6, 2, 2): 19,
      (5, 4, 1): 0, (5, 3, 2): 12, (4, 4, 2): 16, (4, 3, 3): 12}
stats = Counter(); fails = []; best = {}; joint = {}
def fail(kind, B, n, extra=''):
    stats['FAIL ' + kind] += 1
    if len(fails) < 20: fails.append((kind, list(B), n, extra))
def analyse(B, n):
    Bm = np.array(B); bad = {}; fz = {}
    for d, R, f in info(n):
        bad[d] = ~np.any(A @ R[Bm % d], axis=1); fz[d] = f
    if not np.array_equal(bad[1], F0): fail('bad at 1 is not sum 0', B, n)
    allbad = np.zeros(N, dtype=bool)
    for d in bad: allbad |= bad[d]
    X = np.zeros(N, dtype=bool)
    for d in bad:
        if d > 1 and set(fz[d]) == {3}: X |= bad[d]
    X &= ~F0
    j = 1; pat = (m,)
    while n % 3 ** j == 0:
        cl = Counter(b % 3 ** j for b in B)
        if len(cl) > 1: pat = tuple(sorted(cl.values(), reverse=True)); break
        j += 1
    nX = int(X.sum()); stats['multisets'] += 1
    if nX > 2 * XT[pat]: fail('X above its term', B, n, (pat, nX))
    best[('X', pat)] = max(best.get(('X', pat), 0), nX)
    cover = X | F0; st = {}
    for q in (5, 7):
        i = 1; first = True
        while n % q ** i == 0:
            groups = {}
            for k, b in enumerate(B): groups.setdefault(b % q ** (i - 1), {}).setdefault(b % q ** i, []).append(k)
            full = [list(g.values()) for g in groups.values() if len(g) == q]
            if full:
                L = np.zeros(N, dtype=bool)
                for d in bad:
                    f = fz[d]
                    if f and max(f) == q and f[q] == i: L |= bad[d]
                cover |= L; stats['live levels of %d' % q] += 1
                if not first:
                    stats['second live level of %d' % q] += 1
                    if L.any(): fail('deeper live level nonempty', B, n, q)
                else:
                    nLo = int((L & ~F0).sum()); nLi = int((L & F0).sum())
                    if nLo: stats['live levels of %d with L outside "sum 0" nonempty' % q] += 1
                    if len(full) == 2:
                        stats['two full groups at one level of %d' % q] += 1
                        if nLo > 2: fail('two full groups: more than 2', B, n, nLo)
                        st[q] = ('two full groups',)
                    else:
                        sizes = tuple(sorted((len(s) for s in full[0]), reverse=True)); R = m - sum(sizes)
                        bd = bound(q, sizes, R) * N
                        if nLo > bd: fail('L outside sum 0 above the bound', B, n, (q, sizes, R, nLo))
                        if q == 7 and nLi: fail('L7 meets sum 0', B, n, (sizes, R, nLi))
                        key = ('L%d' % q, sizes, R); best[key] = max(best.get(key, 0), nLo); st[q] = (sizes, R)
                first = False
            i += 1
    if not np.array_equal(cover, allbad): fail('Lemma P', B, n)
    nout = int((allbad & ~F0).sum())
    if nout > 40:
        stats['MORE THAN 146/512 BAD'] += 1
        if len(fails) < 20: fails.append(('above 146/512', list(B), n, nout))
    key = (pat, st.get(5), st.get(7)); joint[key] = max(joint.get(key, 0), nout)
    best['out'] = max(best.get('out', 0), nout)
    return int(allbad.sum())
def gen_struct(n, rng):
    f, mods, coef = crt_maker(n); B = [0] * m
    for (p, a), cf in zip(f.items(), coef):
        r = tree_res(p, a, m, rng) if rng.random() < 0.9 else [rng.randrange(p ** a) for _ in range(m)]
        for k in range(m): B[k] = (B[k] + cf * r[k]) % n
    return B
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    mods = [15, 21, 35, 45, 45, 63, 75, 105, 105, 135, 147, 175, 225, 315, 315, 525, 735, 945, 1575] if mode == 'rand' else [15, 21, 35, 45, 63, 75, 105]
    per = Counter()
    while time.time() - t0 < lim:
        for n in mods:
            for _ in range(10):
                B = gen_struct(n, rng) if mode == 'rand' else [rng.randrange(n) for _ in range(m)]
                analyse(B, n); per[n] += 1
    print('== ten elements, %s, seed %d; multisets by modulus %s' % (mode, seed, dict(sorted(per.items()))))
    for k in sorted(stats): print('  %-60s %d' % (k, stats[k]))
    print('  largest number of bad signings with sum not 0 (of 1024) met:', best.get('out'), ' (146/512 means 40)')
    for k in sorted((k for k in best if k != 'out'), key=str):
        if k[0] == 'X': print('  X, 3-split %-12s largest met %3d  bound %s' % (k[1], best[k], 2 * XT[k[1]]))
        else: print('  %s sizes %-24s R=%d largest met outside "sum 0" %3d  bound %s' % (k[0], k[1], k[2], best[k], bound(int(k[0][1]), k[1], k[2]) * N))
    print('  joint records (3-split, structure at 5, structure at 7): largest number of bad signings with sum not 0; those with 24 or more:')
    for k, v in sorted(joint.items(), key=lambda kv: -kv[1]):
        if v >= 24: print('   ', k, v)
    print('  number of joint structures met:', len(joint))
    print('  FAILURES:', len(fails), fails[:6])
    rng2 = random.Random(seed + 1); ok = 0
    for _ in range(40):
        n = rng2.choice(mods[:6]); B = gen_struct(n, rng2); cnt, r = values(B, n)
        if cnt.get(0, 0) == analyse(B, n): ok += 1
    print('  cross-check with eng.values (bad count equal): %d of 40' % ok)
    print('seconds: %.0f' % (time.time() - t0))
