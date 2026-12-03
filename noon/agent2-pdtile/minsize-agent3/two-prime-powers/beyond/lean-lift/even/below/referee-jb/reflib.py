# Referee's own counter, written from the definitions (not from the author's programs).
# Exact test of vanishing: a prime q = 1 (mod n), q > 4*(number of elements), and a primitive n-th root w of 1 mod q.
#   S(zeta_d) = 0  iff  S(w^k) = 0 (mod q) for EVERY k with n/gcd(k,n) = d.
#   (q splits completely in Q(zeta_d); zero at every primitive d-th root mod q means q | S(zeta_d) in Z[zeta_d];
#    every conjugate of S(zeta_d) has absolute value <= m < q, so the norm, a multiple of q^phi(d), is 0.)
#   Q(zeta_d) = c (an integer, |c| <= r)  iff  Q(w^k) = c (mod q) for every such k   (conjugates of Q - c: <= 2r < q).
import numpy as np
from math import gcd, comb


def is_prime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def prime_factors(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


_cache = {}


def field_for(n, low=400):
    """prime q = 1 mod n, q > low, and an element w of exact order n modulo q"""
    if n in _cache:
        return _cache[n]
    q = (low // n + 1) * n + 1
    while not is_prime(q):
        q += n
    pf = prime_factors(n)
    a = 2
    while True:
        w = pow(a, (q - 1) // n, q)
        if all(pow(w, n // p, q) != 1 for p in pf):
            break
        a += 1
    assert pow(w, n, q) == 1
    _cache[n] = (q, w)
    return q, w


def signed_sums(weights):
    """all signed sums: entry number i has sign -1 on element j iff bit j of i is set"""
    v = np.zeros(1, dtype=np.int32)
    for wt in weights:
        v = np.concatenate((v + wt, v - wt))
    return v


def bad_sets(B, n):
    """dict d -> boolean array over all 2^m signings: bad at d (every signing, every divisor)"""
    q, w = field_for(n)
    m = len(B)
    assert q > 4 * m
    bad = {}
    for k in range(n):
        d = n // gcd(k, n)
        if d in bad and not bad[d].any():
            continue
        v = signed_sums([pow(w, (k * b) % n, q) for b in B])
        z = (v % q) == 0
        if d in bad:
            bad[d] &= z
        else:
            bad[d] = z
    return bad


def union(bad, ds, size):
    u = np.zeros(size, dtype=bool)
    for d in ds:
        u |= bad[d]
    return u


def deco_values(Dp, M):
    """for a decoration Dp on Z_M: list of (d, exists, value) with value = v_d = -Q(zeta_d) where it is an integer"""
    q, w = field_for(M)
    r = len(Dp)
    assert q > 4 * max(r, 1)
    out = []
    for d in divisors(M):
        first = None
        ok = None
        for k in range(M):
            if M // gcd(k, M) != d:
                continue
            v = signed_sums([pow(w, (k * b) % M, q) for b in Dp]) % q
            if first is None:
                first = v
                c = np.where(v > q // 2, v - q, v)
                ok = np.abs(c) <= r
            else:
                ok &= (v == first)
            if not ok.any():
                break
        out.append((d, ok, -c))
    return out


def deco_counts(vals, r, h):
    """S_all = sum over eta of sum over v in V_eta of C(h,(h+v)/2); S_new the same without v_1;
       Ksum = sum over eta of #{v in V_eta : v = r mod 2}  (so K_same = Ksum / 2^r)"""
    W = np.array([comb(h, (h + v) // 2) if ((h + v) % 2 == 0 and abs(v) <= h) else 0 for v in range(-r, r + 1)],
                 dtype=np.int64)
    seen = []
    S_all = 0
    S_new = 0
    Ksum = 0
    for (d, ex, val) in vals:
        new = ex.copy()
        for (e2, v2) in seen:
            new &= ~(e2 & (v2 == val))
        seen.append((ex, val))
        vv = val[new]
        contrib = int(W[vv + r].sum())
        S_all += contrib
        if d != 1:
            S_new += contrib
        else:
            assert ex.all()
        Ksum += int(((vv - r) % 2 == 0).sum())
    return S_all, S_new, Ksum


def classes(B, M):
    cl = {}
    for i, b in enumerate(B):
        cl.setdefault(b % M, []).append(i)
    return cl


def part_prime_to_3(n):
    L = n
    while L % 3 == 0:
        L //= 3
    return L


def fully_live(B, n, d):
    """quarter/two, part 1: d > 1 is fully live if for every prime p | d some cell of d is p-full"""
    pf = prime_factors(d)
    g = 1
    for p in pf:
        g *= p
    d0 = d // g
    cells = {}
    for b in B:
        bb = b % d
        c = bb % d0
        cells.setdefault(c, []).append(((bb - c) // d0) % g)
    for p in pf:
        if not any(len(set(k % p for k in ks)) == p for ks in cells.values()):
            return False
    return True


def lcm(a, b):
    return a * b // gcd(a, b)


def central(h):
    return comb(h, h // 2)
