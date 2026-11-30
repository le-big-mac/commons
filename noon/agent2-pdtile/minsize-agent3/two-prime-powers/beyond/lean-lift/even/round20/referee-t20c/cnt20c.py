# Referee's exact counter, from the definition: all 2^20 signings, every divisor of n,
# exact integer arithmetic in Z[zeta_d] (tensor basis of the prime-power cyclotomic rings).
# A signing is the pair (i, j): i the signs of the first ten elements, j of the last ten.
import numpy as np
from math import comb

def factorize(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, k in factorize(n).items():
        ds = [d * p ** i for d in ds for i in range(k + 1)]
    return sorted(ds)

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k

_q = {}
def qvecs(p, k):
    if (p, k) in _q: return _q[(p, k)]
    q = p ** k; m = q // p; phi = (p - 1) * m
    Mx = np.zeros((q, phi), dtype=np.int16)
    for r in range(q):
        if r < phi: Mx[r, r] = 1
        else:
            s = r - phi
            for t in range(p - 1): Mx[r, t * m + s] = -1
    _q[(p, k)] = Mx
    return Mx

_dv = {}
def dvec(d, b):
    key = (d, b % d)
    v = _dv.get(key)
    if v is None:
        v = np.ones(1, dtype=np.int16)
        for p, k in factorize(d).items():
            v = np.kron(v, qvecs(p, k)[b % (p ** k)])
        if len(_dv) > 200000: _dv.clear()
        _dv[key] = v
    return v

def signs(h):
    idx = np.arange(1 << h)
    return (1 - 2 * ((idx[:, None] >> np.arange(h)[None, :]) & 1)).astype(np.int16)

_SG = {}
def SG(h):
    if h not in _SG: _SG[h] = signs(h)
    return _SG[h]

def badmask(B, d):
    """boolean (2^h1, 2^h2): the signings of B whose sum vanishes at the primitive d-th roots"""
    m = len(B); h1 = m // 2; h2 = m - h1
    V = np.array([dvec(d, b) for b in B], dtype=np.int16)
    A = np.ascontiguousarray(SG(h1) @ V[:h1]); Bm = np.ascontiguousarray(-(SG(h2) @ V[h1:]))
    ids = {}
    ia = np.empty(len(A), dtype=np.int32)
    for i in range(len(A)):
        ia[i] = ids.setdefault(A[i].tobytes(), len(ids))
    ib = np.array([ids.get(Bm[j].tobytes(), -1) for j in range(len(Bm))], dtype=np.int32)
    return ia[:, None] == ib[None, :]

def split(B, n):
    """(j0, classes): the first level of 3 at which B meets more than one class; classes as lists of indices"""
    k = v3(n)
    for j in range(1, k + 1):
        res = {}
        for t, b in enumerate(B): res.setdefault(b % 3 ** j, []).append(t)
        if len(res) > 1:
            return j, sorted(res.values(), key=lambda c: (-len(c), c))
    return None, [list(range(len(B)))]

def classsum(B, cls):
    m = len(B); h1 = m // 2; h2 = m - h1
    ind = np.zeros(m, dtype=np.int16); ind[cls] = 1
    return (SG(h1) @ ind[:h1])[:, None] + (SG(h2) @ ind[h1:])[None, :]

def count_bad(B, n):
    """the number of bad signings (all divisors), exact"""
    tot = None
    for d in divisors(n):
        mk = badmask(B, d)
        tot = mk if tot is None else (tot | mk)
    return int(tot.sum())

def pieces(B, n, want=('N', 'II', 'III')):
    """exact pieces of the bad signings of B on Z_n by the first split"""
    m = len(B)
    j0, classes = split(B, n)
    sizes = tuple(len(c) for c in classes)
    F0 = badmask(B, 1)
    assert int(F0.sum()) == (comb(m, m // 2) if m % 2 == 0 else 0)
    Nset = np.zeros_like(F0); IIset = np.zeros_like(F0); IIIset = np.zeros_like(F0)
    per = {}
    lowlevel_ok = True
    for d in divisors(n):
        v = v3(d)
        if j0 is None or v < j0:
            if 'N' not in want: continue
            mk = badmask(B, d); Nset |= mk
            if v > 0:   # the reduction to the part prime to 3 (all elements in one class modulo 3^v)
                e = d // 3 ** v
                if not np.array_equal(mk, per[e]): lowlevel_ok = False
            else: per[d] = mk
        elif v == j0:
            if 'II' not in want: continue
            IIset |= badmask(B, d)
        else:
            if 'III' not in want: continue
            IIIset |= badmask(B, d)
    out = dict(j0=j0, sizes=sizes, classes=classes, lowlevel_ok=lowlevel_ok)
    nF = ~F0
    out['Nprime'] = int((Nset & nF).sum())
    out['II'] = int(IIset.sum()); out['II_out'] = int((IIset & nF).sum())
    out['III'] = int(IIIset.sum()); out['III_out'] = int((IIIset & nF).sum())
    allbad = Nset | IIset | IIIset | F0
    out['bad'] = int(allbad.sum()); out['bad_out'] = int((allbad & nF).sum())
    out['II_in_N'] = bool(((IIset & nF) & ~Nset).sum() == 0)
    if len(classes) == 3:
        s = [classsum(B, c) for c in classes]
        eq = (s[0] == s[1]) & (s[1] == s[2])
        Eset = eq & (s[0] != 0)
        out['E'] = int(Eset.sum())
        out['E_in_II'] = bool((Eset & ~IIset).sum() == 0) if 'II' in want else None
        # bad at 3^j0 exactly if the three class sums are equal
        out['F1_at_3'] = bool(np.array_equal(badmask(B, 3 ** j0), eq)) if 'II' in want else None
        Sp = IIset & nF & ~eq
        out['Sprime'] = int(Sp.sum())
        # the finer parts of (R4): which class has a sum different from both others
        odd = [(s[a] != s[b]) & (s[a] != s[c]) for a, b, c in ((0, 1, 2), (1, 0, 2), (2, 0, 1))]
        out['S_oddone'] = [int((Sp & odd[t]).sum()) for t in range(3)]
        out['S_exact'] = [int((Sp & odd[t] & (s[(t + 1) % 3] == s[(t + 2) % 3])).sum()) for t in range(3)]
        out['S_alldiff'] = int((Sp & odd[0] & odd[1] & odd[2]).sum())
    return out

if __name__ == '__main__':
    import time
    B = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
    t = time.time(); P = pieces(B, 2835); t = time.time() - t
    print({k: v for k, v in P.items() if k != 'classes'}, round(t, 2), 'seconds')
    assert P['bad'] == 219190 and count_bad(B, 2835) == 219190
    # a slow independent check of badmask on a small multiset: complex arithmetic over all signings
    import cmath, itertools, random
    rnd = random.Random(5)
    for trial in range(40):
        n = rnd.choice([15, 45, 105, 35, 63, 135])
        Bs = [rnd.randrange(n) if rnd.random() < 0.5 else rnd.choice([0, 1, 5, 7, 9, 15, 21]) % n for _ in range(8)]
        for d in divisors(n):
            mk = badmask(Bs, d)
            z = cmath.exp(2j * cmath.pi / d)
            S4 = SG(4)
            for i in range(16):
                for j in range(16):
                    val = sum(S4[i][t] * z ** Bs[t] for t in range(4)) + sum(S4[j][t] * z ** Bs[4 + t] for t in range(4))
                    assert (abs(val) < 1e-9) == bool(mk[i, j]), (n, Bs, d, i, j)
    print('self-test passed: the brief\'s multiset has 219190; 40 small multisets against complex arithmetic')
