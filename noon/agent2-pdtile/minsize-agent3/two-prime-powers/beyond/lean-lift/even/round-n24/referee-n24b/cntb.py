# Referee n24b: exact counter from the definition (own code, not the author's).
# A signing eps of the multiset B (elements of Z_n) is bad at d (d | n) if sum eps_b zeta^b = 0 for zeta a primitive
# d-th root of unity, i.e. if the polynomial sum eps_b X^(b mod d) is divisible by Phi_d(X).
# Method: for each divisor d > 1 of n prime to 3: (1) candidates by meeting two halves modulo a prime P = 1 mod d
# (a necessary condition), (2) every candidate verified with the whole integer vector  sum eps_b (X^b mod Phi_d).
# A signing and its negative are bad together: the last element has sign +, counts are doubled.
import numpy as np
from functools import lru_cache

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

def polydiv_exact(num, den):
    # integer polynomials, low to high, den monic; returns quotient, asserts remainder 0
    num = np.array(num, dtype=np.int64).copy()
    den = np.array(den, dtype=np.int64)
    dn, dd = len(num) - 1, len(den) - 1
    q = np.zeros(dn - dd + 1, dtype=np.int64)
    for k in range(dn - dd, -1, -1):
        c = num[k + dd]
        q[k] = c
        if c:
            num[k:k + dd + 1] -= c * den
    assert not num.any()
    return q

@lru_cache(maxsize=None)
def cyclo(d):
    # Phi_d, low to high, as a tuple
    if d == 1:
        return (-1, 1)
    f = factor(d)
    p = max(f)
    m = d // p
    base = np.array(cyclo(m), dtype=np.int64)
    up = np.zeros((len(base) - 1) * p + 1, dtype=np.int64)
    up[::p] = base                      # Phi_m(X^p)
    if m % p == 0:
        return tuple(int(c) for c in up)
    return tuple(int(c) for c in polydiv_exact(up, base))

def phi(d):
    r = d
    for p in factor(d):
        r = r // p * (p - 1)
    return r

@lru_cache(maxsize=None)
def power_rows(d, residues):
    # rows X^r mod Phi_d for the residues asked (tuple of ints in [0, d)), as int32 matrix len(residues) x phi(d)
    Phi = np.array(cyclo(d), dtype=np.int64)
    deg = len(Phi) - 1
    assert deg == phi(d) and Phi[-1] == 1
    need = set(residues)
    rows = {}
    cur = np.zeros(deg, dtype=np.int64)
    cur[0] = 1
    low = Phi[:deg]
    for r in range(max(need) + 1):
        if r in need:
            rows[r] = cur.copy()
        top = cur[-1]
        cur = np.roll(cur, 1)
        cur[0] = 0
        if top:
            cur -= top * low
    return np.array([rows[r] for r in residues], dtype=np.int32)

def isprime(n):
    if n < 2:
        return False
    p = 2
    while p * p <= n:
        if n % p == 0:
            return False
        p += 1
    return True

@lru_cache(maxsize=None)
def prime_and_root(d):
    # a prime P = 1 mod d near 2^30 and an element of order exactly d modulo P
    k = (1 << 30) // d
    while True:
        P = k * d + 1
        if isprime(P):
            break
        k += 1
    fs = list(factor(d))
    a = 2
    while True:
        g = pow(a, (P - 1) // d, P)
        if all(pow(g, d // q, P) != 1 for q in fs):
            return P, g
        a += 1

_SIGNS = {}
def signs(k, fix_last):
    key = (k, fix_last)
    if key not in _SIGNS:
        nfree = k - 1 if fix_last else k
        idx = np.arange(1 << nfree, dtype=np.int64)
        S = np.ones((1 << nfree, k), dtype=np.int64)
        for j in range(nfree):
            S[:, j] = 1 - 2 * ((idx >> j) & 1)
        _SIGNS[key] = S
    return _SIGNS[key]

def divisors_prime_to_3(n):
    while n % 3 == 0:
        n //= 3
    return [d for d in range(2, n + 1) if n % d == 0]

def bad_sets(B, n, divs=None, nonzero_only=False):
    """for each divisor d > 1 of n prime to 3: the codes (int64) of the signings with last sign + that are bad at d,
    and their sums.  code = u + (w << h), u over the first h elements, w over the others (last element +).
    Returns dict d -> (codes, sums), and h."""
    B = [b % n for b in B]
    m = len(B)
    h = m // 2
    S1 = signs(h, False)
    S2 = signs(m - h, True)
    sum1 = S1.sum(axis=1)
    sum2 = S2.sum(axis=1)
    out = {}
    if divs is None:
        divs = divisors_prime_to_3(n)
    for d in divs:
        P, g = prime_and_root(d)
        vals = np.array([pow(g, b % d, P) for b in B], dtype=np.int64)
        h1 = (S1 @ vals[:h]) % P
        h2 = (S2 @ vals[h:]) % P
        order = np.argsort(h1, kind='stable')
        h1s = h1[order]
        t = (-h2) % P
        lo = np.searchsorted(h1s, t, 'left')
        hi = np.searchsorted(h1s, t, 'right')
        cnt = hi - lo
        tot = int(cnt.sum())
        if tot == 0:
            out[d] = (np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64))
            continue
        w = np.repeat(np.arange(len(h2), dtype=np.int64), cnt)
        start = np.repeat(lo, cnt)
        off = np.arange(tot, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        u = order[start + off]
        if nonzero_only:
            keep = (sum1[u] + sum2[w]) != 0
            u = u[keep]
            w = w[keep]
            tot = len(u)
            if tot == 0:
                out[d] = (np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64))
                continue
        # exact verification with the integer vectors
        res = tuple(b % d for b in B)
        V = power_rows(d, res)                       # m x phi(d)
        ok = np.ones(tot, dtype=bool)
        V1 = V[:h].astype(np.int64)
        V2 = V[h:].astype(np.int64)
        width = V.shape[1]
        chunk = max(1, 4000000 // max(1, width))
        for a in range(0, tot, chunk):
            uu = u[a:a + chunk]
            ww = w[a:a + chunk]
            vec = S1[uu] @ V1 + S2[ww] @ V2
            ok[a:a + chunk] = ~vec.any(axis=1)
        u = u[ok]
        w = w[ok]
        out[d] = (u + (w << h), sum1[u] + sum2[w])
    return out, h

def analyse(B, n, divs=None):
    """exact numbers for B on Z_n: Nprime (outside sum 0, bad at some divisor > 1 prime to 3),
    pure5 (outside sum 0, bad at a power of 5), a (outside sum 0, bad at some d > 1 prime to 15),
    rest (in N' and in neither), and per-divisor numbers outside sum 0."""
    sets, h = bad_sets(B, n, divs, nonzero_only=True)
    allc, p5, ac = [], [], []
    perd = {}
    for d, (codes, sums) in sets.items():
        c = codes[sums != 0]
        perd[d] = 2 * len(c)
        allc.append(c)
        f = factor(d)
        if list(f) == [5]:
            p5.append(c)
        if 5 not in f:
            ac.append(c)
    def uni(L):
        if not L:
            return np.zeros(0, dtype=np.int64)
        return np.unique(np.concatenate(L))
    N = uni(allc)
    P5 = uni(p5)
    A = uni(ac)
    both = np.intersect1d(P5, A)
    rest = np.setdiff1d(N, np.union1d(P5, A))
    return {'Nprime': 2 * len(N), 'pure5': 2 * len(P5), 'a': 2 * len(A), 'pure5_and_a': 2 * len(both),
            'rest': 2 * len(rest), 'perd': perd, '_N': N, '_P5': P5, '_A': A, '_rest': rest, '_h': h}

def brute(B, n):
    # the definition, directly: every signing, every divisor, whole integer vector; for small multisets
    B = [b % n for b in B]
    m = len(B)
    S = signs(m, False)
    sums = S.sum(axis=1)
    bad = np.zeros(len(S), dtype=bool)
    for d in divisors_prime_to_3(n):
        V = power_rows(d, tuple(b % d for b in B)).astype(np.int64)
        vec = S @ V
        bad |= ~vec.any(axis=1)
    return int((bad & (sums != 0)).sum())

def crt(res, mods):
    # res[j] modulo mods[j], pairwise coprime
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        M = n // q
        x += r * M * pow(M, -1, q)
    return x % n

if __name__ == '__main__':
    import random, sys
    rng = random.Random(7)
    # self-test 1: against the definition on small random multisets
    ntest = 0
    for trial in range(120):
        n = rng.choice([35, 55, 77, 175, 245, 385, 105, 315, 1925, 91, 65, 455, 25, 125, 49])
        m = rng.choice([8, 9, 10, 11, 12, 13])
        kind = rng.random()
        if kind < 0.5:
            # few classes: draw residues from a small set so that bad signings exist
            pool = [rng.randrange(n) for _ in range(rng.choice([3, 5, 7, 9]))]
            B = [rng.choice(pool) + rng.choice([0, n // 5 if n % 5 == 0 else 0, n // 7 if n % 7 == 0 else 0]) * rng.randrange(7) for _ in range(m)]
        else:
            B = [rng.randrange(n) for _ in range(m)]
        B = [b % n for b in B]
        r = analyse(B, n)
        b = brute(B, n)
        assert r['Nprime'] == b, (n, B, r['Nprime'], b)
        ntest += 1
    print('self-test: analyse agrees with the direct count from the definition on', ntest, 'small multisets (asserted)')
    # self-test 2: the cyclotomic polynomials
    for d in [5, 7, 25, 35, 77, 385, 1925, 175]:
        Phi = np.array(cyclo(d))
        assert len(Phi) - 1 == phi(d)
        # Phi_d divides X^d - 1 and not X^k - 1 for proper divisors k
        xd = np.zeros(d + 1, dtype=np.int64); xd[0] = -1; xd[d] = 1
        polydiv_exact(xd, Phi)
    print('cyclotomic polynomials: degrees and divisibility of X^d - 1 hold (asserted)')
