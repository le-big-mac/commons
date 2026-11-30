# Referee's exact counter, from the definition: a signing eps of B (elements of Z_n) is bad at d | n
# iff sum_b eps_b X^(b mod d) is divisible by the cyclotomic polynomial Phi_d (integer arithmetic).
import numpy as np
from math import gcd

def divisors(n): return [d for d in range(1, n+1) if n % d == 0]

def polydiv_exact(a, b):
    # integer polynomials, lists low->high; b monic; returns quotient, asserts remainder 0
    a = a[:]; q = [0]*(len(a)-len(b)+1)
    for i in range(len(a)-len(b), -1, -1):
        c = a[i+len(b)-1]; q[i] = c
        if c:
            for j, bj in enumerate(b): a[i+j] -= c*bj
    assert not any(a)
    return q

_cyc = {}
def cyclo(d):
    if d not in _cyc:
        p = [-1]+[0]*(d-1)+[1]
        for e in divisors(d):
            if e < d: p = polydiv_exact(p, cyclo(e))
        _cyc[d] = p
    return _cyc[d]

_red = {}
def redmat(d):
    # d x phi(d) integer matrix, row j = X^j mod Phi_d
    if d not in _red:
        c = cyclo(d); phi = len(c)-1
        M = np.zeros((d, phi), dtype=np.int64)
        cur = [1]+[0]*(phi-1) if phi > 0 else []
        for j in range(d):
            M[j] = cur
            top = cur[-1]; cur = [0]+cur[:-1]
            if top:
                for k in range(phi): cur[k] -= top*c[k]
        _red[d] = M
    return _red[d]

_S = {}
def signs(m):
    # all signings with first sign +, as float64 matrix (2^(m-1), m)
    if m not in _S:
        N = 1 << (m-1)
        idx = np.arange(N, dtype=np.int64)
        S = np.ones((N, m), dtype=np.float64)
        for k in range(1, m):
            S[:, k] = 1 - 2*((idx >> (k-1)) & 1)
        _S[m] = (S, S.sum(axis=1) == 0)
    return _S[m]

_rng = np.random.default_rng(20261130)
def bad_at(B, d):
    # boolean array over the signings with first sign +: bad at d (exact)
    m = len(B); S, zero = signs(m)
    if d == 1: return zero
    M = redmat(d)[[b % d for b in B]].astype(np.float64)   # m x phi
    w = _rng.integers(-1000, 1001, size=M.shape[1]).astype(np.float64)
    f = S @ (M @ w)                       # exact: integers far below 2^53
    cand = np.nonzero(f == 0)[0]
    out = np.zeros(S.shape[0], dtype=bool)
    if len(cand):
        V = S[cand] @ M
        ok = ~(V != 0).any(axis=1)
        out[cand[ok]] = True
    return out

def bad_sets(B, n, only_prime_to_3=True):
    res = {}
    for d in divisors(n):
        if only_prime_to_3 and d % 3 == 0: continue
        res[d] = bad_at(B, d)
    return res

def factor(n):
    f = {}; p = 2
    while p*p <= n:
        while n % p == 0: f[p] = f.get(p, 0)+1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0)+1
    return f

def live_levels(B, p, amax):
    # levels i (1..amax) of p that are live for B: some class mod p^(i-1) meets all p classes mod p^i
    out = []
    for i in range(1, amax+1):
        cl = {}
        for b in B: cl.setdefault(b % p**(i-1), set()).add(b % p**i)
        if any(len(v) == p for v in cl.values()): out.append(i)
    return out

def structure(B, p, i):
    # structure of level i of p: (sorted full groups (sizes), R, list of sizes of the subclasses of groups that are not full)
    cl = {}
    for b in B: cl.setdefault(b % p**(i-1), {}).setdefault(b % p**i, []).append(b)
    full = []; R = 0; others = []
    for g in cl.values():
        if len(g) == p: full.append(tuple(sorted((len(v) for v in g.values()), reverse=True)))
        else:
            R += sum(len(v) for v in g.values()); others += [len(v) for v in g.values()]
    return tuple(sorted(full)), R, tuple(sorted(others, reverse=True))

def all_live(B, d):
    for p, a in factor(d).items():
        if a not in live_levels(B, p, a): return False
    return True

def crt(res, mods):
    # res[k] modulo mods[k], pairwise coprime
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n//m; x += r*M*pow(M, -1, m)
    return x % n

if __name__ == '__main__':
    import time
    t = time.time()
    B = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
    n = 2835
    S, zero = signs(18)
    allbad = np.zeros(S.shape[0], dtype=bool); least = {}
    for d in divisors(n):
        bd = bad_at(B, d)
        new = bd & ~allbad
        if new.any(): least[d] = 2*int(new.sum())
        allbad |= bd
    print('the multiset of the brief on Z_2835: bad signings', 2*int(allbad.sum()), 'by least divisor', least)
    bs = bad_sets(B, n)
    Np = np.zeros(S.shape[0], dtype=bool)
    for d, v in bs.items(): Np |= v
    Np &= ~zero
    print('  N-prime (bad at some divisor prime to 3, sum not 0):', 2*int(Np.sum()),
          ' of them bad at 5:', 2*int((bs[5] & ~zero).sum()), ' bad at 7:', 2*int((bs[7] & ~zero).sum()),
          ' bad at 35:', 2*int((bs[35] & ~zero).sum()), ' bad at 5 and at 7:', 2*int((bs[5] & bs[7] & ~zero).sum()))
    # a check of the counter against a slow direct count with complex numbers on a small case
    import cmath, itertools
    Bs = [0, 0, 1, 2, 3, 4, 5, 10, 15, 20, 7, 7]; ns = 35
    for d in divisors(ns):
        z = cmath.exp(2j*cmath.pi/d); c = 0
        for e in itertools.product((1, -1), repeat=len(Bs)-1):
            s = z**Bs[0] + sum(ei*z**b for ei, b in zip(e, Bs[1:]))
            if abs(s) < 1e-9: c += 1
        assert c == int(bad_at(Bs, d).sum()), (d, c)
    print('  counter agrees with a direct complex count on a twelve-element case, every divisor of 35 (asserted)')
    print('seconds', round(time.time()-t, 1))
