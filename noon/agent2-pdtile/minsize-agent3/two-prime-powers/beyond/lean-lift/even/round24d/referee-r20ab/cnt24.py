# Referee r20ab: a counter of my own, from the definition.
# A signing eps of the multiset B on Z_n is bad at d if sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
# Exact arithmetic: zeta_d^b is written in the integral basis of Z[zeta_d] that is the tensor product of the bases
# {zeta_q^t : 0 <= t < phi(q)} of the prime powers q || d; the sum is 0 iff every coordinate is 0.
# The coordinates of all 2^m signings are met in two halves (exact rows, compared as whole rows).
import sys, math, itertools
from fractions import Fraction
import numpy as np

PMOD = 2147483647

def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

def vp(d, p):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k

def ppvec(r, p, a):
    q1 = p ** (a - 1)
    v = np.zeros(q1 * (p - 1), dtype=np.int64)
    u = r % q1
    s = r // q1
    if s < p - 1:
        v[u + q1 * s] = 1
    else:
        for s2 in range(p - 1):
            v[u + q1 * s2] = -1
    return v

def resvec(r, fac):
    v = np.ones(1, dtype=np.int64)
    for p, a in fac:
        v = np.kron(v, ppvec(r % (p ** a), p, a))
    return v

def nullspace_int(rows, k):
    # exact null space of an integer matrix (list of lists), as integer vectors
    M = [[Fraction(x) for x in r] for r in rows]
    piv = []
    rr = 0
    for c in range(k):
        pr = None
        for i in range(rr, len(M)):
            if M[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        M[rr], M[pr] = M[pr], M[rr]
        inv = 1 / M[rr][c]
        M[rr] = [x * inv for x in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rr])]
        piv.append(c)
        rr += 1
    free = [c for c in range(k) if c not in piv]
    basis = []
    for fc in free:
        v = [Fraction(0)] * k
        v[fc] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fc]
        den = 1
        for x in v:
            den = den * x.denominator // math.gcd(den, x.denominator)
        basis.append([int(x * den) for x in v])
    return basis, len(piv)

def select_rows(A):
    # A: R x k integer matrix (small entries).  Returns indices of rows that form a basis of the row space over Q (exact).
    R, k = A.shape
    if R == 0:
        return []
    W = A % PMOD
    used = np.zeros(R, dtype=bool)
    sel = []
    for c in range(k):
        cand = np.nonzero((W[:, c] != 0) & (~used))[0]
        if len(cand) == 0:
            continue
        pr = int(cand[0])
        used[pr] = True
        sel.append(pr)
        inv = pow(int(W[pr, c]), PMOD - 2, PMOD)
        prow = (W[pr] * inv) % PMOD
        others = np.nonzero((W[:, c] != 0) & (~used))[0]
        if len(others):
            f = W[others, c].copy()
            W[others] = (W[others] - (f[:, None] * prow[None, :]) % PMOD) % PMOD
        if len(sel) == k:
            return sel
    if len(sel) == R:
        return sel
    # exact check: every row is orthogonal to the rational null space of the selected rows
    while True:
        basis, rk = nullspace_int([[int(x) for x in A[i]] for i in sel], k)
        assert rk == len(sel)
        if not basis:
            return sel
        K = np.array(basis, dtype=object).T  # k x (k-rk)
        prod = A.astype(object).dot(K)
        bad = np.nonzero(np.array([[x != 0 for x in row] for row in prod]).any(axis=1))[0]
        if len(bad) == 0:
            return sel
        sel.append(int(bad[0]))  # a row outside the span: add it and check again

def relation_rows(elems, d):
    # integer matrix (r x m), r = rank, such that eps is bad at d iff rows . eps = 0
    m = len(elems)
    fac = sorted(factor(d).items())
    res = [b % d for b in elems]
    dist = sorted(set(res))
    if d == 1:
        return np.ones((1, m), dtype=np.int64)
    cols = np.stack([resvec(r, fac) for r in dist], axis=1)  # phi(d) x k
    nz = np.nonzero(cols.any(axis=1))[0]
    cols = cols[nz]
    U = np.unique(cols, axis=0)
    sel = select_rows(U)
    Usel = U[sel]
    idx = [dist.index(r) for r in res]
    return Usel[:, idx]

_signs = {}
def signs(k):
    if k not in _signs:
        s = np.arange(1 << k, dtype=np.int64)
        _signs[k] = (((s[:, None] >> np.arange(k)[None, :]) & 1) * 2 - 1).astype(np.int64)
    return _signs[k]

def bad_mask(elems, d):
    # boolean array over all 2^m signings (bit k of the index: 1 = plus on element k), True where bad at d
    m = len(elems)
    lo = m // 2
    hi = m - lo
    Mr = relation_rows(elems, d)
    HL = signs(lo).dot(Mr[:, :lo].T)
    HH = -signs(hi).dot(Mr[:, lo:].T)
    st = np.vstack([HL, HH])
    _, inv = np.unique(st, axis=0, return_inverse=True)
    inv = inv.ravel()
    idL = inv[: 1 << lo]
    idH = inv[1 << lo:]
    return (idH[:, None] == idL[None, :]).ravel()

def popc(k):
    s = np.arange(1 << k, dtype=np.int64)
    c = np.zeros(1 << k, dtype=np.int64)
    for t in range(k):
        c += (s >> t) & 1
    return c

def split3(elems, n):
    # split level j0 and classes modulo 3^j0 (as lists of indices), sorted by size descending
    a = vp(n, 3)
    for j in range(1, a + 1):
        cl = {}
        for i, b in enumerate(elems):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda x: (-len(x), x))
    return None, [list(range(len(elems)))]

def class_sizes(elems, mod_lo, mod_hi):
    # sizes of the classes modulo mod_hi inside each class modulo mod_lo
    g = {}
    for b in elems:
        g.setdefault(b % mod_lo, {}).setdefault(b % mod_hi, 0)
        g[b % mod_lo][b % mod_hi] += 1
    return [sorted(v.values(), reverse=True) for v in g.values()]

def first_level(elems, n, p):
    # first level at which the multiset parts modulo p^i; returns (i, list of class-size lists by group) or (None, None)
    a = vp(n, p)
    for i in range(1, a + 1):
        if len(set(b % p ** i for b in elems)) > 1:
            return i, class_sizes(elems, p ** (i - 1), p ** i)
    return None, None

def first_live(elems, n, p):
    a = vp(n, p)
    for i in range(1, a + 1):
        for g in class_sizes(elems, p ** (i - 1), p ** i):
            if len(g) == p:
                return i
    return None

def zset(elems, n):
    # Z(C), Z_II, Z_III, E, and the bad masks at every divisor, for a class C (m <= 22)
    m = len(elems)
    ds = divisors(n)
    bm = {d: bad_mask(elems, d) for d in ds}
    j1, cls = split3(elems, n)
    es = [d for d in ds if d % 3 != 0]
    a3 = vp(n, 3)
    Z = np.zeros(1 << m, dtype=bool)
    ZII = np.zeros(1 << m, dtype=bool)
    ZIII = np.zeros(1 << m, dtype=bool)
    for e in es:
        nb = np.ones(1 << m, dtype=bool)
        for g in es:
            if e % g == 0:
                nb &= ~bm[g]
        for j in range(1, a3 + 1):
            w = bm[3 ** j * e] & nb
            Z |= w
            if j1 is not None and j == j1:
                ZII |= w
            if j1 is not None and j > j1:
                ZIII |= w
    return Z, ZII, ZIII, bm, j1, cls

def analyse(elems0, n, deep=True, quiet=False):
    out = {}
    j0, cls = split3(elems0, n)
    out['split'] = [len(c) for c in cls]
    assert out['split'] == [20, 2, 2], out['split']
    order = cls[0] + cls[1] + cls[2]
    elems = [elems0[i] for i in order]
    C = elems[:20]; P = elems[20:22]; Pp = elems[22:24]
    out['j0'] = j0
    ds = divisors(n)
    N = 1 << 24
    i5, s5 = first_level(elems, n, 5)
    l7, s7 = first_level(elems, n, 7)
    out['list5'] = s5; out['i5'] = i5; out['list7'] = s7; out['l7first'] = l7
    out['live7B'] = first_live(elems, n, 7)
    out['live7C'] = first_live(C, n, 7)
    lB = out['live7B']
    F0 = None
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); LOW = np.zeros(N, dtype=bool)
    II7 = np.zeros(N, dtype=bool); II5 = np.zeros(N, dtype=bool)
    for d in ds:
        bm = bad_mask(elems, d)
        if d == 1:
            F0 = bm
            continue
        v = vp(d, 3)
        if v == 0:
            Np |= bm
        elif v < j0:
            LOW |= bm
        elif v == j0:
            II |= bm
            if lB is not None and d % (7 ** lB) == 0:
                II7 |= bm
            if i5 is not None and d % (5 ** i5) == 0:
                II5 |= bm
        else:
            III |= bm
    nF = ~F0
    allbad = F0 | Np | II | III | LOW
    out['bad_all'] = int(allbad.sum())
    out['F0'] = int(F0.sum())
    out['out'] = int((allbad & nF).sum())
    pc20 = popc(20)
    eq = np.zeros((4, 4, 1 << 20), dtype=bool)   # [P' bits, P bits, c]
    eq[3, 3, :] = (pc20 == 11)
    eq[0, 0, :] = (pc20 == 9)
    eq = eq.ravel()
    T = II & nF & eq
    Sp = II & nF & ~eq
    Npr = Np & nF
    S = Sp & ~Npr
    W = III & nF & ~Npr
    out['T'] = int(T.sum()); out['Sprime'] = int(Sp.sum()); out['S'] = int(S.sum()); out['W'] = int(W.sum()); out['Np'] = int(Npr.sum())
    cover = T | S | W | Npr
    out['cover_ok'] = bool(((allbad & nF) & ~cover).sum() == 0)
    out['union'] = int(cover.sum())
    out['overlaps'] = {'T&N': int((T & Npr).sum()), 'T&W': int((T & W).sum()), 'S&W': int((S & W).sum()), 'T&S': int((T & S).sum())}
    X = W.reshape(16, 1 << 20).any(axis=0)
    out['XW'] = int(X.sum())
    out['S7'] = int((S & II7).sum()); out['S5'] = int((S & II5).sum())
    # opposite signs on both pairs for every signing of W
    Wr = W.reshape(4, 4, 1 << 20)
    out['W_opp'] = bool(Wr[[0, 3], :, :].sum() == 0 and Wr[:, [0, 3], :].sum() == 0)
    # tau on S
    Sr = S.reshape(4, 4, 1 << 20)
    out['S_tau0'] = int(Sr[1:3, 1:3, :].sum()); out['S_tau2'] = int(Sr[0, 0].sum() + Sr[3, 3].sum())
    out['S_other'] = out['S'] - out['S_tau0'] - out['S_tau2']
    if deep:
        Z, ZII, ZIII, bmC, j1, clsC = zset(C, n)
        out['Z'] = int(Z.sum()); out['ZIII'] = int(ZIII.sum()); out['j1'] = j1
        out['splitC'] = [len(c) for c in clsC]
        out['X_in_Z'] = bool((X & ~Z).sum() == 0)
        if len(clsC) == 3:
            sums = []
            for c in clsC:
                msk = sum(1 << t for t in c)
                s = np.arange(1 << 20, dtype=np.int64) & msk
                cnt = np.zeros(1 << 20, dtype=np.int64)
                for t in c:
                    cnt += (s >> t) & 1
                sums.append(2 * cnt - len(c))
            E = (sums[0] == sums[1]) & (sums[1] == sums[2]) & (sums[0] != 0)
            out['E'] = int(E.sum())
            out['Z_out_E_III'] = int((Z & ~E & ~ZIII).sum())
            out['X_out_E_III'] = int((X & ~E & ~ZIII).sum())
            out['E_in_Z'] = int((E & Z).sum())
        # A = C + P : N'(A), signings of sum +-14, eta(S)
        for name, pair, sh in (('A', P, 0), ('Ap', Pp, 1)):
            A = C + pair
            NA = 1 << 22
            F0A = bad_mask(A, 1)
            NpA = np.zeros(NA, dtype=bool)
            g = np.zeros(NA, dtype=np.int64)
            es = [d for d in ds if d % 3 != 0 and d > 1]
            bmA = {}
            for e in es:
                b = bad_mask(A, e)
                bmA[e] = b
                NpA |= b
                g[b] = np.gcd(g[b], e)
            NpA &= ~F0A
            atg = np.zeros(NA, dtype=bool)
            for e in es:
                atg |= (g == e) & bmA[e]
            Exc = NpA & ~atg
            out[name + '_Np'] = int(NpA.sum()); out[name + '_Exc'] = int(Exc.sum())
            pc22 = popc(22)
            s14 = NpA & ((pc22 == 18) | (pc22 == 4))
            out[name + '_n14'] = int(s14.sum())
            lA = first_live(A, n, 7)
            out[name + '_live7'] = lA
            out[name + '_list7'] = class_sizes(A, 7 ** (lA - 1), 7 ** lA) if lA else None
            _, out[name + '_list5'] = first_level(A, n, 5)
            if lA:
                viol = 0
                for e in es:
                    if e % (7 ** lA) != 0:
                        viol += int((s14 & bmA[e]).sum())
                out[name + '_s14_notmult7'] = viol
            # A(A): outside F0, bad at some e > 1 prime to 15
            AA = np.zeros(NA, dtype=bool)
            for e in es:
                if e % 5 != 0:
                    AA |= bmA[e]
            AA &= ~F0A
            out[name + '_AA'] = int(AA.sum())
            # eta on S: eta(eps) = (eps|C, -eps|pair)
            sidx = np.nonzero(S)[0]
            c = sidx & ((1 << 20) - 1)
            pb = (sidx >> 20) & 3
            ppb = (sidx >> 22) & 3
            pbits = pb if sh == 0 else ppb
            eta = c | ((3 - pbits) << 20)
            out[name + '_eta_in_Np'] = bool(NpA[eta].all()) if len(eta) else True
            u, cnts = np.unique(eta, return_counts=True)
            out[name + '_eta_values'] = int(len(u)); out[name + '_eta_twice'] = int((cnts == 2).sum()); out[name + '_eta_more'] = int((cnts > 2).sum())
            out[name + '_eta_s14'] = int(s14[u].sum())
            out[name + '_twice_in_Exc'] = bool(Exc[u[cnts >= 2]].all()) if (cnts >= 2).any() else True
    return out

def crt(res):
    # res: dict modulus -> residue (pairwise coprime moduli)
    n = 1
    for q in res:
        n *= q
    x = 0
    for q, r in res.items():
        mq = n // q
        x += r * mq * pow(mq, -1, q)
    return x % n, n

if __name__ == '__main__':
    import ast, time
    fn = sys.argv[1]
    deep = (len(sys.argv) < 3 or sys.argv[2] != 'light')
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        label, ns, els = line.rsplit('|', 2)
        n = int(ns); elems = [int(x) for x in els.split()]
        t0 = time.time()
        o = analyse(elems, n, deep=deep)
        o['label'] = label.strip(); o['n'] = n; o['secs'] = round(time.time() - t0, 1)
        print(o, flush=True)
    print('RESULT: done', flush=True)
