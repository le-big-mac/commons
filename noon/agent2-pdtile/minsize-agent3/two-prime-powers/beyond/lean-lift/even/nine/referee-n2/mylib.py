# Referee's own library: counter from the definition, structures, bounds.  Written from the texts' definitions.
import numpy as np, math, itertools
from fractions import Fraction as Fr
from functools import lru_cache
from collections import Counter, defaultdict

def divisors(n): return [d for d in range(1, n+1) if n % d == 0]

def pdiv(num, den):
    num = list(num); dd = len(den)-1; q = [0]*(len(num)-dd)
    for k in range(len(num)-1, dd-1, -1):
        cc = num[k]
        if cc:
            q[k-dd] = cc
            for j in range(dd+1): num[k-dd+j] -= cc*den[j]
    assert not any(num)
    return q

@lru_cache(None)
def cyclo(d):
    num = [-1] + [0]*(d-1) + [1]
    for e in divisors(d):
        if e < d: num = pdiv(num, cyclo(e))
    return tuple(num)

@lru_cache(None)
def redtable(d):
    # row r = coefficients of X^r modulo Phi_d (integers)
    P = cyclo(d); phi = len(P)-1
    rows = np.zeros((d, phi), dtype=np.int64)
    cur = [0]*phi; cur[0] = 1
    for r in range(d):
        rows[r] = cur
        top = cur[phi-1]
        cur = [0] + cur[:phi-1]
        if top:
            for j in range(phi): cur[j] -= top*P[j]
    assert np.abs(rows).max() < 100
    return rows.astype(np.int8)

@lru_cache(None)
def signs(m):
    # half of the signings: first sign +1 (the bad set is closed under negation)
    H = 2**(m-1)
    S = np.ones((H, m), dtype=np.float32)
    for s in range(H):
        for k in range(1, m):
            if (s >> (k-1)) & 1: S[s, k] = -1
    return S

def bad_by_div(Bs, n, divs=None):
    """Bs: (N, m) integers.  Returns {d: bool array (N, 2^(m-1))}: signing s vanishes at d,
    tested exactly: sum eps_b X^(b mod d) == 0 modulo Phi_d."""
    Bs = np.asarray(Bs); N, m = Bs.shape
    St = np.ascontiguousarray(signs(m).T)
    res = {}
    for d in (divs if divs is not None else divisors(n)):
        T = redtable(d); phi = T.shape[1]
        V = T[Bs % d].astype(np.float32)                                   # (N, m, phi)
        out = np.ascontiguousarray(V.transpose(0, 2, 1)).reshape(N*phi, m) @ St   # (N*phi, H)
        res[d] = ~((out != 0).reshape(N, phi, -1).any(axis=1))
    return res

def count_bad(Bs, n):
    r = bad_by_div(Bs, n)
    u = None
    for d in r: u = r[d] if u is None else (u | r[d])
    return 2*u.sum(axis=1)

def slow_count(B, n):
    """Second, slower counter, all 2^m signings, pure Python integers, for cross-checking."""
    m = len(B); tot = 0
    tabs = {d: [tuple(int(x) for x in row) for row in redtable(d)] for d in divisors(n)}
    for s in range(2**m):
        eps = [1 - 2*((s >> k) & 1) for k in range(m)]
        bad = False
        for d, T in tabs.items():
            phi = len(T[0]); acc = [0]*phi
            for e, b in zip(eps, B):
                row = T[b % d]
                for j in range(phi): acc[j] += e*row[j]
            if not any(acc): bad = True; break
        tot += bad
    return tot

def vp(n, p):
    a = 0
    while n % p == 0: n //= p; a += 1
    return a

def first_split(B, n):
    for i in range(1, vp(n, 3)+1):
        cc = Counter(b % 3**i for b in B)
        if len(cc) > 1: return i, tuple(sorted(cc.values(), reverse=True))
    return None, (len(B),)

def live_levels(B, n, q):
    out = []
    for i in range(1, vp(n, q)+1):
        g = defaultdict(Counter)
        for b in B: g[b % q**(i-1)][b % q**i] += 1
        full = [(tuple(sorted(cc.values(), reverse=True)), r) for r, cc in g.items() if len(cc) == q]
        if full: out.append((i, full))
    return out

# ---- the bounds, from the third text's definitions
def c(r): return Fr(math.comb(r, r//2), 2**r) if r % 2 == 0 else Fr(0)
def PS(r, v): return Fr(math.comb(r, (r+v)//2), 2**r) if (r+v) % 2 == 0 and abs(v) <= r else Fr(0)
def term2(r0, r1, E):
    if r0 in (3, 5) and r1 in (3, 5): return E[r0]*E[r1]/2
    return c(r0)*E[r1] + c(r1)*E[r0] + E[r0]*E[r1]
def term3(r, E):
    g = sum(PS(r[0], v)*PS(r[1], v)*PS(r[2], v) for v in range(-min(r), min(r)+1) if v != 0)
    a = Fr(1); b = Fr(1)
    for x in r: a *= c(x)+E[x]; b *= c(x)
    return g + a - b
@lru_cache(None)
def E3tab(M):
    E = {1: Fr(0), 2: Fr(0)}
    for m in range(3, M+1):
        best = Fr(0)
        for r1 in range(1, m//2+1): best = max(best, term2(m-r1, r1, E))
        for r2 in range(1, m//3+1):
            for r1 in range(r2, (m-r2)//2+1): best = max(best, term3((m-r1-r2, r1, r2), E))
        E[m] = best
    return E
def T3(s):
    E = E3tab(8)
    if len(s) == 1: return Fr(0)
    if len(s) == 2: return term2(s[0], s[1], E)
    return term3(s, E)
BB = {3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(3, 8)}
def lam(st, bb=BB):
    if st is None: return Fr(0)
    sizes, R = st
    k = sizes.count(1); assert k >= 1
    v = Fr(1, 2**(k-1))
    for r in sizes:
        if r >= 2: v *= bb[r+1]
    return v*(1 if R == 0 else 0 if R == 1 else Fr(1, 2))

def parts_exact(total, k, maxpart=None):
    # partitions of total into exactly k parts, decreasing
    if maxpart is None: maxpart = total
    if k == 0:
        if total == 0: yield ()
        return
    for f in range(min(maxpart, total-(k-1)), 0, -1):
        for rest in parts_exact(total-f, k-1, f): yield (f,)+rest
