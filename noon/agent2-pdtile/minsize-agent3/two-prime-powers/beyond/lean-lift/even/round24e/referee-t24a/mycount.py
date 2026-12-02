# Referee's own exact counter, from the definition.
# A signing eps of B is bad at d (a divisor of n) iff f * prod_{p | d} (1 - g_p) = 0 in Z[Z_d],
# where f(a) = sum of eps_b over b = a mod d and g_p is the element d/p of Z_d
# (the characters chi_j with gcd(j, d) = 1 are exactly those that do not kill the product).
# That is a system of integer linear equations M eps = 0 with few rows; all signings with
# first sign + are found by meeting two halves on the exact integer keys of a row basis.
import sys, time
import numpy as np
from math import comb
from fractions import Fraction as Fr

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(k + 1)]
    return sorted(ds)

def coeff_rows(B, d):
    P = sorted(factor(d).keys())
    shifts = [(0, 1)]
    for p in P:
        shifts = shifts + [((s + d // p) % d, -sg) for (s, sg) in shifts]
    rows = {}
    m = len(B)
    for i, b in enumerate(B):
        for s, sg in shifts:
            a = (b + s) % d
            r = rows.get(a)
            if r is None:
                r = [0] * m; rows[a] = r
            r[i] += sg
    out = set()
    for r in rows.values():
        if any(r):
            t = tuple(r)
            for v in t:
                if v != 0:
                    if v < 0: t = tuple(-q for q in t)
                    break
            out.add(t)
    return sorted(out)

def row_basis(rows, m):
    """exact: indices of rows that form a basis of the row space (Fractions)."""
    piv = []   # list of (pivot column, reduced row as list of Fractions)
    chosen = []
    for idx, r in enumerate(rows):
        v = [Fr(q) for q in r]
        for (c, pr) in piv:
            if v[c] != 0:
                fct = v[c] / pr[c]
                v = [a - fct * b for a, b in zip(v, pr)]
        c = next((i for i, q in enumerate(v) if q != 0), None)
        if c is not None:
            piv.append((c, v)); chosen.append(idx)
            if len(chosen) == m: break
    return chosen

_signs = {}
def signs(k):
    if k not in _signs:
        codes = np.arange(1 << k, dtype=np.int64)
        _signs[k] = (1 - 2 * ((codes[:, None] >> np.arange(k)) & 1)).astype(np.int64)
    return _signs[k]

RNG = np.random.default_rng(20261202)

def bad_at(B, d):
    """indices c (code = 2c, bit i of code set means sign - on element i; element 0 has +)
    of all signings bad at d; exact."""
    m = len(B); h = m // 2
    rows = coeff_rows(B, d)
    ch = row_basis(rows, m)
    R = np.array([rows[i] for i in ch], dtype=np.int64)   # k x m
    k = R.shape[0]
    SL = signs(h)[::2]            # element 0 has sign +
    SR = signs(m - h)
    KL = SL @ R[:, :h].T
    KR = -(SR @ R[:, h:].T)
    w = RNG.integers(1, 1 << 31, size=k, dtype=np.int64)
    hL = KL @ w; hR = KR @ w
    order = np.argsort(hR, kind='stable'); hRs = hR[order]
    lo = np.searchsorted(hRs, hL, 'left'); hi = np.searchsorted(hRs, hL, 'right')
    cnt = hi - lo
    tot = int(cnt.sum())
    if tot == 0:
        return np.zeros(0, dtype=np.int64)
    iL = np.repeat(np.arange(len(hL), dtype=np.int64), cnt)
    start = np.cumsum(cnt) - cnt
    offs = np.arange(tot, dtype=np.int64) - np.repeat(start, cnt)
    jR = order[np.repeat(lo, cnt) + offs]
    keep = np.ones(tot, dtype=bool)
    CH = 400000
    for a in range(0, tot, CH):
        keep[a:a + CH] = (KL[iL[a:a + CH]] == KR[jR[a:a + CH]]).all(axis=1)
    iL = iL[keep]; jR = jR[keep]
    code = (2 * iL) | (jR << h)
    return code >> 1

def split3(B, n):
    """(j0, classes as lists of indices) ; j0 = None if B never splits at 3."""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % (3 ** j), []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
    return None, [list(range(len(B)))]

_pc = np.array([bin(i).count('1') for i in range(1 << 12)], dtype=np.int16)
def popcount(x):
    return _pc[x & 4095] + _pc[(x >> 12) & 4095] + _pc[(x >> 24) & 4095]

def class_sums(m, classes):
    idx = np.arange(1 << (m - 1), dtype=np.int64) << 1
    out = []
    for c in classes:
        mask = 0
        for i in c: mask |= (1 << i)
        out.append((len(c) - 2 * popcount(idx & mask)).astype(np.int16))
    return out

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3; v += 1
    return v

def pieces(B, n, want_sets=False):
    """exact pieces of B on Z_n. All numbers are numbers of signings (both signs of element 0)."""
    m = len(B)
    j0, classes = split3(B, n)
    N = 1 << (m - 1)
    bad = np.zeros(N, dtype=bool); F0 = np.zeros(N, dtype=bool); inN = np.zeros(N, dtype=bool)
    II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); low = np.zeros(N, dtype=bool)
    at3 = np.zeros(N, dtype=bool)
    bylevel = {}
    for d in divisors(n):
        s = bad_at(B, d)
        if len(s) == 0: continue
        bad[s] = True
        v = v3(d)
        if d == 1: F0[s] = True
        if v == 0: inN[s] = True
        elif j0 is not None:
            if v < j0: low[s] = True
            elif v == j0:
                II[s] = True
                if d == 3 ** j0: at3[s] = True
            else: III[s] = True
        else:
            low[s] = True
    r = dict(m=m, n=n, j0=j0, split=tuple(len(c) for c in classes), classes=classes)
    r['bad'] = 2 * int(bad.sum()); r['F0'] = 2 * int(F0.sum())
    r['out'] = 2 * int((bad & ~F0).sum())
    Np = inN & ~F0
    r['Nprime'] = 2 * int(Np.sum()); r['N'] = 2 * int(inN.sum())
    r['II'] = 2 * int(II.sum()); r['III'] = 2 * int(III.sum())
    r['IIout'] = 2 * int((II & ~F0).sum()); r['IIIout'] = 2 * int((III & ~F0).sum())
    r['IIIoutN'] = 2 * int((III & ~F0 & ~Np).sum())
    r['Tless_fail'] = 2 * int((low & ~inN).sum())            # Lemma T (T<): must be 0
    r['R0_fail'] = 2 * int((bad & ~F0 & ~Np & ~II & ~III).sum())  # (R0): must be 0
    r['II_notN'] = 2 * int((II & ~inN).sum())
    sums = class_sums(m, classes)
    r['sums'] = sums
    if len(classes) == 3:
        eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
        E = eq & (sums[0] != 0)
        r['E'] = 2 * int(E.sum()); r['E_notII'] = 2 * int((E & ~II).sum())
        r['at3_ne_eq'] = 2 * int((at3 != eq).sum())           # bad at 3^j0 iff three equal sums
        Sp = II & ~F0 & ~eq
        r['Sprime'] = 2 * int(Sp.sum())
        r['IIeqF0'] = 2 * int((II & ~F0 & eq & ~E).sum())     # must be 0
        a, b, c = sums
        SX = Sp & (b == c); SY = Sp & (a == c); SZ = Sp & (a == b); D = Sp & (a != b) & (b != c) & (a != c)
        r['S_parts'] = (2 * int(SX.sum()), 2 * int(SY.sum()), 2 * int(SZ.sum()), 2 * int(D.sum()))
        r['SprimeN'] = 2 * int((Sp & ~Np).sum())
    tot = F0 | Np | II | III
    r['cover'] = 2 * int(tot.sum())
    if want_sets:
        r['sets'] = dict(bad=bad, F0=F0, inN=inN, II=II, III=III)
    return r

def count_all(B, n):
    """number of bad signings of a (small) multiset, with the list of sums; exact."""
    m = len(B); N = 1 << (m - 1)
    bad = np.zeros(N, dtype=bool)
    for d in divisors(n):
        s = bad_at(B, d)
        if len(s): bad[s] = True
    sums = class_sums(m, [list(range(m))])[0]
    return bad, sums

def show(name, B, n, r, t):
    print('%s: Z_%d, split %s, j0 %s; bad %d = F0 %d + outside %d; N\' %d; E %s; S\' %s (parts S_X,S_Y,S_Z,D %s); II %d (outside F0 %d); III %d (outside F0 %d; outside N\' too %d); checks: T< fail %d, R0 fail %d, E not in II %s, bad at 3^j0 <=> equal sums fails %s; %.1f s'
          % (name, n, r['split'], r['j0'], r['bad'], r['F0'], r['out'], r['Nprime'], r.get('E'), r.get('Sprime'), r.get('S_parts'),
             r['II'], r['IIout'], r['III'], r['IIIout'], r['IIIoutN'], r['Tless_fail'], r['R0_fail'], r.get('E_notII'), r.get('at3_ne_eq'), t))
    sys.stdout.flush()

if __name__ == '__main__':
    # self-test on small cases against a brute force with complex arithmetic replaced by exact polynomial test
    import itertools, random
    def brute(B, n):
        # exact: polynomial sum eps x^(b mod d) modulo cyclotomic Phi_d via the same criterion is circular;
        # use instead exact arithmetic in Z[x]/(x^d - 1) projected: vanishing at primitive d-th roots iff
        # for every prime-power tower ... here: direct exact test with sympy-free cyclotomic division.
        from math import gcd
        def cyclo(d):
            # Phi_d as integer list, by exact division of x^d - 1 by Phi_e, e | d, e < d
            num = [-1] + [0] * (d - 1) + [1]
            for e in divisors(d):
                if e == d: continue
                den = cyclo_cache(e)
                q = [0] * (len(num) - len(den) + 1)
                num = num[:]
                for i in range(len(q) - 1, -1, -1):
                    q[i] = num[i + len(den) - 1] // den[-1]
                    for j, c in enumerate(den):
                        num[i + j] -= q[i] * c
                num = q
            return num
        cache = {}
        def cyclo_cache(e):
            if e not in cache: cache[e] = cyclo(e)
            return cache[e]
        m = len(B); cnt = 0; ds = divisors(n)
        phis = {d: cyclo_cache(d) for d in ds}
        for bits in range(1 << (m - 1)):
            eps = [1 - 2 * ((2 * bits >> i) & 1) for i in range(m)]
            isbad = False
            for d in ds:
                pol = [0] * d
                for e, b in zip(eps, B): pol[b % d] += e
                den = phis[d]
                num = pol[:]
                for i in range(len(num) - len(den), -1, -1):
                    q = num[i + len(den) - 1]
                    if q:
                        for j, c in enumerate(den): num[i + j] -= q * c
                if not any(num):
                    isbad = True; break
            cnt += isbad
        return 2 * cnt
    random.seed(5)
    nfail = 0; ncase = 0
    for n in (15, 45, 105, 135, 225, 315, 63, 81, 75):
        for trial in range(6):
            m = random.choice((6, 7, 8, 9, 10))
            base = [random.randrange(n) for _ in range(4)]
            B = [random.choice(base + [random.randrange(n)]) for _ in range(m)]
            bad, _ = count_all(B, n)
            a = 2 * int(bad.sum()); b = brute(B, n)
            ncase += 1
            if a != b:
                nfail += 1; print('SELF-TEST FAILS', n, B, a, b)
    print('self-test: %d small multisets against division by the cyclotomic polynomial (exact): %d differ' % (ncase, nfail))
