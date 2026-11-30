# A second, slow program straight from the definition, to check ref18core.py:
# "bad at d" = the polynomial sum_b eps_b X^(b mod d) is divisible by the d-th cyclotomic polynomial Phi_d,
# with Phi_d computed by exact integer division of X^d - 1 by the Phi_e (e | d, e < d), and X^r mod Phi_d by
# repeated multiplication by X and subtraction of a multiple of Phi_d (integers throughout).
import sys
import numpy as np
from ref18core import divisors, bad_at, sums_on


def polydiv_exact(num, den):
    num = list(num)
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]
        assert c * den[-1] == num[i + len(den) - 1]
        q[i] = c
        for j, dj in enumerate(den):
            num[i + j] -= c * dj
    assert all(x == 0 for x in num)
    return q


_phi = {}


def cyclo(d):
    if d in _phi:
        return _phi[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = polydiv_exact(num, cyclo(e))
    _phi[d] = num
    return num


def remtable(d):
    ph = np.array(cyclo(d), dtype=np.int64)
    deg = len(ph) - 1
    assert ph[-1] == 1
    T = np.zeros((d, deg), dtype=np.int64)
    cur = np.zeros(deg, dtype=np.int64)
    if deg == 0:
        return T
    cur[0] = 1
    for r in range(d):
        T[r] = cur
        top = cur[-1]
        nxt = np.zeros(deg, dtype=np.int64)
        nxt[1:] = cur[:-1]
        nxt -= top * ph[:-1]
        cur = nxt
    return T


def bad_direct(B, d):
    m = len(B)
    T = remtable(d)
    V = np.array([T[b % d] for b in B], dtype=np.int64)
    out = np.zeros(1 << m, dtype=bool)
    if V.shape[1] == 0:      # d = 1: Phi_1 = X - 1, remainder is the value at 1
        return sums_on(m, list(range(m))) == 0
    step = 1 << 12
    for lo in range(0, 1 << m, step):
        a = np.arange(lo, min(lo + step, 1 << m))
        S = np.array([1 - 2 * ((a >> t) & 1) for t in range(m)], dtype=np.int64).T
        out[lo:lo + len(a)] = ~((S @ V).any(axis=1))
    return out


if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    tested = 0
    for n, m, reps in [(45, 8, 30), (105, 9, 30), (315, 10, 20), (75, 10, 20), (525, 12, 6), (135, 12, 6), (945, 12, 4)]:
        for _ in range(reps):
            B = sorted(int(x) for x in rng.integers(0, n, size=m))
            if rng.random() < 0.7:   # structured: pairs, so that bad signings exist at many divisors
                h = [int(x) for x in rng.choice([n // p * t for p in (3, 5, 7) if n % p == 0 for t in range(p)] +
                                                [int(x) for x in rng.integers(0, n, size=4)], size=m)]
                B = sorted(h)
            for d in divisors(n):
                x = bad_at(B, d)
                y = bad_direct(B, d)
                assert (x == y).all(), (n, B, d)
                tested += 1
    print('pairs (multiset, divisor) on which the two programs agree:', tested)
    # the brief's multiset, every divisor of 2835, all 2^18 signings, by the slow program
    B = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
    n = 2835
    tot = np.zeros(1 << 18, dtype=bool)
    for d in divisors(n):
        x = bad_at(B, d)
        y = bad_direct(B, d)
        assert (x == y).all(), d
        tot |= y
    s = sums_on(18, list(range(18)))
    print('brief multiset: bad', int(tot.sum()), 'sum 0:', int((s == 0).sum()), 'outside sum 0:', int((tot & (s != 0)).sum()))
