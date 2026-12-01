# Referee's own counter (written from the definitions of the text, not from the author's code).
# A signing eps of a multiset B of Z_n is bad at d  iff  sum eps_b zeta^b = 0 for a primitive d-th root zeta
# iff  prod_{p | d} (1 - g_p) * sum eps_b [b mod d] = 0 in Z[Z_d]   (g_p = translation by d/p).  Integer arithmetic only.
import numpy as np
from functools import lru_cache


def prime_list(n):
    ps = []
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            ps.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        ps.append(x)
    return ps


def divisors(n):
    ds = [1]
    for p in prime_list(n):
        k = 0
        x = n
        while x % p == 0:
            x //= p
            k += 1
        ds = [d * p ** t for d in ds for t in range(k + 1)]
    return sorted(ds)


def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k


def Mmat(B, d):
    ps = prime_list(d)
    rows = {}
    m = len(B)
    for idx, b in enumerate(B):
        for mask in range(1 << len(ps)):
            r = b
            sg = 1
            for t, p in enumerate(ps):
                if (mask >> t) & 1:
                    r += d // p
                    sg = -sg
            r %= d
            row = rows.get(r)
            if row is None:
                row = [0] * m
                rows[r] = row
            row[idx] += sg
    return np.array(list(rows.values()), dtype=np.int64).reshape(-1, m)


@lru_cache(maxsize=None)
def sgn(k):
    idx = np.arange(1 << k)
    return (1 - 2 * ((idx[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int64)


def bad_at(B, d, h):
    """bool array [2^h, 2^(m-h)]: signing (l, r), bit t of l = element t (bit 1 means sign -1), bad at d."""
    M = Mmat(B, d)
    m = len(B)
    KL = sgn(h) @ M[:, :h].T
    KR = -(sgn(m - h) @ M[:, h:].T)
    allk = np.ascontiguousarray(np.concatenate([KL, KR], axis=0).astype(np.int16))
    v = allk.view(np.dtype((np.void, allk.dtype.itemsize * allk.shape[1]))).ravel()
    _, inv = np.unique(v, return_inverse=True)
    inv = inv.ravel()
    return inv[:1 << h, None] == inv[None, (1 << h):]


def nprime(A, n, h):
    """N'(A): bad at some e prime to 3 (e | n), sum not 0."""
    F0 = bad_at(A, 1, h)
    N = np.zeros_like(F0)
    for e in divisors(n):
        if e % 3 == 0 or e == 1:
            continue
        N |= bad_at(A, e, h)
    return N & ~F0


def zset(C, n, h):
    """Z(C): bad at some 3^j e (j >= 1, 3 not | e) and at no divisor of this e."""
    k = v3(n)
    m3 = n // 3 ** k
    cache = {}

    def bd(d):
        if d not in cache:
            cache[d] = bad_at(C, d, h)
        return cache[d]
    Z = np.zeros_like(bd(1))
    for e in divisors(m3):
        up = np.zeros_like(Z)
        for j in range(1, k + 1):
            up |= bd(3 ** j * e)
        dn = np.zeros_like(Z)
        for g in divisors(e):
            dn |= bd(g)
        Z |= up & ~dn
    return Z


def five_structure(B, n):
    """(level i, sizes sorted desc, class map) if B is one full group at a level of 5, else None."""
    i = 1
    while n % 5 ** i == 0:
        cl = {}
        for t, b in enumerate(B):
            cl.setdefault(b % 5 ** i, []).append(t)
        if len(cl) > 1:
            if len(cl) == 5 and len(set(b % 5 ** (i - 1) for b in B)) == 1 and len(set(r % 5 ** (i - 1) for r in cl)) == 1:
                # five classes modulo 5^i inside one class modulo 5^(i-1): are they the five subclasses of one group?
                return i, sorted((len(v) for v in cl.values()), reverse=True), list(cl.values())
            return None
        i += 1
    return None


def pieces(B, n):
    """B ordered C (18), P (2), P' (2); returns a dict of the pieces, all from the definitions."""
    assert len(B) == 22
    C, P, Pp = B[:18], B[18:20], B[20:]
    # split level
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1:
        j0 += 1
    assert n % 3 ** j0 == 0
    cls = {}
    for t, b in enumerate(B):
        cls.setdefault(b % 3 ** j0, []).append(t)
    assert sorted(cls.values()) == [list(range(18)), [18, 19], [20, 21]], 'first split is not (18,2,2) in the given order'
    h = 11
    F0 = bad_at(B, 1, h)
    N = F0.copy()
    II = np.zeros_like(F0)
    III = np.zeros_like(F0)
    LOW = np.zeros_like(F0)
    ALL = F0.copy()
    for d in divisors(n):
        if d == 1:
            continue
        b = bad_at(B, d, h)
        ALL |= b
        j = v3(d)
        if j == 0:
            N |= b
        elif j < j0:
            LOW |= b
        elif j == j0:
            II |= b
        else:
            III |= b
    Np = N & ~F0
    assert not (LOW & ~N).any()
    sL = sgn(11).sum(axis=1)
    sR = sgn(11)
    sC = sL[:, None] + sR[:, :7].sum(axis=1)[None, :]
    sP = sR[:, 7:9].sum(axis=1)
    sPp = sR[:, 9:11].sum(axis=1)
    eq = (sC == sP[None, :]) & (sP == sPp)[None, :]
    IIo = II & ~F0
    T = IIo & eq
    Sp = IIo & ~eq
    S = Sp & ~Np
    W = III & ~(F0 | Np)
    out0 = ALL & ~F0
    cover = not (out0 & ~(T | S | W | Np)).any()
    WC = W.reshape(2048, 16, 128).any(axis=1)
    XW = int(WC.sum())
    Z = zset(C, n, 11)
    WinZ = not (WC & ~Z).any()
    NA = nprime(C + P, n, 11)
    NA2 = nprime(C + Pp, n, 11)
    res = dict(total=int(ALL.sum()), F0=int(F0.sum()), out0=int(out0.sum()), T=int(T.sum()), Sp=int(Sp.sum()), S=int(S.sum()),
               W=int(W.sum()), Np=int(Np.sum()), XW=XW, Z=int(Z.sum()), NA=int(NA.sum()), NA2=int(NA2.sum()),
               cover=cover, WinZ=WinZ, j0=j0,
               TS=int((T & S).sum()), TW=int((T & W).sum()), TN=int((T & Np).sum()), SW=int((S & W).sum()), WN=int((W & Np).sum()))
    # the 3-split of C
    j1 = j0 + 1
    while n % 3 ** j1 == 0 and len(set(c % 3 ** j1 for c in C)) == 1:
        j1 += 1
    cc = {}
    for c in C:
        cc[c % 3 ** j1] = cc.get(c % 3 ** j1, 0) + 1
    res['split18'] = tuple(sorted(cc.values(), reverse=True))
    return res


def case_of(B, n):
    """'alpha', 'beta', 'beta1', 'gamma', 'delta' under (6,4,4,4,4); 'heavy'+list for the nine other lists; 'notheavy'."""
    fs = five_structure(B, n)
    if fs is None:
        return 'notheavy', None
    i, sizes, classes = fs
    if any(s % 2 for s in sizes):
        return 'notheavy', sizes
    if sizes != [6, 4, 4, 4, 4]:
        return 'heavy' + ''.join(str(s) for s in sizes), sizes
    def cl(t):
        for k, v in enumerate(classes):
            if t in v:
                return k, len(v)
    a = [cl(t) for t in (18, 19, 20, 21)]
    if a[0][0] != a[1][0] or a[2][0] != a[3][0]:
        return 'delta', sizes
    p, q = a[0], a[2]
    if p[1] == 6 and q[1] == 6:
        return 'beta', sizes
    if p[1] == 6 or q[1] == 6:
        return 'beta1', sizes
    if p[0] == q[0]:
        return 'alpha', sizes
    return 'gamma', sizes


BOUND_S = dict(alpha=2048, beta=1156, beta1=258, gamma=256, delta=280)


def check(B, n, res=None):
    """the clauses of Lemma H22 and Theorem R22 for one multiset; returns (case, res, list of failures)."""
    if res is None:
        res = pieces(B, n)
    case, sizes = case_of(B, n)
    fails = []
    if not res['cover']:
        fails.append('cover')
    if res['T'] != 87516:
        fails.append('T')
    if res['F0'] != 705432:
        fails.append('F0')
    if not res['WinZ'] or res['XW'] > res['Z']:
        fails.append('W in Z')
    if res['W'] > 4 * res['XW']:
        fails.append('W<=4XW')
    if res['out0'] > 131498:
        fails.append('RECORD BEATEN')
    if res['Np'] > 8206:
        fails.append('N22')
    if res['Z'] > 8528:
        fails.append('Z18 8528')
    if res['S'] > 2180:
        fails.append('S 2180')
    if case in BOUND_S:
        if res['S'] > BOUND_S[case]:
            fails.append('H22 S ' + case)
        if 4 * (res['XW'] - 8432) + res['S'] > 2048:
            fails.append('trade')
        if case == 'alpha':
            if res['Z'] > 8432:
                fails.append('H22a Z')
            lim = {(14, 2, 2): 8334, (10, 4, 4): 8330, (8, 6, 4): 8304, (6, 6, 6): 8432}.get(res['split18'], 8412)
            if res['Z'] > lim:
                fails.append('H22a Z by split')
        else:
            if 4 * (res['XW'] - 8432) + res['S'] > 1540:
                fails.append('trade 1540')
            if res['out0'] > 130990:
                fails.append('R22 ii 130990')
    elif case.startswith('heavy'):
        if res['out0'] > 131390:
            fails.append('R22 iii')
        if res['S'] > 2048:
            fails.append('R22 iii S')
        if res['Np'] > 7714:
            fails.append('N22 b 7714')
    else:
        if res['out0'] > 131306:
            fails.append('R22 iv')
        if res['Np'] > 7498:
            fails.append('NH 7498')
    return case, res, fails
