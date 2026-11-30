# Referee's own exact counter, written from the definition (not from the author's code).
# bad at d  <=>  sum_b eps_b x^(b mod d) == 0 modulo the cyclotomic polynomial Phi_d (integer arithmetic).
import numpy as np, math, itertools, functools

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def polydiv_exact(num, den):
    num = list(num); out = [0] * (len(num) - len(den) + 1)
    for i in range(len(out) - 1, -1, -1):
        c = num[i + len(den) - 1]
        assert c % den[-1] == 0
        c //= den[-1]; out[i] = c
        for k, dk in enumerate(den):
            num[i + k] -= c * dk
    assert all(v == 0 for v in num)
    return out

@functools.lru_cache(maxsize=None)
def cyclo(d):
    # Phi_d = (x^d - 1) / prod_{e | d, e < d} Phi_e ; coefficients from degree 0 upward
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = polydiv_exact(num, list(cyclo(e)))
    return tuple(num)

@functools.lru_cache(maxsize=None)
def powtable(d):
    # row k = coefficients of x^k mod Phi_d, k = 0..d-1 ; int64, shape (d, phi(d))
    phi = list(cyclo(d)); deg = len(phi) - 1
    T = np.zeros((d, deg), dtype=np.int64)
    cur = [0] * deg
    if deg == 0:
        return T
    cur[0] = 1
    if deg == 1:
        # x == -phi[0]
        v = 1
        for k in range(d):
            T[k, 0] = v; v = v * (-phi[0])
        return T
    for k in range(d):
        T[k, :] = cur
        top = cur[-1]
        nxt = [0] + cur[:-1]
        if top:
            for i in range(deg):
                nxt[i] -= top * phi[i]
        cur = nxt
    assert np.abs(T).max() < 2 ** 20
    return T

_rng = np.random.RandomState(12345)
@functools.lru_cache(maxsize=None)
def hashtable(d):
    T = powtable(d)
    r = _rng.randint(1, 2 ** 20, size=(T.shape[1], 2)).astype(np.float64)
    return T.astype(np.float64) @ r      # (d, 2), exact integers in float64

@functools.lru_cache(maxsize=None)
def signs(m, half=True):
    # all signings; with half=True only those with first sign +
    k = m - 1 if half else m
    idx = np.arange(2 ** k, dtype=np.int64)
    S = np.ones((2 ** k, m), dtype=np.float64)
    off = 1 if half else 0
    for j in range(k):
        S[:, j + off] = 1 - 2 * ((idx >> j) & 1)
    return S

def badmasks(B, n, half=True, divs=None):
    # dict d -> boolean array over signings: bad at d (exact)
    m = len(B); S = signs(m, half)
    Bn = np.array(B, dtype=np.int64) % n
    out = {}
    for d in (divs if divs is not None else divisors(n)):
        H = hashtable(d)[Bn % d]            # (m, 2)
        h = S @ H
        cand = np.flatnonzero((h[:, 0] == 0) & (h[:, 1] == 0))
        mask = np.zeros(S.shape[0], dtype=bool)
        if len(cand):
            V = powtable(d)[Bn % d].astype(np.float64)
            full = S[cand] @ V
            ok = ~np.any(full != 0, axis=1)
            mask[cand[ok]] = True
        out[d] = mask
    return out

def v3(d):
    j = 0
    while d % 3 == 0:
        d //= 3; j += 1
    return j

def split3(B, n):
    # split level j0 (None if B never splits modulo the power of 3 in n), sizes sorted, classes (lists of indices)
    a = v3(n)
    for j in range(1, a + 1):
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            classes = sorted(cl.values(), key=lambda c: (-len(c), c))
            return j, tuple(len(c) for c in classes), classes
    return None, (len(B),), [list(range(len(B)))]

def analyse(B, n, half=True):
    # sets from the definition: F0, N (bad at some e prime to 3), II (bad at d with 3^j0 || d), III (3^(j0+1) | d), LOW (0 < v3(d) < j0)
    m = len(B); S = signs(m, half)
    bm = badmasks(B, n, half)
    j0, sizes, classes = split3(B, n)
    Z = np.zeros(S.shape[0], dtype=bool)
    F0 = bm[1].copy(); N = Z.copy(); II = Z.copy(); III = Z.copy(); LOW = Z.copy(); ANY = Z.copy()
    for d, mk in bm.items():
        ANY |= mk
        j = v3(d)
        if j == 0:
            N |= mk
        elif j0 is None or j < j0:
            LOW |= mk
        elif j == j0:
            II |= mk
        else:
            III |= mk
    return dict(S=S, bm=bm, j0=j0, sizes=sizes, classes=classes, F0=F0, N=N, II=II, III=III, LOW=LOW, ANY=ANY)

def count_total(B, n):
    A = analyse(B, n)
    return 2 * int(A['ANY'].sum())
