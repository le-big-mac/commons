# zc.py -- referee's own counter, written from the definitions of the text (not from the author's code).
# A signing eps of the multiset C on Z_n is bad at d (d | n) iff sum_b eps_b zeta^b = 0 for zeta of order d.
# Exact test: Z[x]/(Phi_d) = tensor of Z[x]/(Phi_q) over the prime powers q || d; for q = p^k the kernel of
# Z[Z_q] -> Z[zeta_q] is the set of functions constant on the cosets of the subgroup of order p, so
# f -> (f(r) - f(r mod q/p))_{r >= q/p} is an exact coordinate map.  Each element b gets an integer vector w_b(d);
# eps is bad at d iff sum eps_b w_b(d) = 0 (integers, exact).  A 64-bit random hash only pre-selects candidates;
# every candidate is then checked exactly.
import numpy as np
from functools import lru_cache

RNG = np.random.default_rng(20261201)

def factorize(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

@lru_cache(None)
def divisors(n):
    ds = [1]
    for p, k in factorize(n).items():
        ds = [d * p ** j for d in ds for j in range(k + 1)]
    return tuple(sorted(ds))

@lru_cache(None)
def Rq(p, k):
    q = p ** k; h = q // p
    M = np.zeros((q, q - h), dtype=np.int64)
    for r in range(q):
        if r >= h: M[r, r - h] = 1
        else:
            for j in range(1, p): M[r, r + j * h - h] = -1
    return M

@lru_cache(None)
def rowvec(b, d):
    v = np.ones(1, dtype=np.int64)
    for p, k in factorize(d).items():
        v = np.kron(v, Rq(p, k)[b % p ** k])
    return v

def bad_at(elems, d):
    """boolean array over the signings with eps_0 = +1 (index bit b-1 set <=> eps_b = -1)"""
    m = len(elems)
    W = np.array([rowvec(b % d, d) for b in elems])
    Wu = np.unique(W, axis=1)
    r = RNG.integers(-2 ** 62, 2 ** 62, size=Wu.shape[1], dtype=np.int64)
    h = Wu @ r
    s = np.array([h[0]], dtype=np.int64)
    for b in range(1, m):
        s = np.concatenate((s + h[b], s - h[b]))
    cand = np.flatnonzero(s == 0)
    if len(cand):
        bits = (cand[:, None] >> np.arange(m - 1)[None, :]) & 1
        signs = np.concatenate((np.ones((len(cand), 1), dtype=np.int64), 1 - 2 * bits), axis=1)
        ok = ~np.any(signs @ Wu, axis=1)
        cand = cand[ok]
    out = np.zeros(1 << (m - 1), dtype=bool)
    out[cand] = True
    return out

def sums_on(m, idx):
    """sum of the signs on the index set idx, for all signings with eps_0 = +1"""
    ind = [1 if b in idx else 0 for b in range(m)]
    s = np.array([ind[0]], dtype=np.int16)
    for b in range(1, m):
        s = np.concatenate((s + ind[b], s - ind[b]))
    return s

def split3(C, n):
    k3 = 0; t = n
    while t % 3 == 0: t //= 3; k3 += 1
    for j in range(1, k3 + 1):
        cl = {}
        for i, c in enumerate(C): cl.setdefault(c % 3 ** j, []).append(i)
        if len(cl) > 1:
            classes = sorted(cl.values(), key=lambda v: (-len(v), v))
            return j, classes, k3, t
    return None, [list(range(len(C)))], k3, t

def nprime(U, mm, sets=False):
    """|N'(U)|: signings outside sum 0 that are bad at some divisor of mm (mm prime to 3)"""
    U = list(U)
    if len(U) < 2: return 0
    F0 = bad_at(U, 1)
    N = np.zeros_like(F0)
    per = {}
    for e in divisors(mm):
        if e == 1: continue
        b = bad_at(U, e) & ~F0
        per[e] = b
        N |= b
    if sets: return 2 * int(N.sum()), N, per
    return 2 * int(N.sum())

def analyse(C, n, full=False):
    C = [c % n for c in C]
    m = len(C)
    j1, classes, k3, mm = split3(C, n)
    es = divisors(mm)
    bad = {d: bad_at(C, d) for d in divisors(n)}
    F0 = bad[1]
    z = lambda: np.zeros_like(F0)
    N = z()
    for e in es: N |= bad[e]
    Np = N & ~F0
    Zlow, ZII, ZIII, II, III = z(), z(), z(), z(), z()
    for e in es:
        nodiv = z()
        for g in divisors(e): nodiv |= bad[g]
        nodiv = ~nodiv
        for j in range(1, k3 + 1):
            w = bad[3 ** j * e] & nodiv
            if j1 is None or j < j1: Zlow |= w
            elif j == j1: ZII |= w; II |= bad[3 ** j * e]
            else: ZIII |= w; III |= bad[3 ** j * e]
    Z = Zlow | ZII | ZIII
    allbad = z()
    for d in bad: allbad |= bad[d]
    res = dict(n=n, m=m, j1=j1, split=tuple(len(c) for c in classes), Z=2 * int(Z.sum()), Zlow=2 * int(Zlow.sum()),
               ZII=2 * int(ZII.sum()), ZIII=2 * int(ZIII.sum()), II_noF0=2 * int((II & ~F0).sum()),
               III_noF0=2 * int((III & ~F0).sum()), F0=2 * int(F0.sum()), Np=2 * int(Np.sum()),
               bad=2 * int(allbad.sum()), bad_noF0=2 * int((allbad & ~F0).sum()),
               Z_and_Np=2 * int((Z & Np).sum()), bad_minus_F0_Np=2 * int((allbad & ~F0 & ~Np).sum()))
    if len(classes) == 3:
        cs = [sums_on(m, set(c)) for c in classes]
        eq = (cs[0] == cs[1]) & (cs[1] == cs[2])
        E = eq & (cs[0] != 0)
        Sp = II & ~F0 & ~eq
        res.update(E=2 * int(E.sum()), E_in_Z=2 * int((E & Z).sum()), Sp=2 * int(Sp.sum()),
                   sC=2 * int((Sp & ZII).sum()), ZII_not_E_Sp=2 * int((ZII & ~E & ~Sp).sum()),
                   Z_not_cover=2 * int((Z & ~(E | (Sp & ZII) | ZIII)).sum()))
        res['classes'] = classes
        if full:
            res['_sets'] = dict(Z=Z, ZII=ZII, ZIII=ZIII, Sp=Sp, E=E, F0=F0, Np=Np, II=II, III=III, cs=cs, bad=bad)
    elif full:
        res['classes'] = classes
        res['_sets'] = dict(Z=Z, ZII=ZII, ZIII=ZIII, F0=F0, Np=Np, II=II, III=III, bad=bad)
    else:
        res['classes'] = classes
    return res

if __name__ == '__main__':
    import sys, time
    t0 = time.time()
    tests = [
        ("text: 8468 on Z_405", 405, [16, 86, 93, 97, 113, 140, 140, 141, 160, 160, 167, 174, 194, 222, 223, 304, 315, 315]),
        ("text: Remark 13 on Z_231", 231, [0, 7, 11, 33, 35, 42, 55, 70, 77, 105, 133, 140, 168, 175, 176, 198, 203, 220]),
        ("text: (6,6,6) search, 8464 on Z_2835", 2835, [822, 822, 1355, 1355, 1463, 1463, 1519, 1519, 1571, 2004, 2004, 2347, 2347, 2381, 2502, 2502, 2689, 2689]),
    ]
    for name, n, C in tests:
        r = analyse(C, n)
        r.pop('classes')
        print(name, '|', r, flush=True)
    print('seconds', round(time.time() - t0, 1))
