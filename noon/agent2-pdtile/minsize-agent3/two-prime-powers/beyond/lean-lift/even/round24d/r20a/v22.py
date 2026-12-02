"""R20a: Lemma V22 against exact counts.  A multiset A of twenty-two elements in one class modulo 5^(i-1) whose classes
modulo 5^i have the sizes (5,5,4,4,4), (6,5,4,4,3) or (6,6,4,3,3) (a modulus prime to 3: N' needs no 3).
ASSERTED for each: the signings of N'(A) outside A(A) number at most 610, 60, 72; each of them has one sum u on the two
classes of odd size and one sum v on the three of even size with (u, v) = +-(3, -4) or +-(5, -2), or (first list only)
one sign on the ten elements of the two classes of five and the sum 0 on each class of four; |N'(A)| <= 1124.
usage: v22.py seconds seed"""
import sys, time, random
import numpy as np
import rlib
from rlib import divisors

LISTS = {(5, 5, 4, 4, 4): 610, (6, 5, 4, 4, 3): 60, (6, 6, 4, 3, 3): 72}

def crt(rs, ms):
    x, M = 0, 1
    for r, m in zip(rs, ms):
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t; M *= m
    return x

def analyse(A, n, cls):
    """cls: the class modulo 5^i of each element (labels 0..4)"""
    sizes = tuple(sorted((cls.count(t) for t in range(5)), reverse=True))
    bound = LISTS[sizes]
    es = divisors(n)
    N = 1 << 22
    sets = rlib.bad_sets(A, n)
    F0 = np.zeros(N, dtype=bool); F0[sets[1]] = True
    Np = np.zeros(N, dtype=bool); AA = np.zeros(N, dtype=bool)
    for e in es:
        if e > 1:
            Np[sets[e]] = True
            if e % 5: AA[sets[e]] = True
    Np &= ~F0; AA &= ~F0
    L = np.flatnonzero(Np & ~AA)
    nNp = int(Np.sum()); nAA = int(AA.sum())
    assert nAA <= 514, 'N22 Lemma A22'
    assert len(L) <= bound, ('Lemma V22: the number', sizes, len(L))
    assert nNp <= 1124
    kinds = {'ki': 0, 'kk': 0}
    # Exc(A): the signings of N'(A) with two minimal divisors (every divisor of the modulus is prime to 3 here)
    idx = np.flatnonzero(Np)
    Dm = np.zeros((len(idx), len(es)), dtype=bool)
    for k, e in enumerate(es):
        if e > 1:
            bb = np.zeros(N, dtype=bool); bb[sets[e]] = True
            Dm[:, k] = bb[idx]
    mn = Dm.copy()
    for k, e in enumerate(es):
        for k2, e2 in enumerate(es):
            if e2 > 1 and e2 != e and e % e2 == 0:
                mn[:, k] &= ~Dm[:, k2]
    exc = idx[mn.sum(axis=1) >= 2]
    assert len(exc) <= bound and nNp + len(exc) <= 514 + 2 * bound, ('Lemma V22 (e): Exc', sizes, len(exc), nNp)
    LL = np.union1d(L, exc)
    kinds['exc'] = len(exc); kinds['excA'] = int(AA[exc].sum())
    L_keep = L
    L = LL
    if len(L):
        sums = np.stack([rlib.sigma_bits(L, [k for k in range(22) if cls[k] == t]) for t in range(5)], axis=1)
        sz = [cls.count(t) for t in range(5)]
        odd = [t for t in range(5) if sz[t] % 2]; even = [t for t in range(5) if sz[t] % 2 == 0]
        for row in sums:
            u = set(int(row[t]) for t in odd); w = set(int(row[t]) for t in even)
            if len(u) == 1 and len(w) == 1 and (list(u)[0], list(w)[0]) in ((3, -4), (-3, 4), (5, -2), (-5, 2)):
                kinds['ki'] += 1
            else:
                assert sizes == (5, 5, 4, 4, 4) and u in ({5}, {-5}) and w == {0}, ('Lemma V22: the shape', sizes, row)
                kinds['kk'] += 1
    return sizes, nNp, nAA, len(L_keep), kinds

def build(rnd):
    sizes = rnd.choice(list(LISTS))
    n = rnd.choice([35, 175, 175, 385, 1925, 455, 2275])
    f = rlib.factor(n)
    cls = []
    for t, s in enumerate(rnd.sample(sizes, 5)): cls += [t] * s
    m5 = 5 ** f[5]
    mode7 = rnd.randrange(4)
    res = []
    # residues modulo 7: either the pattern that makes the group flat at 7, or a small pool
    odd = [t for t in range(5) if cls.count(t) % 2]
    perm7 = rnd.sample(range(7), 7)
    r7 = [None] * 22
    if mode7 == 0 and sizes == (5, 5, 4, 4, 4):
        # both classes of five on the same five residues; each class of four on the two others and twice on one of the five
        for t in range(5):
            idx = [k for k in range(22) if cls[k] == t]
            if t in odd:
                for k, r in zip(idx, perm7[:5]): r7[k] = r
            else:
                a = rnd.choice(perm7[:5])
                for k, r in zip(idx, [perm7[5], perm7[6], a, a]): r7[k] = r
    elif mode7 == 1:
        # classes of odd size: sum u = 3 on ... : odd classes on few residues, even classes on the others
        pool_o = perm7[:3]; pool_e = perm7[3:]
        for k in range(22):
            r7[k] = rnd.choice(pool_o if cls[k] in odd else pool_e)
        # a class of three on three residues and a class of four on the four others makes seven equal signs bad at 7
        for t in range(5):
            idx = [k for k in range(22) if cls[k] == t]
            if len(idx) == 3:
                for k, r in zip(idx, pool_o): r7[k] = r
            if len(idx) == 4:
                for k, r in zip(idx, pool_e): r7[k] = r
    elif mode7 == 2:
        # the kind k = i with the sums (3t, -4t): a class of three on a, b, c; a class of four on the four other residues
        # d, e, f, g; a class of five on a, b, c, y, y; a class of six on d, e, f, g, y, y (the two y cancel)
        abc = perm7[:3]; defg = perm7[3:]
        for t in range(5):
            idx = [k for k in range(22) if cls[k] == t]
            y = rnd.randrange(7)
            pat = {3: abc, 4: defg, 5: abc + [y, y], 6: defg + [y, y]}[len(idx)]
            for k, r in zip(idx, pat): r7[k] = r
    else:
        pool = rnd.sample(range(7), rnd.choice([2, 3, 7]))
        r7 = [rnd.choice(pool) for _ in range(22)]
    # residues modulo 25 inside the classes modulo 5: the classes of five as five classes modulo 25, the others in pairs
    hi = [0] * 22
    if f[5] == 2:
        for t in range(5):
            idx = [k for k in range(22) if cls[k] == t]
            if len(idx) == 5 and rnd.random() < 0.8:
                for k, h in zip(idx, rnd.sample(range(5), 5)): hi[k] = h
            else:
                hs = [rnd.randrange(5) for _ in range((len(idx) + 1) // 2)]
                for j, k in enumerate(idx): hi[k] = hs[j // 2] if rnd.random() < 0.9 else rnd.randrange(5)
    A = []
    others = [p for p in f if p not in (5, 7)]
    pools = {p: rnd.sample(range(p), rnd.choice([1, 2, 3])) for p in others}
    for k in range(22):
        rs = [cls[k] + 5 * hi[k] if f[5] == 2 else cls[k], r7[k]] + [rnd.choice(pools[p]) for p in others]
        A.append(crt(rs, [m5, 7] + others))
    return A, n, cls

def build_exc17(rnd):
    """(5,5,4,4,4) on Z_2975 = Z_(25*7*17) with a signing in Exc(A): one sign v on the ten elements of the two classes of
    five and on two elements of each class of four, -v on the six others; bad at 25 (the kind k > i: the classes of five
    are five classes modulo 25, each class of four is two classes modulo 25 with opposite signs) and at 7*17 (the kind 17:
    the six in one class modulo 17 and in six classes modulo 7, the sixteen in one class modulo 7 and sixteen modulo 17)"""
    n = 2975
    order = rnd.sample(range(5), 5)
    cls = []; plus = []; hi = []
    for t, c in enumerate(order):
        if t < 2:
            hs = rnd.sample(range(5), 5)
            for h in hs:
                cls.append(c); plus.append(True); hi.append(h)
        else:
            h1, h2 = rnd.sample(range(5), 2)
            for h, pl in ((h1, True), (h1, False), (h2, True), (h2, False)):
                cls.append(c); plus.append(pl); hi.append(h)
    r17m = rnd.randrange(17); r17p = [x for x in range(17) if x != r17m]; rnd.shuffle(r17p)
    r7p = rnd.randrange(7); r7m = [x for x in range(7) if x != r7p]; rnd.shuffle(r7m)
    A = []; ip = 0; im = 0
    for k in range(22):
        if plus[k]:
            r17, r7 = r17p[ip], r7p; ip += 1
        else:
            r17, r7 = r17m, r7m[im]; im += 1
        A.append(crt([cls[k] + 5 * hi[k], r7, r17], [25, 7, 17]))
    if rnd.random() < 0.5:          # spoil it a little: one element moved at 17 (then Exc may be empty)
        A[rnd.randrange(22)] += 175 * rnd.randrange(17); A = [x % n for x in A]
    return A, n, cls

if __name__ == '__main__':
    limit = float(sys.argv[1]); rnd = random.Random(int(sys.argv[2]))
    t0 = time.time(); cnt = {}; best = {}; kinds = {'ki': 0, 'kk': 0}; withL = 0; k = 0; bestE = {}; bestNE = 0; withE = 0; excInA = 0
    while time.time() - t0 < limit:
        A, n, cls = build_exc17(rnd) if rnd.random() < 0.12 else build(rnd)
        sizes, nNp, nAA, nL, kd = analyse(A, n, cls)
        k += 1; cnt[sizes] = cnt.get(sizes, 0) + 1; best[sizes] = max(best.get(sizes, 0), nL)
        best['N'] = max(best.get('N', 0), nNp)
        for key in ('ki', 'kk'): kinds[key] += (1 if kd[key] else 0)
        bestE[sizes] = max(bestE.get(sizes, 0), kd['exc']); bestNE = max(bestNE, nNp + kd['exc']); withE += 1 if kd['exc'] else 0; excInA = max(excInA, kd['excA'])
        withL += 1 if nL else 0
    print('RESULT: %d multisets of twenty-two elements counted exactly, every assertion held; by list: %s; the largest number of signings of N\' outside A(A) by list: %s; the largest |N\'(A)|: %d; multisets with such signings: %d (with the kind k = i: %d, with the kind k > i: %d); Exc(A) not empty on %d multisets, the largest |Exc(A)| by list: %s, the largest |N\'(A)| + |Exc(A)|: %d, the most signings of Exc(A) inside A(A) on one multiset: %d' % (
        k, cnt, {s: best.get(s, 0) for s in LISTS}, best.get('N', 0), withL, kinds['ki'], kinds['kk'], withE, {s: bestE.get(s, 0) for s in LISTS}, bestNE, excInA))
