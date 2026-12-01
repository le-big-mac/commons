"""R18a: pieces of a multiset B with first split (18,2,2) (or any (m,2,2)), exact, every signing and every divisor.
The counter of single divisors is exactn.py (another instance's; read, not changed).  Elements are ordered C, P, P'
(C = bits 0..m-5).  All sets are boolean arrays over the signings.
"""
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn


def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3; k += 1
    return k


def sigma_bits(m, idxs):
    s = np.zeros(1 << m, dtype=np.int8)
    ar = np.arange(1 << m, dtype=np.int64)
    for i in idxs:
        s += (1 - 2 * ((ar >> i) & 1)).astype(np.int8)
    return s


def split3(B):
    """split level j0 and the classes modulo 3^j0 as lists of indices, largest first"""
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1:
        j0 += 1
        assert j0 < 40
    cls = {}
    for i, b in enumerate(B):
        cls.setdefault(b % 3 ** j0, []).append(i)
    parts = sorted(cls.values(), key=lambda v: -len(v))
    return j0, parts


def order_row(B):
    """B reordered as C, P, P' ; asserts the 3-split (m-4,2,2)"""
    j0, parts = split3(B)
    assert [len(p) for p in parts][1:] == [2, 2], [len(p) for p in parts]
    return [B[i] for i in parts[0]] + [B[i] for i in parts[1]] + [B[i] for i in parts[2]], j0


def badsets(B, n, ds=None):
    """{d: bool array of the signings of B bad at d} for the divisors d of n (or ds) with a bad signing"""
    S = exactn.Signings(len(B))
    out = {}
    for d in (exactn.divisors(n) if ds is None else ds):
        idx = S.bad_at(B, d)
        if len(idx):
            a = np.zeros(S.N, dtype=bool); a[idx] = True
            out[d] = a
    return out


def classes(B, q):
    c = {}
    for b in B:
        c[b % q] = c.get(b % q, 0) + 1
    return sorted(c.values(), reverse=True)


def Zset(C, n):
    """Z(C): signings of C bad at some 3^j*e (j>=1, 3 not | e) and at no divisor of this e (1 included)"""
    bs = badsets(C, n)
    N = 1 << len(C)
    Z = np.zeros(N, dtype=bool)
    es = [e for e in exactn.divisors(n) if e % 3]
    for e in es:
        up = np.zeros(N, dtype=bool)
        for d, a in bs.items():
            if d % 3 == 0 and (d // 3 ** v3(d)) == e:
                up |= a
        if not up.any():
            continue
        for g in es:
            if e % g == 0 and g in bs:
                up &= ~bs[g]
        Z |= up
    F0 = bs.get(1, np.zeros(N, dtype=bool))
    Np = np.zeros(N, dtype=bool)
    Bad = np.zeros(N, dtype=bool)
    for d, a in bs.items():
        Bad |= a
        if d % 3:
            Np |= a
    Np &= ~F0
    return Z, Bad, F0, Np, bs


def exc(A, n):
    """N'(A) and Exc(A) (no member of D(eta) divides all the others, i.e. at least two minimal members)"""
    es = [e for e in exactn.divisors(n) if e % 3]
    bs = badsets(A, n, ds=es)
    N = 1 << len(A)
    F0 = bs.get(1, np.zeros(N, dtype=bool))
    Np = np.zeros(N, dtype=bool)
    nmin = np.zeros(N, dtype=np.int8)
    for e in es:
        if e == 1 or e not in bs:
            continue
        Np |= bs[e]
        mn = bs[e].copy()
        for g in es:
            if g > 1 and g < e and e % g == 0 and g in bs:
                mn &= ~bs[g]
        nmin += mn
    Np &= ~F0
    Exc = Np & (nmin >= 2)
    return Np, Exc, bs


def pieces(B, n, deep=True):
    """B a multiset with 3-split (m-4,2,2).  Returns a dict of exact counts."""
    B, j0 = order_row(B)
    m = len(B); mc = m - 4
    N = 1 << m
    bs = badsets(B, n)
    F0 = bs.get(1, np.zeros(N, dtype=bool))
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    Bad = np.zeros(N, dtype=bool)
    low = np.zeros(N, dtype=bool)
    for d, a in bs.items():
        Bad |= a
        if d % 3:
            Np |= a
        elif v3(d) == j0:
            II |= a
        elif v3(d) > j0:
            III |= a
        else:
            low |= a
    assert not (low & ~Np).any()   # Lemma T, first case: bad at 3^j e with 0 < j < j0 implies bad at e (Np still holds F_0 here)
    Np &= ~F0
    sC = sigma_bits(m, range(mc)); sP = sigma_bits(m, [mc, mc + 1]); sQ = sigma_bits(m, [mc + 2, mc + 3])
    eq = (sC == sP) & (sP == sQ)
    T = II & ~F0 & eq
    Sp = II & ~F0 & ~eq
    S = Sp & ~Np
    W = III & ~F0 & ~Np
    cover = T | S | W | Np
    out = dict(B=B, j0=j0, total=int(Bad.sum()), F0=int(F0.sum()), out0=int((Bad & ~F0).sum()), T=int(T.sum()), Sp=int(Sp.sum()),
               S=int(S.sum()), W=int(W.sum()), Np=int(Np.sum()), III0=int((III & ~F0).sum()),
               cover_ok=bool(((Bad & ~F0) == cover).all()),
               disjoint=bool(int(T.sum()) + int(S.sum()) + int(W.sum()) + int(Np.sum()) == int(cover.sum())))
    # divisors 3^j e with 0<j<j0: counted in the assert above only if j0 = 1; general check
    if deep:
        ar = np.flatnonzero(W)
        xw = np.unique(ar & ((1 << mc) - 1))
        out['XW'] = int(len(xw))
        C = B[:mc]
        Z, BadC, F0C, NpC, bsC = Zset(C, n)
        out['Z'] = int(Z.sum()); out['NpC'] = int(NpC.sum()); out['BadC0'] = int((BadC & ~F0C).sum())
        out['XW_in_Z'] = bool(Z[xw].all())
        out['ZinNpC'] = int((Z & NpC).sum())
        out['Zminus'] = int((BadC & ~F0C & ~NpC).sum())
        A = B[:mc + 2]
        NpA, ExcA, bsA = exc(A, n)
        out['NpA'] = int(NpA.sum()); out['ExcA'] = int(ExcA.sum())
        A2 = B[:mc] + B[mc + 2:]
        NpA2, ExcA2, _ = exc(A2, n)
        out['NpA2'] = int(NpA2.sum()); out['ExcA2'] = int(ExcA2.sum())
        sidx = np.flatnonzero(S)
        eta = (sidx & ((1 << (mc + 2)) - 1)) ^ (3 << mc)
        out['eta_in_NpA'] = bool(NpA[eta].all()) if len(eta) else True
        out['eta_distinct'] = int(len(np.unique(eta)))
        # two signings of S with one eta: eta in Exc(A)
        u, cnt = np.unique(eta, return_counts=True)
        out['eta_max_mult'] = int(cnt.max()) if len(cnt) else 0
        out['dbl_in_Exc'] = bool(ExcA[u[cnt >= 2]].all()) if len(cnt) else True
        # S with tau != 0
        out['S_tau0'] = int((S & (sP == 0)).sum())
        out['sC'] = int((Z & ~NpC).sum())
    return out


def line(r):
    ks = ['total', 'out0', 'T', 'Sp', 'S', 'W', 'Np', 'XW', 'Z', 'NpC', 'ZinNpC', 'NpA', 'ExcA', 'NpA2', 'ExcA2', 'eta_distinct', 'eta_max_mult', 'S_tau0']
    return ' '.join('%s=%s' % (k, r[k]) for k in ks if k in r)
