# cb_valid.py -- validation of cb_lib's counter against the definition by polynomial arithmetic modulo the
# cyclotomic polynomial (small multisets, small moduli), and two known values.
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from cb_lib import *


def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def polydivexact(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1] // b[-1]
        q[i] = c
        for j, y in enumerate(b):
            a[i + j] -= c * y
    assert all(x == 0 for x in a)
    return q


def mobius(n):
    f = factorint(n)
    if any(k > 1 for k in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def cyclo(d):
    num, den = [1], [1]
    for k in divisors(d):
        mu = mobius(d // k)
        pk = [-1] + [0] * (k - 1) + [1]
        if mu == 1:
            num = polymul(num, pk)
        elif mu == -1:
            den = polymul(den, pk)
    return polydivexact(num, den)


def reduce_powers(d):
    """x^b mod Phi_d for b = 0..d-1 as integer vectors of length phi(d)."""
    Phi = cyclo(d)
    deg = len(Phi) - 1
    vecs = []
    cur = [1] + [0] * (deg - 1) if deg >= 1 else []
    for b in range(d):
        vecs.append(cur[:])
        nxt = [0] + cur
        c = nxt[deg]
        nxt = nxt[:deg]
        if c:
            for j in range(deg):
                nxt[j] -= c * Phi[j]
        cur = nxt
    return np.array(vecs, dtype=np.int64)


def bad_by_definition(B, n, d):
    m = len(B)
    V = reduce_powers(d)
    rows = V[[b % d for b in B]]            # m x phi
    size = 1 << (m - 1)
    idx = np.arange(size, dtype=np.int64)
    acc = np.tile(rows[0], (size, 1))
    for j in range(1, m):
        sg = 1 - 2 * ((idx >> (j - 1)) & 1)
        acc += sg[:, None] * rows[j][None, :]
    return ~acc.any(axis=1)


def main():
    rng = random.Random(7)
    ncase = 0
    ndiv = 0
    nbad = 0
    for trial in range(60):
        n = rng.choice([35, 105, 175, 245, 385, 45, 63, 525, 147, 75, 1225, 315])
        m = rng.choice([8, 9, 10, 11, 12])
        style = rng.random()
        f = factorint(n)
        B = []
        # few residues per prime power, so that bad signings exist
        pools = {}
        for p, k in f.items():
            pk = p ** k
            if style < 0.5:
                pools[pk] = [rng.randrange(pk) for _ in range(rng.choice([2, 3, p, p + 1]))]
            else:
                pools[pk] = list(range(0, pk, max(1, pk // p))) + [rng.randrange(pk) for _ in range(2)]
        for _ in range(m):
            B.append(crt_build(n, {pk: rng.choice(v) for pk, v in pools.items()}))
        C = Count(B, n)
        for d in divisors(n):
            mine = C.bad(d)
            ref = bad_by_definition(B, n, d)
            assert (mine == ref).all(), (B, n, d)
            ndiv += 1
            nbad += int(ref.sum())
        ncase += 1
    print("validation against the definition (polynomials modulo the cyclotomic polynomial): multisets", ncase,
          "pairs (multiset, divisor)", ndiv, "bad half-signings met", nbad, ": all equal")
    # N22's multiset on Z_5005 (its line 246): N' = 8206 claimed
    B = [6, 108, 115, 387, 853, 1127, 1235, 1376, 1520, 1684, 1789, 2292, 2793, 3821, 3859, 4172, 4345, 4444, 4485, 4550, 4663, 4771]
    n = 5005
    C = Count(B, n)
    F0 = C.bad(1)
    N = C.zeros.copy()
    by = {}
    for d in divisors(n):
        if d == 1:
            continue
        x = C.bad(d) & ~F0
        new = x & ~N
        if new.any():
            by[d] = cnt(new)
        N |= x
    print("N22's multiset on Z_5005: |N'| =", cnt(N), "by least divisor (outside sum 0):", by)
    for p in (5, 7, 11, 13):
        print("  classes modulo", p, sizes_of(level_groups(B, p, 1)))
    # N22's by-product multiset on Z_31185, reduced modulo 385 for N'
    B = [1757, 4036, 4592, 5541, 5774, 6497, 6893, 12541, 16424, 16883, 16955, 17837, 19010, 20597, 22625, 22784, 23432, 23903, 24929, 25388, 27515, 28221]
    n = 385
    C = Count(B, n)
    F0 = C.bad(1)
    N = C.zeros.copy()
    by = {}
    for d in divisors(n):
        if d == 1:
            continue
        x = C.bad(d) & ~F0
        new = x & ~N
        if new.any():
            by[d] = cnt(new)
        N |= x
    print("N22's multiset of Z_31185 reduced modulo 385: |N'| =", cnt(N), "by least divisor (outside sum 0):", by)


main()
