# Referee's own exact counter, from the definition.
# A signing eps of the multiset B (elements of Z_n) is bad at d | n  iff  sum_b eps_b X^(b mod d) = 0 modulo the
# d-th cyclotomic polynomial (integer coefficients).  All signings are covered by a split in two halves:
# the half sums are integer vectors; a signing is bad iff the two half sums cancel exactly (rows compared exactly).
import numpy as np
from functools import lru_cache


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@lru_cache(maxsize=None)
def cyclo(d):
    # coefficients of Phi_d, lowest first, by exact division of X^d - 1 by the Phi_e, e | d, e < d
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            den = cyclo(e)
            q = [0] * (len(num) - len(den) + 1)
            num = list(num)
            for k in range(len(q) - 1, -1, -1):
                c = num[k + len(den) - 1]  # den is monic
                q[k] = c
                if c:
                    for j, dj in enumerate(den):
                        num[k + j] -= c * dj
            assert not any(num), (d, e)
            num = q
    return tuple(num)


@lru_cache(maxsize=None)
def powvecs(d):
    # row r = X^r modulo Phi_d, r = 0 .. d-1, as integer vectors of length phi(d)
    phi = cyclo(d)
    k = len(phi) - 1
    out = np.zeros((d, k), dtype=np.int64)
    v = [0] * k
    if k == 0:
        return out
    v[0] = 1
    for r in range(d):
        out[r] = v
        top = v[-1]
        v = [0] + v[:-1]
        if top:
            for j in range(k):
                v[j] -= top * phi[j]
    return out


_SG = {}


def _signs(h):
    if h not in _SG:
        codes = np.arange(1 << h)
        bits = ((codes[:, None] >> np.arange(h)[None, :]) & 1)
        _SG[h] = (1 - 2 * bits).astype(np.int64)
    return _SG[h]


def bad_at(B, d):
    """boolean array over all 2^m signings (bit j of the code set: element j has sign -1): bad at d."""
    m = len(B)
    h = m // 2
    V = powvecs(d)[[b % d for b in B]] if d > 1 else np.ones((m, 1), dtype=np.int64)
    SA = _signs(h) @ V[:h]
    SB = _signs(m - h) @ V[h:]
    allrows = np.vstack([SB, -SA])
    _, inv = np.unique(allrows, axis=0, return_inverse=True)
    inv = np.asarray(inv).reshape(-1)
    ib, ia = inv[: SB.shape[0]], inv[SB.shape[0]:]
    out = np.zeros(1 << m, dtype=bool)
    order_b = np.argsort(ib, kind="stable")
    sb = ib[order_b]
    lo = np.searchsorted(sb, ia, side="left")
    hi = np.searchsorted(sb, ia, side="right")
    for a in np.nonzero(hi > lo)[0]:
        out[a + (order_b[lo[a]:hi[a]] << h)] = True
    return out


_PC = {}


def sums(m):
    if m not in _PC:
        codes = np.arange(1 << m)
        pc = np.zeros(1 << m, dtype=np.int64)
        for j in range(m):
            pc += (codes >> j) & 1
        _PC[m] = m - 2 * pc
    return _PC[m]


def all_bad(B, n, divs=None):
    return {d: bad_at(B, d) for d in (divs or divisors(n))}


def brute_bad_at(B, d):
    # slow check of bad_at for small m: every signing, exact integer vector
    m = len(B)
    V = powvecs(d)[[b % d for b in B]] if d > 1 else np.ones((m, 1), dtype=np.int64)
    S = _signs(m) @ V
    return ~S.any(axis=1)


if __name__ == "__main__":
    import random
    rng = random.Random(5)
    assert cyclo(15) == (1, -1, 0, 1, -1, 1, 0, -1, 1)
    for n in (15, 21, 35, 45, 63, 105):
        for _ in range(6):
            B = [rng.randrange(n) if rng.random() < .5 else rng.choice([0, 1, 5, 7, 9, 15]) % n for _ in range(12)]
            for d in divisors(n):
                assert (bad_at(B, d) == brute_bad_at(B, d)).all(), (n, B, d)
    # the brief's multiset: 219190, with the count by least divisor
    B = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
    n = 2835
    seen = np.zeros(1 << 20, dtype=bool)
    byleast = {}
    for d in divisors(n):
        x = bad_at(B, d)
        byleast[d] = int((x & ~seen).sum())
        seen |= x
    print("brief's multiset:", int(seen.sum()), {d: c for d, c in byleast.items() if c})
    assert int(seen.sum()) == 219190
    print("self-test passed")
