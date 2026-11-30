# Referee's own exact counter, from the definition (no code of the authors).
# A signing eps of a multiset B on Z_n is bad at d | n  iff  sum_b eps_b zeta_d^b = 0, zeta_d a primitive d-th root of unity,
# iff Phi_d(x) divides sum_b eps_b x^(b mod d) in Z[x].
# Screen (necessary condition, no false negative): the sum vanishes modulo a prime P = 1 mod d at an element g of order d.
# Every survivor is then tested exactly: the integer coefficient vector of sum_b eps_b x^(b mod d) modulo Phi_d(x) is zero.
# Signings: all with first sign + (the half); index i in [0, 2^(m-1)); bit (k-1) of i set  <=>  element k has sign -.
import numpy as np
from functools import lru_cache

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
    for p, a in factor(n).items():
        ds = [d * p**k for d in ds for k in range(a + 1)]
    return sorted(ds)

def isprime(P):
    if P < 2: return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if P % a == 0: return P == a
    d = P - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, P)
        if x in (1, P - 1): continue
        for _ in range(s - 1):
            x = x * x % P
            if x == P - 1: break
        else:
            return False
    return True

@lru_cache(maxsize=None)
def prime_root(d):
    """a prime P = 1 mod d, about 2^40, and g of exact order d modulo P"""
    if d == 1: return (1099511627791, 1)
    P = (1 << 40) // d * d + 1
    while not isprime(P): P += d
    fs = list(factor(d))
    h = 2
    while True:
        g = pow(h, (P - 1) // d, P)
        if all(pow(g, d // p, P) != 1 for p in fs): return (P, g)
        h += 1

@lru_cache(maxsize=None)
def cyclo(d):
    """coefficients (low to high) of Phi_d, python ints"""
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            den = cyclo(e); q = []
            num = list(num)
            for i in range(len(num) - 1, len(den) - 2, -1):
                c = num[i]; q.append(c)
                if c:
                    for j, dc in enumerate(den): num[i - len(den) + 1 + j] -= c * dc
            assert all(c == 0 for c in num[:len(den) - 1])
            num = q[::-1]
    return tuple(num)

_rows = {}
def redrow(d, k):
    """x^k modulo Phi_d as an int64 vector of length phi(d) (table built once per d)"""
    if d not in _rows:
        phi = np.array(cyclo(d), dtype=np.int64); deg = len(phi) - 1
        tab = np.zeros((d, deg), dtype=np.int16)
        cur = np.zeros(deg, dtype=np.int64)
        if deg == 0: pass
        else:
            cur[0] = 1
            for k2 in range(d):
                tab[k2] = cur
                top = cur[-1]
                nxt = np.empty(deg, dtype=np.int64); nxt[0] = 0; nxt[1:] = cur[:-1]
                if top: nxt -= top * phi[:-1]
                cur = nxt
            assert cur[0] == 1 and not cur[1:].any()   # x^d = 1 modulo Phi_d
        _rows[d] = tab
    return _rows[d][k % d].astype(np.int64)

def signs_of(idx, m):
    """matrix (len(idx), m) of signs for the signings with the given indices"""
    idx = np.asarray(idx, dtype=np.int64)
    S = np.ones((len(idx), m), dtype=np.int64)
    for k in range(1, m):
        S[:, k] = 1 - 2 * ((idx >> (k - 1)) & 1)
    return S

def bad_sets(B, n, ds=None):
    """dict d -> sorted array of the indices (half, first sign +) of the signings bad at d, exact"""
    m = len(B); out = {}
    if ds is None: ds = divisors(n)
    for d in ds:
        if d == 1:
            S = np.array([1], dtype=np.int64)
            for b in B[1:]:
                S = np.concatenate((S + 1, S - 1))
            out[1] = np.nonzero(S == 0)[0]
            continue
        P, g = prime_root(d)
        S = np.array([pow(g, B[0] % d, P)], dtype=np.int64)
        for b in B[1:]:
            v = pow(g, b % d, P)
            S = np.concatenate((S + v, S - v))
        cand = np.nonzero(S % P == 0)[0]
        if len(cand):
            R = np.stack([redrow(d, b) for b in B])           # m x phi(d)
            ok = np.zeros(len(cand), dtype=bool)
            for s in range(0, len(cand), 4096):
                ch = cand[s:s + 4096]
                ok[s:s + 4096] = ~((signs_of(ch, m) @ R).any(axis=1))
            cand = cand[ok]
        out[d] = cand
    return out

def masks(B, n, ds=None):
    """(list of divisors, int64 array over the half of the signings: bit j set <=> bad at ds[j]), and the sums of signs"""
    if ds is None: ds = divisors(n)
    bs = bad_sets(B, n, ds)
    m = len(B)
    M = np.zeros(1 << (m - 1), dtype=np.int64)
    for j, d in enumerate(ds):
        M[bs[d]] |= (1 << j)
    S = np.array([1], dtype=np.int64)
    for b in B[1:]:
        S = np.concatenate((S + 1, S - 1))
    return ds, M, S

def total_bad(B, n):
    ds, M, S = masks(B, n)
    return 2 * int((M != 0).sum())

# ---- the trees
def vp(d, p):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k

def groups_at(B, p, i):
    """the groups at level i of p (classes modulo p^(i-1)) as lists of subclass sizes (p entries each, with zeros), keyed by class"""
    g = {}
    for b in B:
        key = b % p**(i - 1)
        g.setdefault(key, [0] * p)[(b % p**i) // p**(i - 1)] += 1
    return g

def live(B, p, i):
    return any(min(s) > 0 for s in groups_at(B, p, i).values())

def live_levels(B, n, p):
    return [i for i in range(1, vp(n, p) + 1) if live(B, p, i)]

def top_live(B, n, e):
    return all(live(B, p, a) for p, a in factor(e).items())

def one_full_group(B, n, p):
    """(i, sorted sizes) if B is one full group at a level i of p (lies in one class modulo p^(i-1), p occupied classes modulo p^i), else None"""
    for i in range(1, vp(n, p) + 1):
        g = groups_at(B, p, i)
        if len(g) > 1: return None
        s = list(g.values())[0]
        if min(s) > 0: return (i, tuple(sorted(s, reverse=True)))
        if sum(1 for x in s if x) > 1: return None
    return None

def crt(res, mods):
    """the element of Z_(prod mods) with the given residues (mods pairwise coprime)"""
    N = 1
    for q in mods: N *= q
    x = 0
    for r, q in zip(res, mods):
        Nq = N // q
        x += r * Nq * pow(Nq, -1, q)
    return x % N
