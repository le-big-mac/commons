# Referee's own exact counter of bad signings, from the definition:
#   a signing eps of the multiset A of Z_n is bad at d | n iff sum_b eps_b zeta^b = 0 for zeta a primitive d-th root of 1.
# Method: P a prime = 1 mod n (P < 2^59), g of order n modulo P.  For each divisor d, all signings with first sign +
# are tested at the root g^(n/d) (a necessary condition: reduction modulo one prime ideal above P).  Every signing that
# passes is then tested at ALL phi(d) conjugate roots g^(j n/d), gcd(j, d) = 1.  If all vanish, the algebraic integer
# alpha = sum eps_b zeta^b lies in every prime ideal above P, so in (P) (P splits completely), alpha = P*beta, and every
# conjugate of beta has absolute value <= m/P < 1, so its norm is 0: alpha = 0.  So the count is exact.
import numpy as np
from math import gcd

U = np.uint64


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def phi(d):
    r = d
    for p in factor(d):
        r = r // p * (p - 1)
    return r


_setup = {}


def setup(n):
    if n in _setup:
        return _setup[n]
    k = (1 << 58) // n + 1
    while True:
        P = k * n + 1
        if P.bit_length() > 59:
            raise ValueError("modulus too large")
        if is_prime(P):
            break
        k += 1
    primes = list(factor(n))
    h = 2
    while True:
        g = pow(h, (P - 1) // n, P)
        if all(pow(g, n // p, P) != 1 for p in primes):
            break
        h += 1
    assert pow(g, n, P) == 1
    _setup[n] = (P, g)
    return P, g


def half_sums(vals, P):
    arr = np.zeros(1, dtype=U)
    Pu = U(P)
    for w in vals:
        arr = np.concatenate(((arr + U(w)) % Pu, (arr + U(P - w)) % Pu))
    return arr


class Stats:
    filtered = 0
    verified = 0
    false_pos = 0
    conj_sums = 0


def bad_at(A, n, d, P, g, verify=True):
    """indices (first sign +; bit j-1 set = element j has sign -) of the signings of A bad at d; exact if verify"""
    m = len(A)
    gd = pow(g, n // d, P)
    vals = [pow(gd, b % d, P) for b in A]
    h = (m - 1) // 2
    lo = half_sums(vals[1:1 + h], P)
    hi = half_sums(vals[1 + h:], P)
    tot = (hi[:, None] + lo[None, :] + U(vals[0])) % U(P)
    idx = np.flatnonzero(tot.ravel() == 0)
    Stats.filtered += len(idx)
    if len(idx) == 0 or not verify or d == 1:
        return idx
    # all conjugates
    js = [j for j in range(2, d) if gcd(j, d) == 1]
    if not js:
        return idx
    bits = ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1).astype(U)       # 1 = sign -
    neg = np.concatenate((np.zeros((len(idx), 1), dtype=U), bits), axis=1)    # k x m
    pos = U(1) - neg
    ok = np.ones(len(idx), dtype=bool)
    step = max(1, 4_000_000 // max(1, len(idx)))
    for s in range(0, len(js), step):
        jj = js[s:s + step]
        V = np.array([[pow(gd, (j * b) % d, P) for j in jj] for b in A], dtype=U)   # m x len(jj)
        T = (pos @ V + neg @ (U(P) - V)) % U(P)
        ok &= (T == 0).all(axis=1)
        Stats.conj_sums += T.size
    Stats.false_pos += int((~ok).sum())
    Stats.verified += int(ok.sum())
    return idx[ok]


def bad_sets(A, n, divs=None, verify=True):
    """dict d -> index array (nonempty ones only)"""
    P, g = setup(n)
    out = {}
    for d in (divs if divs is not None else divisors(n)):
        idx = bad_at(A, n, d, P, g, verify)
        if len(idx):
            out[d] = idx
    return out


def union(sets, keys, size):
    z = np.zeros(size, dtype=bool)
    for k in keys:
        if k in sets:
            z[sets[k]] = True
    return z


# ---------- a second, slow counter by polynomial division (for cross-checks on small cases)
def cyclo(d, _c={}):
    if d in _c:
        return _c[d]
    num = [0] * (d + 1)
    num[0], num[d] = -1, 1          # X^d - 1, coefficients low to high
    for k in divisors(d):
        if k < d:
            den = cyclo(k)
            q = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = num[i + len(den) - 1] // den[-1]
                for j, c in enumerate(den):
                    num[i + j] -= q[i] * c
            assert not any(num)
            num = q
    _c[d] = num
    return num


def bad_poly(A, eps, d):
    f = [0] * d
    for b, e in zip(A, eps):
        f[b % d] += e
    den = cyclo(d)
    f = f[:]
    for i in range(len(f) - len(den), -1, -1):
        q = f[i + len(den) - 1]
        if q:
            for j, c in enumerate(den):
                f[i + j] -= q * c
    return not any(f)


if __name__ == "__main__":
    import random, sys, time
    rng = random.Random(5)
    t0 = time.time()
    ncase = nsign = 0
    for trial in range(400):
        n = rng.choice([15, 21, 35, 45, 75, 105, 63, 225, 315, 165, 195, 147, 245, 525, 1155])
        m = rng.randint(3, 10)
        if rng.random() < 0.5:
            A = [rng.randrange(n) for _ in range(m)]
        else:
            base = [rng.randrange(n) for _ in range(3)]
            steps = [n // p for p in factor(n)] + [n // 9 if n % 9 == 0 else n // 3]
            A = [(rng.choice(base) + rng.randrange(7) * rng.choice(steps)) % n for _ in range(m)]
        sets = bad_sets(A, n)
        for d in divisors(n):
            mine = set(sets.get(d, np.zeros(0, dtype=np.int64)).tolist())
            for idx in range(2 ** (m - 1)):
                eps = [1] + [-1 if (idx >> j) & 1 else 1 for j in range(m - 1)]
                assert bad_poly(A, eps, d) == (idx in mine), (A, n, d, idx)
                nsign += 1
        ncase += 1
    print("cross-check against polynomial division by the cyclotomic polynomial: multisets", ncase,
          "(signing, divisor) pairs", nsign, "all equal; seconds", round(time.time() - t0))
    B = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830,
         3053655, 3246810, 700245, 2550765, 2121480, 4708065, 3015375]
    for n in (4849845, 255255):
        t0 = time.time()
        sets = bad_sets([b % n for b in B], n)
        seen = np.zeros(2 ** 18, dtype=bool)
        least = {}
        for d in sorted(sets):
            new = ~seen[sets[d]]
            if new.sum():
                least[d] = 2 * int(new.sum())
            seen[sets[d]] = True
        print("the brief's nineteen modulo", n, ":", 2 * int(seen.sum()), "by the least divisor:", least,
              "seconds", round(time.time() - t0, 1))
    print("filtered", Stats.filtered, "verified", Stats.verified, "false positives of the filter", Stats.false_pos,
          "conjugate sums", Stats.conj_sums)
