"""Referee's library (written from the definitions; shares no code with the author's programs).

bad at d:  sum_b eps_b zeta^b = 0 for the primitive d-th roots zeta.
Exact test: Q(zeta_d) is the tensor product of the Q(zeta_q), q the prime powers of d; the element b goes to the
tensor product of the vectors u_q(b) = (x^(b mod q) mod Phi_q(x)).  With V the matrix of these vectors,
eps V = 0  <=>  eps G = 0,  G = V V^T, and G is the entrywise product of the small Gram matrices of the u_q.
All signings: a random integer combination of the columns of G is summed by doubling (a necessary condition),
and every candidate is then verified exactly by eps G = 0.
Index convention: bit k of the index is 1  <=>  eps_k = -1.
"""
import numpy as np, random
from functools import lru_cache


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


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


@lru_cache(maxsize=None)
def uvec(p, a):
    """rows r = 0..q-1: coefficients of x^r mod Phi_q, q = p^a; Phi_q = 1 + y + ... + y^(p-1), y = x^(p^(a-1))."""
    q = p ** a
    s = p ** (a - 1)
    ph = (p - 1) * s
    R = np.zeros((q, ph), dtype=np.int64)
    cur = np.zeros(ph, dtype=np.int64)
    cur[0] = 1
    low = np.zeros(ph, dtype=np.int64)
    for t in range(p - 1):
        low[t * s] = 1          # Phi_q = x^ph + sum_{t<p-1} x^(t s)
    for r in range(q):
        R[r] = cur
        top = cur[ph - 1]
        nxt = np.zeros(ph, dtype=np.int64)
        nxt[1:] = cur[:-1]
        nxt -= top * low
        cur = nxt
    return R


def gram(C, d):
    m = len(C)
    G = np.ones((m, m), dtype=np.int64)
    for p, a in factor(d).items():
        q = p ** a
        U = uvec(p, a)[[c % q for c in C]]
        G = G * (U @ U.T)
    return G


_rng = random.Random(20261201)


def bad_at(C, d):
    """boolean array over all 2^m signings: bad at d"""
    m = len(C)
    G = gram(C, d)
    w = np.array([_rng.randrange(1, 1 << 16) for _ in range(m)], dtype=np.int64)
    h = G @ w
    sums = np.zeros(1, dtype=np.int64)
    for k in range(m):
        sums = np.concatenate((sums + h[k], sums - h[k]))
    cand = np.flatnonzero(sums == 0)
    bad = np.zeros(1 << m, dtype=bool)
    if len(cand):
        for i in range(0, len(cand), 20000):
            cc = cand[i:i + 20000]
            signs = 1 - 2 * ((cc[:, None] >> np.arange(m)[None, :]) & 1)
            ok = ~((signs @ G).any(axis=1))
            bad[cc[ok]] = True
    return bad


def allbad(C, n):
    return {d: bad_at(C, d) for d in divisors(n)}


def sumarr(m, idx):
    """sum of the signs over the positions idx, for all 2^m signings"""
    s = np.zeros(1, dtype=np.int16)
    st = set(idx)
    for k in range(m):
        h = 1 if k in st else 0
        s = np.concatenate((s + h, s - h))
    return s


def v3(d):
    j = 0
    while d % 3 == 0:
        d //= 3
        j += 1
    return j


def split3(C, n):
    """(j1, list of classes as lists of positions) or (None, [all]) for the 3-split (m)"""
    J = v3(n)
    for j in range(1, J + 1):
        cl = {}
        for k, c in enumerate(C):
            cl.setdefault(c % 3 ** j, []).append(k)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda t: (-len(t), t))
    return None, [list(range(len(C)))]


def analyse(C, n, want_sets=False):
    """everything from the definitions, for a multiset C on Z_n (n odd)"""
    m = len(C)
    bad = allbad(C, n)
    N = 1 << m
    tot = sumarr(m, range(m))
    F0 = bad[1]
    assert (F0 == (tot == 0)).all()
    BAD = np.zeros(N, bool)
    Nn = np.zeros(N, bool)
    for d, b in bad.items():
        BAD |= b
        if d % 3:
            Nn |= b
    Np = Nn & ~F0
    j1, classes = split3(C, n)
    r = {'split': tuple(len(c) for c in classes), 'j1': j1, 'Bad': int(BAD.sum()), 'Bad-F0': int((BAD & ~F0).sum()),
         'Np': int(Np.sum())}
    # Z(C): bad at some 3^j e, j >= 1, 3 not | e, and at no divisor of e
    Z = np.zeros(N, bool)
    ZII = np.zeros(N, bool)
    ZIII = np.zeros(N, bool)
    Zlow = np.zeros(N, bool)
    II = np.zeros(N, bool)
    III = np.zeros(N, bool)
    es = [e for e in bad if e % 3]
    for e in es:
        anydiv = np.zeros(N, bool)
        for g in es:
            if e % g == 0:
                anydiv |= bad[g]
        j = 1
        while (3 ** j * e) in bad:
            w = bad[3 ** j * e] & ~anydiv
            Z |= w
            if j1 is not None and j == j1:
                ZII |= w
            elif j1 is not None and j > j1:
                ZIII |= w
            else:
                Zlow |= w
            j += 1
    if j1 is not None:
        for d, b in bad.items():
            if v3(d) == j1:
                II |= b
            elif v3(d) > j1:
                III |= b
    r['Z'] = int(Z.sum())
    r['ZII'] = int(ZII.sum())
    r['ZIII'] = int(ZIII.sum())
    r['Zlow'] = int(Zlow.sum())
    r['III-F0'] = int((III & ~F0).sum())
    r['Z&Np'] = int((Z & Np).sum())
    r['Bad-F0-Np'] = int((BAD & ~F0 & ~Np).sum())
    # Lemma 1
    r['L1a'] = bool((Z == (ZII | ZIII)).all()) and not Zlow.any() and not (Z & F0).any()
    r['L1c'] = not (BAD & ~F0 & ~Np & ~Z).any()
    if len(classes) == 3:
        cs = [sumarr(m, c) for c in classes]
        eq = (cs[0] == cs[1]) & (cs[1] == cs[2])
        E = eq & (cs[0] != 0)
        Sp = II & ~F0 & ~eq
        r['E'] = int(E.sum())
        r['Z&E'] = int((Z & E).sum())
        r['Sp'] = int(Sp.sum())
        r['s'] = int((Sp & ZII).sum())
        r['L1b'] = not (Z & ~(E | (Sp & ZII) | ZIII)).any()
        r['ZIIIonly'] = int((ZIII & ~E & ~(Sp & ZII)).sum())
        if want_sets:
            r['_Sp'] = Sp
            r['_cs'] = cs
    elif len(classes) == 2:
        r['L1b'] = not ZII.any()
    else:
        r['L1b'] = not Z.any()
    if want_sets:
        r['_Z'] = Z
        r['_bad'] = bad
        r['_Np'] = Np
        r['_tot'] = tot
    return r


def nprime(U, n):
    """N'(U) for a multiset U at the divisors of n prime to 3: returns (indices, sums, bad dict over e)"""
    m = len(U)
    e0 = n
    while e0 % 3 == 0:
        e0 //= 3
    bad = {e: bad_at(U, e) for e in divisors(e0)}
    tot = sumarr(m, range(m))
    Nn = np.zeros(1 << m, bool)
    for b in bad.values():
        Nn |= b
    Np = Nn & (tot != 0)
    idx = np.flatnonzero(Np)
    return idx, tot[idx], bad


def five_free(U, n):
    """every signing of N'(U) is bad at some e > 1 prime to 15"""
    idx, sums, bad = nprime(U, n)
    if not len(idx):
        return True, 0
    ok = np.zeros(len(idx), bool)
    for e, b in bad.items():
        if e > 1 and e % 5:
            ok |= b[idx]
    return bool(ok.all()), len(idx)


def crt(res, mods):
    """res[i] mod mods[i], pairwise coprime"""
    x, M = 0, 1
    for r, q in zip(res, mods):
        # solve x + M t = r mod q
        t = ((r - x) * pow(M, -1, q)) % q
        x += M * t
        M *= q
    return x % M


def selftest():
    import cmath, itertools
    rnd = random.Random(5)
    for n in (15, 21, 35, 45, 63, 75, 105, 147, 225, 315):
        for _ in range(6):
            m = rnd.randrange(3, 9)
            C = [rnd.randrange(n) if rnd.random() < .5 else rnd.choice([0, n // 3, 2 * n // 3, n // 5 if n % 5 == 0 else 1, 7]) for _ in range(m)]
            bad = allbad(C, n)
            for d in divisors(n):
                z = cmath.exp(2j * cmath.pi / d)
                for s in range(1 << m):
                    val = sum((1 - 2 * ((s >> k) & 1)) * z ** (C[k] % d) for k in range(m))
                    assert (abs(val) < 1e-9) == bool(bad[d][s]), (n, C, d, s, val)
    print('selftest: the exact test agrees with a floating-point evaluation on', 10 * 6, 'small multisets, every divisor, every signing')


if __name__ == '__main__':
    selftest()
