# Role R: exact counts (every signing, every divisor of the modulus) against the rules.
# usage: count_r.py FAMILY SEED NCASES [MMIN MMAX]    FAMILY in: planted, plantedD, random, big
# Exactness: "bad at d" is tested in Z[x]/(Phi_d) with integer vectors packed in base K (no carries can occur).
import sys, random
import numpy as np
from math import comb
from rules_r import *

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]

_phi = {}
def cyclo(d):
    if d in _phi: return _phi[d]
    num = [-1] + [0] * (d - 1) + [1]
    for k in divisors(d):
        if k < d:
            den = cyclo(k); q = [0] * (len(num) - len(den) + 1); r = num[:]
            for i in range(len(q) - 1, -1, -1):
                c = r[i + len(den) - 1]; q[i] = c
                if c:
                    for j, dj in enumerate(den): r[i + j] -= c * dj
            assert not any(r)
            num = q
    _phi[d] = num
    return num

_red = {}
def red(d):
    if d in _red: return _red[d]
    P = cyclo(d); ph = len(P) - 1; vecs = []; v = [1] + [0] * (ph - 1)
    for r in range(d):
        vecs.append(v[:]); top = v[-1]; v = [0] + v[:-1]
        if top:
            for j in range(ph): v[j] -= top * P[j]
    _red[d] = vecs
    return vecs

def bad_at(elems, d):
    # boolean array over the 2^k signings (bit t set = sign -1 on element t): the signed sum vanishes at the roots of order d
    k = len(elems); vecs = [red(d)[b % d] for b in elems]; ph = len(vecs[0])
    mx = max(1, max(abs(c) for v in vecs for c in v)); K = 2 * k * mx + 1; L = 1
    while K ** (L + 1) < 2 ** 61: L += 1
    res = None
    for start in range(0, ph, L):
        hs = [sum(v[start + i] * K ** i for i in range(min(L, ph - start))) for v in vecs]
        if all(h == 0 for h in hs): continue
        S = np.zeros(1, dtype=np.int64)
        for h in hs: S = np.concatenate((S + h, S - h))
        zz = (S == 0)
        res = zz if res is None else (res & zz)
    assert res is not None
    return res

def sum_array(k, members):
    S = np.zeros(1, dtype=np.int16)
    for t in range(k):
        w = 1 if t in members else 0
        S = np.concatenate((S + w, S - w))
    return S

def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def epart(d):
    while d % 3 == 0: d //= 3
    return d

ACC = {}; VIOL = []
def rec(name, count, bound, tag):
    a = ACC.setdefault(name, [0, 0, (0, 1, None), 0])
    a[0] += 1
    if count > 0: a[1] += 1
    if count > bound:
        a[3] += 1; VIOL.append((name, count, bound, tag))
    if bound > 0 and count * a[2][1] > a[2][0] * bound: a[2] = (count, bound, tag)
def chk(name, ok, tag):
    a = ACC.setdefault(name, [0, 0, (0, 1, None), 0])
    a[0] += 1; a[1] += 1
    if not ok:
        a[3] += 1; VIOL.append((name, 'false', '', tag))

KINDS = {}

def run_case(n, elems, tag):
    m = len(elems); v3n = v3(n); j0 = None
    for j in range(1, v3n + 1):
        if len(set(b % 3 ** j for b in elems)) > 1: j0 = j; break
    if j0 is None: classes = [sorted(elems)]
    else:
        rs = sorted(set(b % 3 ** j0 for b in elems))
        classes = sorted([[b for b in elems if b % 3 ** j0 == r] for r in rs], key=len, reverse=True)
    elems = [b for c in classes for b in c]; sizes = tuple(len(c) for c in classes)
    tag = (n, tuple(elems), sizes, tag)
    KINDS[(m % 2, len(sizes), tuple(s % 2 for s in sizes), min(sizes) == 1)] = KINDS.get((m % 2, len(sizes), tuple(s % 2 for s in sizes), min(sizes) == 1), 0) + 1
    divs = divisors(n); bad = {d: bad_at(elems, d) for d in divs}
    full = 1 << m; idx = np.arange(full, dtype=np.int64)
    F0 = bad[1]; N = np.zeros(full, dtype=bool); Bad = np.zeros(full, dtype=bool)
    II = np.zeros(full, dtype=bool); III = np.zeros(full, dtype=bool)
    for d in divs:
        Bad |= bad[d]; v = v3(d)
        if v == 0: N |= bad[d]
        elif j0 is None or v < j0: chk('(T<) bad at d iff bad at its part prime to 3', np.array_equal(bad[d], bad[epart(d)]), tag)
        elif v == j0: II |= bad[d]
        else: III |= bad[d]
    chk('Lemma T: Bad = N + II + III', np.array_equal(Bad, N | II | III), tag)
    tot = sum_array(m, set(range(m)))
    chk('F0 = sum 0', np.array_equal(F0, tot == 0), tag)
    if m % 2:
        nos = int((Bad & (np.abs(tot) != 3)).sum()); nbad = int(Bad.sum())
        rec('N(B) against NU(m) (odd m; the table number)', int(N.sum()), NUt(m), tag)
    if j0 is None:
        if m % 2: rec('os: row (m)', nos, NUt(m), tag)
        return
    offs = [0]
    for s in sizes: offs.append(offs[-1] + s)
    part = [(idx >> offs[t]) & ((1 << sizes[t]) - 1) for t in range(len(sizes))]
    sig = [sum_array(m, set(range(offs[t], offs[t + 1]))) for t in range(len(sizes))]
    # (T>): bad at d with v3(d) > j0 iff every part is bad at d; own numbers of bad signings of the classes
    cb = []
    for t, c in enumerate(classes):
        bc = {d: bad_at(c, d) for d in divs}; allb = np.zeros(1 << len(c), dtype=bool)
        for d in divs: allb |= bc[d]
        cb.append((bc, int(allb.sum())))
    for d in divs:
        if v3(d) > j0:
            a = np.ones(full, dtype=bool)
            for t in range(len(classes)): a &= cb[t][0][d][part[t]]
            chk('(T>) bad at d iff every part is bad at d', np.array_equal(a, bad[d]), tag)
    nIII = int(III.sum()); prod_own = 1; prod_tab = 1
    for t in range(len(classes)): prod_own *= cb[t][1]; prod_tab *= B[sizes[t]]
    rec('III against the product of the classes\' own numbers of bad signings', nIII, prod_own, tag)
    rec('III against the product of the b(c_t)', nIII, prod_tab, tag)
    for t in range(len(classes)): rec('bad signings of a class against b(r)', cb[t][1], B[sizes[t]], tag)
    if len(sizes) == 2:
        chk('two classes: II inside N(B)', not (II & ~N).any(), tag)
        chk('two classes: bad at 3^j0 iff both class sums are 0', np.array_equal(bad[3 ** j0], (sig[0] == 0) & (sig[1] == 0)), tag)
        if sizes[1] == 1: chk('(m-1,1): II and III empty', not II.any() and not III.any(), tag)
        if m % 2:
            if sizes[1] == 1: rec('os: row (m-1,1)', nos, NUt(m), tag); rec('row (odd m)', nbad, NUt(m), tag)
            else:
                rec('os: two classes', nos, NUt(m) + prod_tab, tag); rec('row (odd m)', nbad, NUt(m) + prod_tab, tag)
                a, c = sizes
                ev = a if a % 2 == 0 else c
                if ev in (2, 4):
                    od = 0 if a % 2 else 1
                    oso = int((cb[od][0][1] | True).sum()) if False else None
                    # own number of bad signings of the odd class with a sum other than +-3
                    allb = np.zeros(1 << sizes[od], dtype=bool)
                    for d in divs: allb |= cb[od][0][d]
                    so = sum_array(sizes[od], set(range(sizes[od])))
                    oso = int((allb & (np.abs(so) != 3)).sum())
                    rec('os remark: (a,c), c in {2,4}: III with a sum other than +-3 against (bad of c) x (own os of a)',
                        int((III & (np.abs(tot) != 3)).sum()), cb[1 - od][1] * oso, tag)
        return
    x, y, z = sizes
    E = (sig[0] == sig[1]) & (sig[1] == sig[2])
    chk('three classes: bad at 3^j0 iff the three class sums are equal', np.array_equal(bad[3 ** j0], E), tag)
    # pairs
    pr = {}
    for (s, t) in ((0, 1), (0, 2), (1, 2)):
        ce = classes[s] + classes[t]; k = len(ce); Np = np.zeros(1 << k, dtype=bool)
        for d in divs:
            if d % 3: Np |= bad_at(ce, d)
        sp = sum_array(k, set(range(k))); Npp = Np & (sp != 0)
        tau = part[s] | ((~part[t] & ((1 << sizes[t]) - 1)) << sizes[s])
        chk('(G)(i): for every signing of II the pair signing lies in N of the two classes', bool(Np[tau[II]].all()), tag)
        neq = sig[s] != sig[t]
        chk('pair with different sums: the pair signing lies in N\' of the two classes', bool(Npp[tau[II & neq]].all()), tag)
        pr[(s, t)] = (int(Np.sum()), int(Npp.sum()))
    r = [x + y, x + z, y + z]
    nu_o = [pr[(0, 1)][0], pr[(0, 2)][0], pr[(1, 2)][0]]; p_o = [pr[(0, 1)][1], pr[(0, 2)][1], pr[(1, 2)][1]]
    nu_t = [NUt(q) for q in r]; p_t = [NPt(q) for q in r]
    for q in range(3):
        rec('N of a pair of classes against NU(r) (table number)', nu_o[q], nu_t[q], tag)
        rec('N\' of a pair of classes against NP(r) (table number)', p_o[q], p_t[q], tag)
    eXY = sig[0] == sig[1]; eXZ = sig[0] == sig[2]; eYZ = sig[1] == sig[2]
    D = II & ~eXY & ~eXZ & ~eYZ; nD = int(D.sum())
    nII = int(II.sum())
    # Rule D, for every row of three classes
    for form, p in (('own', p_o), ('table', p_t)):
        rec(f'rule D ({form} numbers), all rows of three classes', nD, min(p[0] * 2 ** z, p[1] * 2 ** y, p[2] * 2 ** x), tag)
    same = (x % 2 == y % 2 == z % 2)
    if z == 1 or y == 1:
        chk('(R5): III empty', nIII == 0, tag)
        # the single class is index 2 (sizes sorted, largest first); pairs (0,2) and (1,2)
        rec('(R5) own numbers', nII, r5_bound(nu_o[1], nu_o[2]), tag)
        rec('(R5) table numbers', nII, r5_bound(nu_t[1], nu_t[2]), tag)
    if same:
        SX = II & eYZ & ~eXY; SY = II & eXZ & ~eXY; SZ = II & eXY & ~eXZ
        Sp = II & ~E & ~F0
        chk('E inside II', not (E & ~II).any(), tag)
        nE = int((E & ~F0).sum())
        chk('|E| is the sum over s of the products of binomials', nE == e_sum(sizes), tag)
        par = 'even' if x % 2 == 0 else 'odd'
        for form, p in (('own', p_o), ('table', p_t)):
            tX, tY, tZ, uX, uY, uZ, dl = sp_parts(p[0], p[1], p[2], x, y, z)
            rec(f'S_X against u_X ({form}), three {par} classes', int(SX.sum()), uX, tag)
            rec(f'S_Y against u_Y ({form}), three {par} classes', int(SY.sum()), uY, tag)
            rec(f'S_Z against u_Z ({form}), three {par} classes', int(SZ.sum()), uZ, tag)
            rec(f'S_X + D against t_X ({form}), three {par} classes', int((SX | D).sum()), tX, tag)
            rec(f'S_Y + D against t_Y ({form}), three {par} classes', int((SY | D).sum()), tY, tag)
            rec(f'S_Z + D against t_Z ({form}), three {par} classes', int((SZ | D).sum()), tZ, tag)
            rec(f'rule D ({form}), three {par} classes', nD, dl, tag)
            rec(f'S\' against (R4), (R4\') with rule D ({form}), three {par} classes', int(Sp.sum()), sp_bound(p[0], p[1], p[2], x, y, z), tag)
            rec(f'S\' against (R4), (R4\') without rule D ({form}), three {par} classes', int(Sp.sum()), sp_bound(p[0], p[1], p[2], x, y, z, False), tag)
        rec(f'S\' against the sum over the pairs of NP·2^(third) (the odd tables\' rule; table numbers), three {par} classes',
            int(Sp.sum()), p_t[0] * 2 ** z + p_t[1] * 2 ** y + p_t[2] * 2 ** x, tag)
        if m % 2:
            II_t, III_t, IIo_t, kind = odd_row(sizes)
            rec('row (odd m)', nbad, NUt(m) + II_t + III_t, tag)
            rec('os: three odd classes' + (', a class of one' if z == 1 else ''), nos, NUt(m) + IIo_t + III_t, tag)
            rec('II against the row\'s number for II (three odd)', nII, II_t, tag)
            if z == 1:
                rec('os, a class of one: II with a sum other than +-3 against (R5) without E (table)',
                    int((II & (np.abs(tot) != 3)).sum()), r5_bound(nu_t[1], nu_t[2]) - e_sum(sizes), tag)
    else:
        o = [t for t in range(3) if sizes[t] % 2 != sizes[(t + 1) % 3] % 2 and sizes[t] % 2 != sizes[(t + 2) % 3] % 2][0]
        p_, q_ = [t for t in range(3) if t != o]
        def pi(s, t): return {(0, 1): 0, (0, 2): 1, (1, 2): 2}[(min(s, t), max(s, t))]
        par = 'X even; Y, Z odd' if sizes[o] % 2 == 0 else 'X odd; Y, Z even'
        chk(f'mixed row ({par}): no signing of II is bad at 3^j0', not (II & bad[3 ** j0]).any(), tag)
        eq = sig[p_] == sig[q_]; IIe = int((II & eq).sum()); IIn = int((II & ~eq).sum())
        chk(f'mixed row: D is the set of II with unequal sums of Y, Z', nD == IIn, tag)
        xs, ys, zs = sizes[o], sizes[p_], sizes[q_]
        for form, nu, p in (('own', nu_o, p_o), ('table', nu_t, p_t)):
            nuXY, nuXZ, pYZ = nu[pi(o, p_)], nu[pi(o, q_)], p[pi(p_, q_)]
            v12, v3_ = r6_bound(nuXY, nuXZ, pYZ, xs, ys, zs)
            rec(f'(b): II_= ({form}), {par}', IIe, min(nuXY * M(zs), nuXZ * M(ys)), tag)
            rec(f'(c): II_≠ ({form}), {par}', IIn, pYZ * 2 ** xs, tag)
            if min(sizes) >= 2:
                rec(f'(R6) ({form}), {par}', nII, v12, tag)
                rec(f'(R6\'\') ({form}), {par}', nII, v3_, tag)
        if m % 2 and min(sizes) >= 2:
            II_t, III_t, IIo_t, kind = odd_row(sizes)
            rec('row (odd m)', nbad, NUt(m) + II_t + III_t, tag); rec('os: one odd, two even', nos, NUt(m) + IIo_t + III_t, tag)
        if m % 2 and min(sizes) == 1:
            II_t, III_t, IIo_t, kind = odd_row(sizes)
            rec('row (odd m)', nbad, NUt(m) + II_t + III_t, tag); rec('os: two even and a class of one', nos, NUt(m) + IIo_t + III_t, tag)

def crt(res, mods, n):
    for v in range(n):
        if all(v % mo == r for r, mo in zip(res, mods)): return v
    raise ValueError

def planted(rng, mrange):
    # a multiset with a planted signing of II (bad at 3^j0 * p) with prescribed differences of the class sums
    while True:
        p = rng.choice([5, 5, 5, 7]); m = rng.randint(*mrange)
        a = [rng.randint(-2, 2) for _ in range(p)]
        k = rng.choice([0, 1, -1, 2, -2, 2, -2, 3, -3, 4]); l = rng.choice([0, 1, -1, 2, -2, 2, -2, 3, -3, 4, -4])
        vec = [a, [t - k for t in a], [t - l for t in a]]
        base = [sum(abs(t) for t in v) for v in vec]
        if sum(base) > m: continue
        extra = m - sum(base)
        if extra % 2: continue
        pairs = [0, 0, 0]
        for _ in range(extra // 2): pairs[rng.randrange(3)] += 1
        sizes = [base[i] + 2 * pairs[i] for i in range(3)]
        if min(sizes) < 1: continue
        f = rng.choice([1, 1, 1, 3, 3, 5 if p == 5 else 7, 7 if p == 5 else 5])
        n = 3 * p * f; lift3 = rng.random() < 0.5; elems = []
        for t in range(3):
            resid = []
            for rr in range(p): resid += [rr] * abs(vec[t][rr])
            for _ in range(pairs[t]):
                rr = rng.randrange(p); resid += [rr, rr]
            for rr in resid:
                if f == 3:
                    t9 = (t + 3 * rng.randrange(3)) if lift3 else (t + 3 * (t % 2))
                    elems.append(crt([t9, rr], [9, p], n))
                elif f == p:
                    rp = rr + p * (rng.randrange(p) if lift3 else 0)
                    elems.append(crt([t, rp], [3, p * p], n))
                elif f == 1: elems.append(crt([t, rr], [3, p], n))
                else:
                    o = rng.randrange(f) if rng.random() < 0.3 else 0
                    elems.append(crt([t, rr, o], [3, p, f], n))
        return n, elems

def plantedD(rng, mrange):
    # three classes with signed residue counts a, a - k, a - l modulo 5, k, l, k - l all different from 0
    while True:
        m = rng.randint(*mrange)
        a = [rng.choice([0, 0, 0, 1, -1, 2]) for _ in range(5)]
        k, l = rng.choice([(2, -2), (-2, 2), (2, 4), (4, 2), (-2, -4), (1, -1), (1, 2), (2, 1), (1, 3), (3, 1), (-1, 2)])
        vec = [a, [t - k for t in a], [t - l for t in a]]; rng.shuffle(vec)
        base = [sum(abs(t) for t in v) for v in vec]
        if sum(base) > m or (m - sum(base)) % 2: continue
        pairs = [0, 0, 0]
        for _ in range((m - sum(base)) // 2): pairs[rng.randrange(3)] += 1
        if min(base[i] + 2 * pairs[i] for i in range(3)) < 1: continue
        f = rng.choice([1, 1, 3, 5]); n = 15 * f; elems = []
        for t in range(3):
            resid = []
            for rr in range(5): resid += [rr] * abs(vec[t][rr])
            for _ in range(pairs[t]):
                rr = rng.randrange(5); resid += [rr, rr]
            for rr in resid:
                if f == 3: elems.append(crt([t + 3 * rng.randrange(3), rr], [9, 5], n))
                elif f == 5: elems.append(crt([t, rr + 5 * rng.randrange(2)], [3, 25], n))
                else: elems.append(crt([t, rr], [3, 5], n))
        return n, elems

def randomcase(rng, mrange):
    n = rng.choice([9, 15, 15, 27, 45, 45, 75, 105, 135, 225, 315]); m = rng.randint(*mrange)
    sup = [rng.randrange(n) for _ in range(rng.randint(3, 9))]
    return n, [rng.choice(sup) for _ in range(m)]

def cls(n, spec):
    # spec: list of (class t mod 3, residue mod 5, how many); on Z_15 or Z_105 (third residue 0)
    out = []
    for t, rr, c in spec: out += [crt([t, rr], [3, 5], 15)] * c
    return out

BIG = [
 ('even (10,10,2): D with sums 10, 0, -10', 15, cls(15, [(0, r, 2) for r in range(5)] + [(1, r, 2) for r in range(5)] + [(2, 0, 2)])),
 ('even (12,8,2): D', 15, cls(15, [(0, 0, 3), (0, 1, 3), (0, 2, 2), (0, 3, 2), (0, 4, 2), (1, 0, 1), (1, 1, 1), (1, 2, 2), (1, 3, 2), (1, 4, 2), (2, 0, 1), (2, 1, 1)])),
 ('even (10,8,4): D', 15, cls(15, [(0, r, 2) for r in range(5)] + [(1, 0, 2), (1, 1, 2), (1, 2, 2), (1, 3, 2), (2, 4, 2), (2, 0, 2)])),
 ('even (8,8,6): S_X and more', 15, cls(15, [(0, 0, 2), (0, 1, 2), (0, 2, 2), (0, 3, 2), (1, 4, 2), (1, 0, 2), (1, 1, 2), (1, 2, 2), (2, 3, 2), (2, 4, 2), (2, 0, 2)])),
 ('odd (11,9,1): D with a class of one', 15, cls(15, [(0, 0, 3), (0, 1, 2), (0, 2, 2), (0, 3, 2), (0, 4, 2), (1, 0, 1), (1, 1, 2), (1, 2, 2), (1, 3, 2), (1, 4, 2), (2, 0, 1)])),
 ('odd (11,9,3): D, three odd classes', 15, cls(15, [(0, 0, 3), (0, 1, 2), (0, 2, 2), (0, 3, 2), (0, 4, 2), (1, 0, 1), (1, 1, 2), (1, 2, 2), (1, 3, 2), (1, 4, 2), (2, 0, 3)])),
 ('odd (9,7,5): S and D', 15, cls(15, [(0, 0, 1), (0, 1, 2), (0, 2, 2), (0, 3, 2), (0, 4, 2), (1, 0, 3), (1, 1, 1), (1, 2, 1), (1, 3, 1), (1, 4, 1), (2, 0, 1), (2, 1, 1), (2, 2, 1), (2, 3, 1), (2, 4, 1)])),
 ('odd (9,9,3)', 15, cls(15, [(0, 0, 1), (0, 1, 2), (0, 2, 2), (0, 3, 2), (0, 4, 2), (1, 0, 1), (1, 1, 2), (1, 2, 2), (1, 3, 2), (1, 4, 2), (2, 0, 3)])),
 ('odd, one odd and two even (5,8,8)', 15, cls(15, [(0, r, 1) for r in range(5)] + [(1, 0, 2), (1, 1, 2), (1, 2, 2), (1, 3, 2), (2, 4, 2), (2, 0, 2), (2, 1, 2), (2, 2, 2)])),
 ('odd, one odd and two even (5,10,6)', 15, cls(15, [(0, r, 1) for r in range(5)] + [(1, r, 2) for r in range(5)] + [(2, 0, 2), (2, 1, 2), (2, 2, 2)])),
 ('even, one even and two odd (6,7,7)', 15, cls(15, [(0, 0, 2), (0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 0, 3), (1, 1, 1), (1, 2, 1), (1, 3, 1), (1, 4, 1), (2, 0, 3), (2, 1, 1), (2, 2, 1), (2, 3, 1), (2, 4, 1)])),
 ('even, one even and two odd (10,5,5)', 15, cls(15, [(0, r, 2) for r in range(5)] + [(1, r, 1) for r in range(5)] + [(2, r, 1) for r in range(5)])),
]

if __name__ == '__main__':
    fam = sys.argv[1]; seed = int(sys.argv[2]); ncases = int(sys.argv[3])
    lo = int(sys.argv[4]) if len(sys.argv) > 4 else 9; hi = int(sys.argv[5]) if len(sys.argv) > 5 else 15
    rng = random.Random(seed); done = 0
    if fam == 'big':
        for name, n, el in BIG[:ncases]:
            run_case(n, el, name); done += 1
            print('done:', name, len(el), flush=True)
    else:
        for i in range(ncases):
            n, el = planted(rng, (lo, hi)) if fam == 'planted' else plantedD(rng, (lo, hi)) if fam == 'plantedD' else randomcase(rng, (lo, hi))
            run_case(n, el, f'{fam} {seed} {i}'); done += 1
    print(f'family {fam}, seed {seed}, sizes {lo} to {hi}: {done} multisets; every signing, every divisor')
    print('first splits met (m mod 2, classes, parities, a class of one): ', sorted(KINDS.items()))
    print(f'{"check":112s} cases  with a signing  largest count/bound   violations')
    for name in sorted(ACC):
        a = ACC[name]; c, bd, tg = a[2]
        print(f'{name:112s} {a[0]:6d} {a[1]:6d}   {c:9d} / {bd:<10d} {a[3]:4d}')
    print('VIOLATIONS:', len(VIOL))
    for v in VIOL[:40]: print('  ', v)
