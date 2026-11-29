"""Eleven elements (role N1, third part).  Exact: the 1024 signings with first sign + of every multiset (every
event tested is closed under negation, so a count c here is the share c/1024); "bad at d" from the definition
(the signed polynomial reduced modulo Phi_d, eng.redmat).   usage: test11.py MODE SEED SECONDS
MODE = rand | eq | x7 | unif"""
import sys, random, time
from collections import Counter
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, '/home/agent3/signspicture')
from eng import redmat, divisors, values
from test9 import signs, facs, info, crt_maker, tree_res, c, P, BETA
m = 11; A = signs(m); A = A[A[:, 0] == 1]; N = len(A); SUM = A.sum(1); assert N == 1024
E3 = {1: Fr(0), 2: Fr(0), 3: Fr(1, 4), 4: Fr(0), 5: Fr(3, 16), 6: Fr(1, 32), 7: Fr(5, 32), 8: Fr(1, 32), 9: Fr(35, 256), 10: Fr(5, 128)}
def term3(pat):
    if len(pat) == 1: return Fr(0)
    if len(pat) == 2:
        r0, r1 = pat
        return c(r0) * E3[r1] + c(r1) * E3[r0] + E3[r0] * E3[r1]
    g = sum(P(pat[0], v) * P(pat[1], v) * P(pat[2], v) for v in range(-11, 12) if v != 0)
    a = Fr(1); b = Fr(1)
    for r in pat: a *= c(r) + E3[r]; b *= c(r)
    return g + a - b
def lam(sizes, R):
    k = sum(1 for r in sizes if r == 1)
    om = Fr(1) if R == 0 else (Fr(0) if R == 1 else Fr(1, 2))
    if k == 0:
        assert sizes == (3, 2, 2, 2, 2) or R == 1, (sizes, R)
        return Fr(1, 32) * om
    phi = Fr(1, 2 ** (k - 1))
    for r in sizes:
        if r >= 2: phi *= BETA[r + 1]
    return phi * om
stats = Counter(); fails = []; best = {}; joint = {}
def fail(kind, B, n, extra=''):
    stats['FAIL ' + kind] += 1
    if len(fails) < 20: fails.append((kind, list(B), n, extra))
def analyse(B, n):
    B = list(B); Bm = np.array(B); bad = {}; fz = {}
    for d, R, f in info(n):
        bad[d] = ~np.any(A @ R[Bm % d], axis=1); fz[d] = f
    allbad = np.zeros(N, dtype=bool)
    for d in bad: allbad |= bad[d]
    nbad = int(allbad.sum()); X = np.zeros(N, dtype=bool)
    for d in bad:
        if d > 1 and set(fz[d]) == {3}: X |= bad[d]
    j = 1; pat = (m,)
    while n % 3 ** j == 0:
        cl = Counter(b % 3 ** j for b in B)
        if len(cl) > 1: pat = tuple(sorted(cl.values(), reverse=True)); break
        j += 1
    nX = int(X.sum()); stats['multisets'] += 1
    if nX > term3(pat) * 1024: fail('X above its term', B, n, (pat, nX))
    if pat == (9, 1, 1) and nX != 126: fail('(9,1,1): X not 126', B, n, nX)
    if pat != (9, 1, 1) and nX > 107: fail('X above 107', B, n, (pat, nX))
    best[('X', pat)] = max(best.get(('X', pat), 0), nX)
    cover = X.copy(); st = {}; Lfirst = {}
    for q in (5, 7, 11):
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
                cover |= L; nL = int(L.sum()); stats['live levels of %d' % q] += 1
                if not first:
                    stats['second live level of %d' % q] += 1
                    if nL: fail('deeper live level nonempty', B, n, q)
                else:
                    if nL: stats['live levels of %d with nonempty L' % q] += 1
                    if len(full) == 2:
                        stats['two full groups of %d at one level' % q] += 1; st[q] = ('two full groups', 0)
                        if nL > 4: fail('two full groups: more than 4/1024', B, n, nL)
                    else:
                        G = full[0]; sizes = tuple(sorted((len(s) for s in G), reverse=True)); R = m - sum(sizes)
                        if nL > lam(sizes, R) * 1024: fail('L above lambda', B, n, (q, sizes, R, nL))
                        key = ('L%d' % q, sizes, R); best[key] = max(best.get(key, 0), nL); st[q] = (sizes, R)
                        Lfirst[q] = (L, G, i)
                first = False
            i += 1
    if not np.array_equal(cover, allbad): fail('Lemma P', B, n)
    if pat == (9, 1, 1) and st.get(5) == ((7, 1, 1, 1, 1), 0):
        L, G, i = Lfirst[5]; stats['(9,1,1) with (7,1,1,1,1)'] += 1
        if int(L.sum()) != 35 or not np.array_equal(L, bad[5 ** i]): fail('(9,1,1)+(7,1,1,1,1): L5 is not "bad at 5^i" with 35', B, n)
    if st.get(7) == ((5, 1, 1, 1, 1, 1, 1), 0):
        L, G, i = Lfirst[7]
        T = [s for s in G if len(s) == 5][0]; S = [s[0] for s in G if len(s) == 1]
        v = A[:, S[0]]; main = np.all(A[:, S] == v[:, None], axis=1) & (A[:, T].sum(1) == v)
        if not np.array_equal(bad[7 ** i], main) or int(main.sum()) != 10: fail('bad at 7^i is not main', B, n)
        if (main & ~L).any(): fail('main not in L7', B, n)
        ne = int((L & ~main).sum())
        if ne:
            stats['(5,1^6): extra part of L7 nonempty'] += 1
            if ne != 1: fail('extra part of L7 is not 1/1024', B, n, ne)
            if pat == (9, 1, 1):
                stats['(5,1^6): extra part of L7 nonempty, 3-split (9,1,1)'] += 1
                if st.get(5) != ((6, 2, 1, 1, 1), 0): fail('extra of L7 under (9,1,1) without (6,2,1,1,1)', B, n, st.get(5))
            else: joint[('extra L7 with split', pat, st.get(5))] = 1
        else: stats['(5,1^6): extra part of L7 empty'] += 1
    if nbad > 172: fail('MORE THAN 172/1024 BAD', B, n, nbad)
    eqc = pat == (9, 1, 1) and st.get(5) == ((7, 1, 1, 1, 1), 0) and st.get(7) == ((5, 1, 1, 1, 1, 1, 1), 0) and st.get(11) == ((1,) * 11, 0)
    if eqc: stats['configurations with the four patterns'] += 1
    if (nbad == 172) != eqc: fail('equality characterisation', B, n, (nbad, pat, st))
    if nbad == 172: stats['with exactly 172/1024 bad'] += 1
    best['bad'] = max(best.get('bad', 0), nbad)
    key = (pat, st.get(5), st.get(7), st.get(11)); joint[key] = max(joint.get(key, 0), nbad)
    return nbad
def pat_res(p, a, sizes, perm, rng):
    lv = rng.randint(1, a); base = rng.randrange(p ** (lv - 1)); digs = rng.sample(range(p), len(sizes)); res = [0] * m; k = 0
    for sz, dg in zip(sizes, digs):
        sub = tree_res(p, a - lv, sz, rng) if a > lv else [0] * sz
        for t in range(sz):
            res[perm[k]] = base + dg * p ** (lv - 1) + p ** lv * sub[t]; k += 1
    return res
def combine(n, resfun):
    f, mods, coef = crt_maker(n); B = [0] * m
    for (p, a), cf in zip(f.items(), coef):
        r = resfun(p, a)
        for k in range(m): B[k] = (B[k] + cf * r[k]) % n
    return B
PATS = {3: (9, 1, 1), 5: (7, 1, 1, 1, 1), 7: (5, 1, 1, 1, 1, 1, 1), 11: (1,) * 11}
def gen_struct(n, rng):
    return combine(n, lambda p, a: tree_res(p, a, m, rng) if rng.random() < 0.9 else [rng.randrange(p ** a) for _ in range(m)])
def gen_eq(n, rng):
    def rf(p, a):
        perm = list(range(m)); rng.shuffle(perm)
        if rng.random() < 0.08: return tree_res(p, a, m, rng)          # near miss
        return pat_res(p, a, PATS[p], perm, rng)
    return combine(n, rf)
def gen_x7(n, rng):
    """elements 0..5: the six single elements at 7; 6,7,8: three; 9,10: the two single elements at 3"""
    idt = list(range(m))
    def rf(p, a):
        if p == 3: r = pat_res(3, a, (9, 1, 1), idt, rng)                   # 9, 10 are the single ones
        elif p == 5: r = pat_res(5, a, (6, 2, 1, 1, 1), [0, 1, 2, 3, 4, 5, 9, 10, 6, 7, 8], rng)
        elif p == 7: r = pat_res(7, a, (5, 1, 1, 1, 1, 1, 1), [6, 7, 8, 9, 10, 0, 1, 2, 3, 4, 5], rng)
        else: r = tree_res(p, a, m, rng)
        if rng.random() < 0.15: r[rng.randrange(m)] = rng.randrange(p ** a)
        return r
    return combine(n, rf)
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    mods = {'rand': [15, 21, 33, 35, 45, 55, 63, 75, 77, 105, 105, 165, 225, 231, 315, 385, 525, 1155, 1155, 3465],
            'unif': [15, 21, 33, 35, 45, 55, 105], 'eq': [1155, 1155, 3465, 5775], 'x7': [105, 315, 525, 1155, 1575]}[mode]
    gen = {'rand': gen_struct, 'unif': lambda n, r: [r.randrange(n) for _ in range(m)], 'eq': gen_eq, 'x7': gen_x7}[mode]
    per = Counter()
    while time.time() - t0 < lim:
        for n in mods:
            for _ in range(5):
                analyse(gen(n, rng), n); per[n] += 1
    print('== eleven elements, %s, seed %d; multisets by modulus %s' % (mode, seed, dict(sorted(per.items()))))
    for k in sorted(stats): print('  %-62s %d' % (k, stats[k]))
    print('  largest number of bad signings (of 1024 with first sign +) met:', best.get('bad'))
    for k in sorted((k for k in best if k != 'bad'), key=str):
        if k[0] == 'X': print('  X, 3-split %-12s largest met %3d  bound %s' % (k[1], best[k], term3(k[1]) * 1024))
        else: print('  %s sizes %-36s R=%d largest met %3d  bound %s' % (k[0], k[1], k[2], best[k], lam(k[1], k[2]) * 1024))
    print('  joint records with 150 or more, and where the extra part of L7 was met outside (9,1,1):')
    for k, v in sorted(joint.items(), key=lambda kv: -kv[1]):
        if v >= 150 or k[0] == 'extra L7 with split': print('   ', k, v)
    print('  FAILURES:', len(fails), fails[:6])
    rng2 = random.Random(seed + 1); ok = 0
    for _ in range(20):
        n = rng2.choice([15, 21, 33, 35, 45, 55, 105]); B = gen_struct(n, rng2); cnt, r = values(B, n)
        if cnt.get(0, 0) == 2 * analyse(B, n): ok += 1
    print('  cross-check with eng.values (bad count equal): %d of 20' % ok)
    print('seconds: %.0f' % (time.time() - t0))
