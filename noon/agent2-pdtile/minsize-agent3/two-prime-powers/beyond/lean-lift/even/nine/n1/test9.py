"""Tests for the nine-element theorem (role N1).  Every count is exact: all 512 signings of every multiset,
"bad at d" decided from the definition (the signed polynomial reduced modulo Phi_d with integer vectors, eng.redmat).
Modes: ex N | rand SEED SECONDS | crit SEED SECONDS | eq SEED SECONDS | six N | sixr SEED SECONDS"""
import sys, random, time, itertools
from collections import Counter
from fractions import Fraction as Fr
from math import comb
import numpy as np
sys.path.insert(0, '/home/agent3/signspicture')
from eng import redmat, divisors, values

M9 = 9
def signs(m):
    idx = np.arange(1 << m)
    return (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int64)
A9 = signs(9); SUM9 = A9.sum(1)
BETA = {1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128)}
E3 = {1: Fr(0), 2: Fr(0), 3: Fr(1, 4), 4: Fr(0), 5: Fr(3, 16), 6: Fr(1, 32), 7: Fr(5, 32), 8: Fr(1, 32)}
def c(r): return Fr(comb(r, r // 2), 2 ** r) if r % 2 == 0 else Fr(0)
def P(k, v):
    if abs(v) > k or (k + v) % 2: return Fr(0)
    return Fr(comb(k, (k + v) // 2), 2 ** k)
def term3(pat):
    """the term of Proposition 3 (third text) for the class sizes pat at the first level where B splits"""
    if len(pat) == 1: return Fr(0)
    if len(pat) == 2:
        r0, r1 = pat
        return c(r0) * E3[r1] + c(r1) * E3[r0] + E3[r0] * E3[r1]
    g = sum(P(pat[0], v) * P(pat[1], v) * P(pat[2], v) for v in range(-9, 10) if v != 0)
    a = Fr(1); b = Fr(1)
    for r in pat: a *= c(r) + E3[r]; b *= c(r)
    return g + a - b
def lam(sizes, R):
    k = sum(1 for r in sizes if r == 1); assert k >= 1
    phi = Fr(1, 2 ** (k - 1))
    for r in sizes:
        if r >= 2: phi *= BETA[r + 1]
    return phi * (Fr(1) if R == 0 else (Fr(0) if R == 1 else Fr(1, 2)))
def facs(d):
    out = {}; p = 3
    while d > 1:
        while d % p == 0: out[p] = out.get(p, 0) + 1; d //= p
        p += 2
    return out
_info = {}
def info(n):
    if n not in _info:
        _info[n] = [(d, redmat(d), facs(d)) for d in divisors(n)]
    return _info[n]
def split3(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = Counter(b % 3 ** j for b in B)
        if len(cl) > 1: return tuple(sorted(cl.values(), reverse=True)), j
        j += 1
    return (len(B),), 0
def live_levels(B, n, q):
    """list of (i, [full groups]) ; a full group is the list of its q subclasses (lists of indices)"""
    out = []; i = 1
    while n % q ** i == 0:
        groups = {}
        for k, b in enumerate(B): groups.setdefault(b % q ** (i - 1), {}).setdefault(b % q ** i, []).append(k)
        full = [list(g.values()) for g in groups.values() if len(g) == q]
        if full: out.append((i, full))
        i += 1
    return out

stats = Counter(); fails = []; best = {}; kinds = Counter()
def fail(kind, B, n, extra=''):
    stats['FAIL ' + kind] += 1
    if len(fails) < 20: fails.append((kind, list(B), n, extra))
def analyse(B, n):
    B = list(B); Bm = np.array(B)
    bad = {}; fz = {}
    for d, R, f in info(n):
        bad[d] = ~np.any(A9 @ R[Bm % d], axis=1); fz[d] = f
    allbad = np.zeros(512, dtype=bool)
    for d in bad: allbad |= bad[d]
    nbad = int(allbad.sum())
    X = np.zeros(512, dtype=bool)
    for d in bad:
        if d > 1 and set(fz[d]) == {3}: X |= bad[d]
    if bad[1].any(): fail('bad at 1 with odd m', B, n)
    pat, j0 = split3(B, n)
    nX = int(X.sum()); t3 = term3(pat)
    stats['multisets'] += 1
    if nX > t3 * 512: fail('P(X) above its term', B, n, (pat, nX))
    if pat == (7, 1, 1) and nX != 70: fail('(7,1,1) not 70', B, n, nX)
    if pat != (7, 1, 1) and nX > 64: fail('X above 32/256', B, n, (pat, nX))
    best[('X', pat)] = max(best.get(('X', pat), 0), nX)
    cover = X.copy(); struct = {}; tot_bound = t3
    for q in (5, 7):
        lv = live_levels(B, n, q)
        if len(lv) > 2 or (q == 7 and len(lv) > 1): fail('too many live levels', B, n, q)
        Ls = []
        for (i, full) in lv:
            L = np.zeros(512, dtype=bool)
            for d in bad:
                f = fz[d]
                if f and max(f) == q and f[q] == i: L |= bad[d]
            if len(full) != 1: fail('two full groups', B, n, q)
            G = full[0]; sizes = tuple(sorted((len(s) for s in G), reverse=True)); R = 9 - sum(sizes)
            nL = int(L.sum()); bound = lam(sizes, R)
            stats['live levels of %d' % q] += 1
            if nL: stats['live levels of %d with nonempty L' % q] += 1
            if nL > bound * 512: fail('L above lambda', B, n, (q, i, sizes, R, nL))
            key = ('L%d' % q, sizes, R); best[key] = max(best.get(key, 0), nL)
            Ls.append((i, L, G, sizes, R, nL)); cover |= L
        if len(Ls) == 2:
            stats['two live levels of %d' % q] += 1
            if Ls[1][5] > 0: fail('deeper level nonempty (Remark 6.1)', B, n, q)
        if Ls:
            i, L, G, sizes, R, nL = Ls[0]; struct[q] = (sizes, R, i, nL)
            if q == 5 and sizes == (5, 1, 1, 1, 1) and R == 0:
                T = [s for s in G if len(s) == 5][0]; S = [s[0] for s in G if len(s) == 1]
                sgT = A9[:, T]; sgS = A9[:, S]
                v = sgS[:, 0]
                same = np.all(sgS == v[:, None], axis=1)
                main = same & (sgT.sum(1) == v)
                extra = same & np.all(sgT == -v[:, None], axis=1)
                if (L & ~(main | extra)).any(): fail('L5 outside main+extra', B, n)
                # bad at 5^i is exactly main
                if not np.array_equal(bad[5 ** i], main): fail('bad at 5^i is not main', B, n)
                ne = int((L & extra).sum())
                if ne:
                    stats['(5,1,1,1,1): extra part nonempty'] += 1; kinds[('extra', pat)] += 1
                    if pat not in ((5, 2, 2), (6, 3)): fail('extra part with wrong 3-pattern', B, n, pat)
                    if ne != 2: fail('extra part not 2 signings', B, n, ne)
                else: stats['(5,1,1,1,1): extra part empty'] += 1
                if pat == (7, 1, 1) and nL != 20: fail('(7,1,1)+(5,1,1,1,1): L5 not 20', B, n, nL)
            if q == 7 and sizes == (3, 1, 1, 1, 1, 1, 1) and R == 0:
                T = [s for s in G if len(s) == 3][0]; S = [s[0] for s in G if len(s) == 1]
                sgT = A9[:, T]; sgS = A9[:, S]; v = sgS[:, 0]
                main = np.all(sgS == v[:, None], axis=1) & (sgT.sum(1) == v)
                if not np.array_equal(L, main): fail('L7 is not main', B, n)
                if not np.array_equal(bad[7 ** i], main): fail('bad at 7^i is not main', B, n)
    if not np.array_equal(cover, allbad): fail('Lemma P: bad not covered / cover not bad', B, n)
    if nbad > 96: fail('MORE THAN 96 BAD', B, n, nbad)
    eqcond = (pat == (7, 1, 1) and struct.get(5, (0, 0))[:2] == ((5, 1, 1, 1, 1), 0)
              and struct.get(7, (0, 0))[:2] == ((3, 1, 1, 1, 1, 1, 1), 0))
    if eqcond: stats['configurations (i),(ii),(iii)'] += 1
    if (nbad == 96) != eqcond: fail('equality characterisation', B, n, (nbad, pat, struct))
    if nbad == 96: stats['with exactly 96 bad'] += 1
    if nbad > best.get('bad', 0): best['bad'] = nbad
    kinds[(pat, struct.get(5, (None,))[0:2], struct.get(7, (None,))[0:2])] = max(kinds[(pat, struct.get(5, (None,))[0:2], struct.get(7, (None,))[0:2])], nbad)
    return nbad

def crt_maker(n):
    f = facs(n); mods = [p ** a for p, a in f.items()]
    coef = [(n // q) * pow(n // q, -1, q) for q in mods]
    return f, mods, coef
def tree_res(p, a, m, rng):
    res = [0] * m
    def rec(idxs, level):
        if level == a or not idxs: return
        k = len(idxs)
        if k == 1 or rng.random() < 0.25:
            parts = [idxs]; digs = [rng.randrange(p)]
        else:
            nparts = rng.randint(2, min(p, k))
            if rng.random() < 0.5: nparts = min(p, k)
            rng.shuffle(idxs)
            parts = [[idxs[t]] for t in range(nparts)]
            heavy = rng.random() < 0.6
            for t in range(nparts, k):
                parts[0 if heavy and rng.random() < 0.8 else rng.randrange(nparts)].append(idxs[t])
            digs = rng.sample(range(p), nparts)
        for part, dg in zip(parts, digs):
            for i in part: res[i] += dg * p ** level
            rec(part, level + 1)
    rec(list(range(m)), 0)
    return res
def gen_struct(n, rng):
    f, mods, coef = crt_maker(n); B = [0] * 9
    for (p, a), cf in zip(f.items(), coef):
        r = tree_res(p, a, 9, rng) if rng.random() < 0.9 else [rng.randrange(p ** a) for _ in range(9)]
        for k in range(9): B[k] = (B[k] + cf * r[k]) % n
    return B
def pat_res(p, a, sizes, perm, rng, level=None):
    """residues mod p^a: all in one class mod p^(lv-1), subclasses of the given sizes at level lv, random above"""
    lv = rng.randint(1, a) if level is None else level
    base = rng.randrange(p ** (lv - 1)); digs = rng.sample(range(p), len(sizes)); res = [0] * 9; k = 0
    for sz, dg in zip(sizes, digs):
        sub = tree_res(p, a - lv, sz, rng) if a > lv else [0] * sz
        for t in range(sz):
            res[perm[k]] = base + dg * p ** (lv - 1) + p ** lv * sub[t]; k += 1
    return res
def gen_eq(n, rng):
    f, mods, coef = crt_maker(n); B = [0] * 9
    pats = {3: (7, 1, 1), 5: (5, 1, 1, 1, 1), 7: (3, 1, 1, 1, 1, 1, 1)}
    for (p, a), cf in zip(f.items(), coef):
        perm = list(range(9)); rng.shuffle(perm)
        r = pat_res(p, a, pats[p], perm, rng)
        for k in range(9): B[k] = (B[k] + cf * r[k]) % n
    return B
def gen_crit(n, rng):
    """(5,1,1,1,1) at 5 with the six elements T+b0 laid out (2,2,2) or (1,1,1)+(1,1,1) on the 3-tree, the four
    single elements congruent there: the 'extra' part of L_5 should be nonempty; also near misses"""
    f, mods, coef = crt_maker(n); B = [0] * 9; a3 = f[3]
    j = rng.randint(1, a3); r0 = rng.randrange(3 ** j); u = rng.choice((1, 2)); h = 3 ** (j - 1)
    r3 = [0] * 9
    for k in (5, 6, 7, 8): r3[k] = r0
    if j >= 2 and rng.random() < 0.5:
        cc = rng.randrange(3 ** j)
        while (cc - r0) % h == 0: cc = rng.randrange(3 ** j)
        r3[0], r3[1], r3[2], r3[3], r3[4] = r0 + h, r0 + 2 * h, cc, cc + h, cc + 2 * h
    else:
        r3[0], r3[1], r3[2], r3[3], r3[4] = r0, r0 + u * h, r0 + u * h, r0 + 2 * u * h, r0 + 2 * u * h
    if rng.random() < 0.3:                      # near miss: disturb one element
        r3[rng.randrange(9)] = rng.randrange(3 ** j)
    r3 = [(x + 3 ** j * rng.randrange(3 ** (a3 - j))) % 3 ** a3 for x in r3]
    for (p, a), cf in zip(f.items(), coef):
        if p == 3: r = r3
        elif p == 5: r = pat_res(5, a, (5, 1, 1, 1, 1), list(range(9)), rng)
        else:
            perm = list(range(9)); rng.shuffle(perm)
            r = pat_res(p, a, (3, 1, 1, 1, 1, 1, 1), perm, rng) if rng.random() < 0.5 else tree_res(p, a, 9, rng)
        for k in range(9): B[k] = (B[k] + cf * r[k]) % n
    return B

def report(tag):
    print('==', tag)
    for k in sorted(stats): print('  %-50s %d' % (k, stats[k]))
    print('  largest number of bad signings (of 512) met:', best.get('bad'))
    for k in sorted((k for k in best if k != 'bad'), key=str):
        if k[0] == 'X': print('  X, 3-split %-12s largest met %3d  bound %s' % (k[1], best[k], term3(k[1]) * 512))
        else: print('  %s sizes %-24s R=%d largest met %3d  bound %s' % (k[0], k[1], k[2], best[k], lam(k[1], k[2]) * 512))
    print('  FAILURES:', len(fails), fails[:5]); sys.stdout.flush()

def six_check(Bs, n, A6, st):
    Bm = np.array(Bs); S = A6.sum(1); X = np.zeros(64, dtype=bool); d = 3
    while n % d == 0:
        X |= ~np.any(A6 @ redmat(d)[Bm % d], axis=1); d *= 3
    X &= (S != 0)
    st['six-element multisets'] += 1
    if X.any():
        st['six-element multisets with X nonempty'] += 1
        if not np.all(np.abs(S[X]) == 6): st['FAIL six: X not all signs equal'] += 1; fails.append(('six', list(Bs), n))

if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'ex':
        n = int(sys.argv[2]); lim = float(sys.argv[3]) if len(sys.argv) > 3 else 780; done = True
        lo = int(sys.argv[4]) if len(sys.argv) > 4 else 0; hi = int(sys.argv[5]) if len(sys.argv) > 5 else n - 1
        for first in range(lo, hi + 1):
            for rest in itertools.combinations_with_replacement(range(first, n), 7):
                analyse((0, first) + rest, n)
                if stats['multisets'] % 4096 == 0 and time.time() - t0 > lim: done = False; break
            if not done: break
        report('all multisets of nine elements containing 0 on Z_%d, second smallest element from %d to %d: %s' % (n, lo, hi, 'COMPLETE' if done else 'STOPPED BY THE CLOCK'))
    elif mode in ('rand', 'crit', 'eq', 'unif'):
        seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed)
        mods = {'rand': [15, 21, 35, 45, 63, 75, 105, 105, 105, 147, 175, 225, 315, 315, 525, 735, 945, 1575],
                'unif': [15, 21, 35, 45, 63, 75, 105],
                'crit': [15, 45, 135, 105, 315, 945, 225, 525, 1575],
                'eq': [105, 315, 525, 735, 945, 1575, 2205]}[mode]
        per = Counter()
        while time.time() - t0 < lim:
            for n in mods:
                for _ in range(20):
                    if mode == 'rand': B = gen_struct(n, rng)
                    elif mode == 'unif': B = [rng.randrange(n) for _ in range(9)]
                    elif mode == 'crit': B = gen_crit(n, rng)
                    else: B = gen_eq(n, rng)
                    nb = analyse(B, n); per[n] += 1
        report('%s seed %d: multisets by modulus %s' % (mode, seed, dict(sorted(per.items()))))
        if mode in ('rand', 'crit'):
            print('  structures (3-split, (sizes,R) at 5, (sizes,R) at 7) with the largest bad count met; those above 80:')
            for k, v in sorted(kinds.items(), key=lambda kv: -kv[1] if isinstance(kv[1], int) else 0)[:25]:
                print('   ', k, v)
        # cross-check against eng.values on a few
        rng2 = random.Random(seed + 1); ok = 0
        for _ in range(60):
            n = rng2.choice(mods[:6]); B = gen_struct(n, rng2) if mode != 'eq' else gen_eq(n, rng2)
            cnt, r = values(B, n)
            if cnt.get(0, 0) == analyse(B, n): ok += 1
        print('  cross-check with eng.values (bad count equal): %d of 60' % ok)
    elif mode == 'six':
        n = int(sys.argv[2]); A6 = signs(6)
        for rest in itertools.combinations_with_replacement(range(n), 5): six_check((0,) + rest, n, A6, stats)
        report('six elements, all multisets containing 0 on Z_%d' % n)
    elif mode == 'sixr':
        seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); A6 = signs(6)
        while time.time() - t0 < lim:
            for n in (27, 81, 243):
                a = {27: 3, 81: 4, 243: 5}[n]
                B = tree_res(3, a, 9, rng)[:6] if rng.random() < 0.3 else None
                if B is None:
                    # six elements as a tree of their own
                    full = tree_res(3, a, 9, rng); B = rng.sample(full, 6)
                six_check(B, n, A6, stats)
        report('six elements, tree-shaped random multisets on Z_27, Z_81, Z_243 (seed %d)' % seed)
    print('seconds: %.0f' % (time.time() - t0))
