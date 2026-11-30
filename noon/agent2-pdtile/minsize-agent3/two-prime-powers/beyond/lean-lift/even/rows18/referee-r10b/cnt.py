"""Referee's counter (r10b), written from the definition; shares no code with the author's programs.
A signing eps of a multiset B of Z_n is bad at d (d | n) iff sum eps_b X^(b mod d) is divisible by the cyclotomic
polynomial Phi_d(X).  X^r mod Phi_d is tabulated as an integer vector (exact long division by the monic Phi_d).
A random integer functional is only a screen (zero vector => zero value); every survivor is tested on the whole vector.
All signings with first sign + are enumerated; the sets are closed under negation."""
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

_PHI = {}
def cyclo(d):
    """coefficients of Phi_d, low to high, int64"""
    if d in _PHI: return _PHI[d]
    num = np.zeros(d + 1, dtype=np.int64); num[d] = 1; num[0] = -1
    for k in divisors(d):
        if k == d: continue
        den = cyclo(k); dk = len(den) - 1
        q = np.zeros(len(num) - dk, dtype=np.int64); r = num.copy()
        for i in range(len(q) - 1, -1, -1):
            c = r[i + dk]
            if c != 0:
                q[i] = c; r[i:i + dk + 1] -= c * den
        assert not r.any()
        num = q
    assert num[-1] == 1
    _PHI[d] = num
    return num

_TAB = {}
def table(d):
    """d x phi(d) matrix: row r = X^r mod Phi_d"""
    if d in _TAB: return _TAB[d]
    ph = cyclo(d); phi = len(ph) - 1
    T = np.zeros((d, phi), dtype=np.int64)
    v = np.zeros(phi, dtype=np.int64); v[0] = 1
    low = ph[:phi]
    for r in range(d):
        T[r] = v
        top = v[phi - 1]
        w = np.empty(phi, dtype=np.int64); w[0] = 0; w[1:] = v[:-1]
        if top != 0: w -= top * low
        v = w
    # checks: X^d = 1 and, for d > 1, the sum of all X^r is 0 modulo Phi_d
    assert v[0] == 1 and not v[1:].any()
    if d > 1: assert not T.sum(axis=0).any()
    assert np.abs(T).max() < 1000
    _TAB[d] = T
    return T

_S = {}
def signs(m):
    """(2^(m-1)) x m matrix of +-1; row i: first sign +, sign of element k (k >= 1) is - iff bit k-1 of i is set"""
    if m not in _S:
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        A = np.ones((len(idx), m), dtype=np.int64)
        A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        _S[m] = A
    return _S[m]

_rng = np.random.default_rng(987654321)
def bad_tab(B, n, divs=None):
    """dict d -> boolean vector over the signings of signs(len(B)): bad at d, exact"""
    m = len(B); A = signs(m); out = {}
    Bn = np.array(B, dtype=np.int64)
    for d in (divisors(n) if divs is None else divs):
        V = table(d)[Bn % d]
        f = _rng.integers(1, 1 << 28, size=V.shape[1], dtype=np.int64)
        h = A @ (V @ f)
        cand = np.nonzero(h == 0)[0]
        ok = np.zeros(len(A), dtype=bool)
        for s in range(0, len(cand), 2048):
            c = cand[s:s + 2048]
            ok[c] = ~np.any(A[c] @ V, axis=1)
        out[d] = ok
    return out

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k

def split3(B, n):
    """(split level j, list of the classes as lists of indices) or (None, None) if B never splits modulo powers of 3 dividing n"""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
    return None, None

def bad_count(B, n):
    t = bad_tab(B, n); acc = np.zeros(1 << (len(B) - 1), dtype=bool)
    for d in t: acc |= t[d]
    return 2 * int(acc.sum())

if __name__ == "__main__":
    # self-test against a slow direct computation with complex numbers on small cases, and on the named multisets
    import itertools, cmath, random
    random.seed(5)
    for trial in range(60):
        n = random.choice([9, 15, 21, 27, 45, 63, 105])
        m = random.choice([4, 5, 6, 7, 8])
        B = sorted(random.choice([0, 0, 1, 3, 5, 7, 9, 15, 21, random.randrange(n)]) % n for _ in range(m))
        t = bad_tab(B, n)
        for d in divisors(n):
            z = cmath.exp(2j * cmath.pi / d)
            for i, row in enumerate(signs(m)):
                val = sum(int(row[k]) * z ** (B[k] % d) for k in range(m))
                assert (abs(val) < 1e-9) == bool(t[d][i]), (B, n, d, i)
    print("self-test against complex arithmetic on 60 small multisets: equal")
    named = [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]
    print("the third referee's multiset on Z_2835:", bad_count(named, 2835))
