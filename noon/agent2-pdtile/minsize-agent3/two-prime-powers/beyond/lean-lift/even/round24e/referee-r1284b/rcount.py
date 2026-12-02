# rcount.py -- the referee's own exact counter (written from the text's definitions; no routine of the author's).
# A signing eps of a multiset B on Z_n is bad at d (d | n) iff  sum_b eps_b zeta_d^b = 0.
# Exact criterion used here: Z[zeta_d] = tensor product over the prime powers q || d of Z[zeta_q], with the power basis
# 1, x, ..., x^(phi(q)-1) of each factor (Phi_q(x) = 1 + x^(q/p) + ... + x^((p-1)q/p)); zeta_d^b is the tensor product of
# zeta_q^(b*u_q), u_q = (d/q)^(-1) mod q.  The sum is 0 iff the integer vector sum_b eps_b v(b) is 0 in Z^phi(d).
# All 2^m signings are met in two halves (rows of half sums matched exactly, as byte strings).
import sys, math, time
import numpy as np
from math import comb


def factor(n):
    f = {}
    p = 3
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 2
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [x * p ** k for x in ds for k in range(a + 1)]
    return sorted(ds)


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


_pp = {}


def ppvec(p, a, t):
    key = (p, a, t)
    v = _pp.get(key)
    if v is None:
        ph = (p - 1) * p ** (a - 1)
        v = np.zeros(ph, dtype=np.int8)
        if t < ph:
            v[t] = 1
        else:
            s = t - ph
            v[s::p ** (a - 1)] = -1
        _pp[key] = v
    return v


def rootmatrix(res, d):
    """rows: the integer vectors of zeta_d^r for r in res; zero columns and repeated columns removed"""
    fd = factor(d)
    us = [(p, a, p ** a, pow(d // p ** a, -1, p ** a)) for p, a in fd.items()]
    cache = {}
    rows = []
    for r in res:
        r %= d
        v = cache.get(r)
        if v is None:
            v = np.ones(1, dtype=np.int8)
            for p, a, q, u in us:
                v = np.kron(v, ppvec(p, a, (r * u) % q))
            cache[r] = v
        rows.append(v)
    V = np.stack(rows)
    V = V[:, V.any(axis=0)]
    if V.shape[1] > 1:
        V = np.unique(V, axis=1)
    return V


_sm = {}


def signmat(k):
    S = _sm.get(k)
    if S is None:
        idx = np.arange(1 << k)
        S = (1 - 2 * ((idx[:, None] >> np.arange(k)) & 1)).astype(np.float32)   # bit i set: sign -1 on element i
        _sm[k] = S
    return S


def halfsums(U):
    k, u = U.shape
    S = signmat(k)
    H = np.empty((1 << k, u), dtype=np.int8)
    step = 2048
    Uf = U.astype(np.float32)
    for c in range(0, u, step):
        H[:, c:c + step] = np.rint(S @ Uf[:, c:c + step]).astype(np.int8)
    return H


def matches(U, k1):
    """groups (I1, I2): the signings (i1, i2) of the two halves whose vector sum is 0"""
    H1 = halfsums(U[:k1])
    H2 = halfsums(U[k1:])
    np.negative(H2, out=H2)
    d1 = {}
    for i in range(H1.shape[0]):
        d1.setdefault(H1[i].tobytes(), []).append(i)
    d2 = {}
    for j in range(H2.shape[0]):
        key = H2[j].tobytes()
        if key in d1:
            d2.setdefault(key, []).append(j)
    return [(np.array(d1[key], dtype=np.int64), np.array(js, dtype=np.int64)) for key, js in d2.items()]


def badset(res, d):
    """boolean array over the 2^m signings of res: bad at d (index bit i set = sign -1 on element i)"""
    m = len(res)
    k1 = m // 2
    U = rootmatrix(res, d)
    out = np.zeros(1 << m, dtype=bool)
    for I1, I2 in matches(U, k1):
        out[(I1[:, None] + (I2[None, :] << k1)).ravel()] = True
    return out


def popc(a):
    a = np.asarray(a)
    c = np.zeros(a.shape, dtype=np.int64)
    x = a.copy()
    while x.any():
        c += x & 1
        x >>= 1
    return c


def split3(n, B):
    """split level j0 and the classes modulo 3^j0, largest first"""
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for b in B:
            cl.setdefault(b % 3 ** j, []).append(b)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
    return None, [list(B)]


def pieces(n, B, want_pi=True, verbose=False):
    """all 2^24 signings of a multiset of the row (12,8,4); returns a dict of exact counts and a list of failures"""
    fails = []
    j0, cls = split3(n, B)
    assert j0 is not None and [len(c) for c in cls] == [12, 8, 4], ("not of the row", j0, [len(c) for c in cls])
    X, Y, Z = cls
    res = X + Y + Z
    divs = divisors(n)
    N = 1 << 24
    flags = np.zeros(N, dtype=np.uint8)
    first = {}
    atd = {}
    for d in divs:
        v = v3(d)
        if d == 1:
            bit = 16
        elif v == 0:
            bit = 1
        elif v < j0:
            bit = 8
        elif v == j0:
            bit = 2
        else:
            bit = 4
        U = rootmatrix(res, d)
        new = 0
        tot = 0
        for I1, I2 in matches(U, 12):
            idx = (I1[:, None] + (I2[None, :] << 12)).ravel()
            f = flags[idx]
            new += int((f == 0).sum())
            tot += idx.size
            flags[idx] = f | bit
        atd[d] = tot
        if new:
            first[d] = new
    i1 = np.arange(4096)
    sx = (12 - 2 * popc(i1)).astype(np.int8)
    sy = (8 - 2 * popc(i1 & 255)).astype(np.int8)
    sz = (4 - 2 * popc(i1 >> 8)).astype(np.int8)
    SX = np.tile(sx, 4096)
    SY = np.repeat(sy, 4096)
    SZ = np.repeat(sz, 4096)
    F0 = (SX.astype(np.int16) + SY + SZ) == 0
    if not np.array_equal((flags & 16) != 0, F0):
        fails.append("bad at 1 is not sum 0")
    bad = flags != 0
    low = (flags & 8) != 0
    if (low & ~F0 & ((flags & 1) == 0)).any():
        fails.append("Lemma T, first case: bad at d with 0 < v_3(d) < j_0 and not bad at a divisor prime to 3")
    Np = ((flags & 1) != 0) & ~F0
    eq3 = (SX == SY) & (SY == SZ)
    E = eq3 & (SX != 0)
    II = (flags & 2) != 0
    if (E & ~II).any():
        fails.append("E not inside II")
    Sp = II & ~F0 & ~eq3
    S_X = Sp & (SY == SZ)
    S_Y = Sp & (SX == SZ) & (SY != SZ)
    S_ZD = Sp & (SZ != SX) & (SZ != SY)
    if int(S_X.sum()) + int(S_Y.sum()) + int(S_ZD.sum()) != int(Sp.sum()) or (S_X & S_Y).any() or (S_X & S_ZD).any() or (S_Y & S_ZD).any():
        fails.append("S_X, S_Y, S_ZD are not a partition of S'")
    IIIo = ((flags & 4) != 0) & ~F0 & ~Np
    cover = E | Sp | IIIo | Np
    if not np.array_equal(cover, bad & ~F0):
        fails.append("Bad minus F_0 is not E u S' u III° u N'")
    R = dict(n=n, j0=j0, X=X, Y=Y, Z=Z, total=int(bad.sum()), F0=int(F0.sum()), out=int((bad & ~F0).sum()),
             E=int(E.sum()), Sp=int(Sp.sum()), S_X=int(S_X.sum()), S_Y=int(S_Y.sum()), S_ZD=int(S_ZD.sum()),
             IIIo=int(IIIo.sum()), Np=int(Np.sum()), SpNp=int((Sp & Np).sum()), ENp=int((E & Np).sum()),
             SpuNp=int((Sp | Np).sum()), IIIout=int((((flags & 4) != 0) & ~F0).sum()), first=first, atd=atd)
    if R['E'] != 382536:
        fails.append("|E| is not 382536")
    if R['F0'] != 2704156:
        fails.append("|F_0| is not 2704156")
    # bounds of the statements
    if R['Np'] > 30928:
        fails.append("|N'(B)| > 30928")
    if R['S_ZD'] > 544:
        fails.append("|S_ZD| > 544")
    if R['S_X'] > 9520:
        fails.append("|S_X| > 9520")
    if R['S_Y'] > 6336:
        fails.append("|S_Y| > 6336")
    if R['out'] > 496776:
        fails.append("more than 496776 outside F_0")
    # ---- the unions of two classes: N'(X u Z) and N'(Y u Z), formed on the unions alone
    m3 = n
    while m3 % 3 == 0:
        m3 //= 3
    es = [e for e in divisors(m3) if e > 1]
    A = X + Z
    nA = np.zeros(1 << 16, dtype=bool)
    for e in es:
        nA |= badset(A, e)
    ia = np.arange(1 << 16)
    sA = 16 - 2 * popc(ia)
    nA &= (sA != 0)
    tauA = -(4 - 2 * popc(ia >> 12))
    wA = np.array([comb(8, (8 + int(t)) // 2) for t in tauA])
    Wt = int(wA[nA].sum())
    R['NpA'] = int(nA.sum())
    R['Wt'] = Wt
    YZ = Y + Z
    nYZ = np.zeros(1 << 12, dtype=bool)
    n5 = np.zeros(1 << 12, dtype=bool)      # bad at a pure power of 5
    for e in es:
        b = badset(YZ, e)
        nYZ |= b
        if set(factor(e)) == {5}:
            n5 |= b
    iy = np.arange(1 << 12)
    sYZ = 12 - 2 * popc(iy)
    nYZ &= (sYZ != 0)
    n5 &= (sYZ != 0)
    tauY = -(4 - 2 * popc(iy >> 8))
    wY = np.array([comb(12, (12 + int(t)) // 2) for t in tauY])
    WY = int(wY[nYZ].sum())
    R['NpYZ'] = int(nYZ.sum())
    R['WY'] = WY
    R['N5YZ'] = int(n5.sum())
    if R['NpA'] > 136:
        fails.append("|N'(X u Z)| > 136")
    if R['NpYZ'] not in (0, 4, 6, 8):
        fails.append("|N'(Y u Z)| not 0, 4, 6, 8")
    if (np.abs(sYZ[n5]) != 10).any():
        fails.append("a signing of Y u Z outside F_0, bad at a power of 5, has a sum other than +-10")
    if R['NpYZ'] == 8 and ((np.abs(sYZ[nYZ]) != 10).any() or (tauY[nYZ] == 0).any()):
        fails.append("|N'(Y u Z)| = 8 with a sum other than +-10 or tau = 0")
    if R['NpYZ'] <= 6 and WY > 5544:
        fails.append("W_Y > 5544 with |N'(Y u Z)| <= 6")
    if WY > 6336:
        fails.append("W_Y > 6336")
    if R['S_Y'] > WY:
        fails.append("|S_Y| > W_Y")
    if R['S_X'] > Wt:
        fails.append("|S_X| > Wt(X u Z)")
    if Wt > 7728:
        fails.append("NOTE Wt > 7728" if Wt <= 8260 else "Wt > 8260")
    # as sets: eps in S_X u S_ZD gives (eps|X, -eps|Z) in N'(X u Z); eps in S_Y u S_ZD gives (eps|Y, -eps|Z) in N'(Y u Z)
    for name, S in (("S_X", S_X), ("S_ZD", S_ZD)):
        idx = np.nonzero(S)[0]
        a = (idx & 4095) + (((~(idx >> 20)) & 15) << 12)
        if not nA[a].all():
            fails.append("a signing of %s whose (eps|X, -eps|Z) is not in N'(X u Z)" % name)
    for name, S in (("S_Y", S_Y), ("S_ZD", S_ZD)):
        idx = np.nonzero(S)[0]
        a = ((idx >> 12) & 255) + (((~(idx >> 20)) & 15) << 8)
        if not nYZ[a].all():
            fails.append("a signing of %s whose (eps|Y, -eps|Z) is not in N'(Y u Z)" % name)
    # S_ZD by its two parts: number of pairs (theta_1, theta_2) with the parts on Z opposite to one eps|Z
    # ---- Pi(X, Y) on the two classes alone
    if want_pi:
        bx = {}
        by = {}
        for d in divs:
            bx[d] = badset(X, d)
            by[d] = badset(Y, d)
        Pi = np.zeros((4096, 256), dtype=bool)
        for d in divs:
            v = v3(d)
            if v == 0:
                continue
            e = d // 3 ** v
            Pi |= np.outer(bx[d], by[d]) & ~np.outer(bx[e], by[e])
        sxx = 12 - 2 * popc(np.arange(4096))
        syy = 8 - 2 * popc(np.arange(256))
        Pi &= (sxx[:, None] + syy[None, :]) != 0
        R['Pi'] = int(Pi.sum())
        idx = np.nonzero(IIIo)[0]
        eta = idx & 4095
        kap = (idx >> 12) & 255
        if (SZ[idx] != 0).any():
            fails.append("a signing of III° whose part on Z has not sum 0")
        if not Pi[eta, kap].all():
            fails.append("a signing of III° whose parts on X, Y are not a pair of Pi(X, Y)")
        R['pairsIII'] = int(np.unique(eta * 256 + kap).size)
        if R['IIIo'] > 6 * R['Pi']:
            fails.append("|III°| > 6 |Pi|")
        if R['Pi'] > 11152:
            fails.append("|Pi| > 11152")
        NpX = np.zeros(4096, dtype=bool)
        for e in es:
            NpX |= bx[e]
        NpX &= sxx != 0
        R['NpX'] = int(NpX.sum())
        if R['NpX'] == 0 and R['Pi'] > 10988:
            fails.append("|Pi| > 10988 with N'(X) empty")
        if R['IIIo'] > 66912:
            fails.append("|III°| > 66912")
    R['fails'] = fails
    return R


def line(R):
    s = ("Z_%d: total %d; outside F_0 %d; E %d, S' %d = %d + %d + %d (S_X, S_Y, S_ZD), III° %d, N' %d; S' in N' %d, E in N' %d; "
         "Wt(XuZ) %d with |N'(XuZ)| %d; W_Y %d with |N'(YuZ)| %d"
         % (R['n'], R['total'], R['out'], R['E'], R['Sp'], R['S_X'], R['S_Y'], R['S_ZD'], R['IIIo'], R['Np'], R['SpNp'], R['ENp'],
            R['Wt'], R['NpA'], R['WY'], R['NpYZ']))
    if 'Pi' in R:
        s += "; |Pi| %d, 6|Pi| %d, pairs from III° %d, |N'(X)| %d" % (R['Pi'], 6 * R['Pi'], R['pairsIII'], R['NpX'])
    s += "; FAILS: %s" % (R['fails'] if R['fails'] else "none")
    return s


def parse_spec(spec):
    """'8505:731*2,1216*2,...' -> (n, list)"""
    n, rest = spec.split(':')
    B = []
    for t in rest.split(','):
        r, k = t.split('*')
        B += [int(r)] * int(k)
    return int(n), B


if __name__ == '__main__':
    t0 = time.time()
    for spec in sys.argv[1:]:
        n, B = parse_spec(spec)
        R = pieces(n, B)
        print(line(R))
        print("   first bad at: " + ", ".join("%d: %d" % (d, c) for d, c in sorted(R['first'].items())))
        print("   [%d s]" % (time.time() - t0), flush=True)
