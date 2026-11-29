# The test copy's own exact counter, from the definition (nothing imported from the author's programs or count14/eng).
# A signing eps of the multiset B on Z_n is bad at d (d | n) if sum_b eps_b x^(b mod d) is divisible by the cyclotomic
# polynomial Phi_d, i.e. the sum vanishes at the primitive d-th roots of unity.  Remainders are integer vectors;
# the products are done in float64 on small integers (exact: all values far below 2^53; asserted).
import sys, math, random
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def polydiv_exact(a, b):
    # a / b for integer coefficient lists (low to high), b monic; the remainder must be 0
    a = a[:]
    db = len(b) - 1
    q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    assert all(x == 0 for x in a), "division not exact"
    return q


_cyc = {}


def cyclo(d):
    if d not in _cyc:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                num = polydiv_exact(num, cyclo(e))
        assert num[-1] == 1
        _cyc[d] = num
    return _cyc[d]


_rem = {}


def remtable(d):
    # row r: the remainder of x^r modulo Phi_d, r = 0..d-1
    if d not in _rem:
        phi = cyclo(d)
        k = len(phi) - 1
        cur = [1] + [0] * (k - 1)
        rows = []
        for r in range(d):
            rows.append(cur)
            nxt = [0] + cur
            c = nxt[k]
            if c:
                nxt = [nxt[j] - c * phi[j] for j in range(k + 1)]
            cur = nxt[:k]
        arr = np.array(rows, dtype=np.int64)
        assert np.abs(arr).max() < 2 ** 30
        _rem[d] = arr.astype(np.float64)
    return _rem[d]


_signs = {}


def signs(m):
    # all signings with first sign +, as rows
    if m not in _signs:
        H = 1 << (m - 1)
        idx = np.arange(H)
        S = np.ones((H, m), dtype=np.float64)
        for j in range(1, m):
            S[:, j] = 1 - 2 * ((idx >> (j - 1)) & 1)
        _signs[m] = S
    return _signs[m]


def v3(x):
    k = 0
    while x % 3 == 0:
        x //= 3
        k += 1
    return k


def bad_sets(B, n):
    S = signs(len(B))
    Barr = np.array(B, dtype=np.int64)
    out = {}
    for d in divisors(n):
        M = remtable(d)[Barr % d]            # len(B) x phi(d)
        res = S @ M
        out[d] = ~res.any(axis=1)
    return out


def split_of(B, n):
    a = v3(n)
    for j in range(1, a + 1):
        cl = {}
        for b in B:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return j, tuple(sorted(cl.values(), reverse=True))
    return None, (len(B),)


def analyse(B, n):
    bad = bad_sets(B, n)
    H = len(bad[1])
    F0 = bad[1]
    j0, sizes = split_of(B, n)
    anyb = np.zeros(H, dtype=bool)
    N = np.zeros(H, dtype=bool)
    II = np.zeros(H, dtype=bool)
    III = np.zeros(H, dtype=bool)
    low = np.zeros(H, dtype=bool)
    for d, s in bad.items():
        anyb |= s
        t = v3(d)
        if t == 0:
            N |= s
        elif j0 is not None:
            if t == j0:
                II |= s
            elif t > j0:
                III |= s
            else:
                low |= s
        else:
            low |= s
    nF = ~F0
    return dict(total=2 * int(anyb.sum()), f0=2 * int(F0.sum()), beyond=2 * int((anyb & nF).sum()),
                Np=2 * int((N & nF).sum()), II0=2 * int((II & nF).sum()), III0=2 * int((III & nF).sum()),
                IInotN=2 * int((II & nF & ~N).sum()), lowNotN=2 * int((low & ~N).sum()),
                IIx=2 * int((II & nF & ~N).sum()), IIIx=2 * int((III & nF & ~N).sum()),
                j0=j0, split=sizes)


def floatcount(B, n, tol=1e-8):
    # from the definition in floating point: every n-th root of unity
    m = len(B)
    H = 1 << m
    idx = np.arange(H)
    S = np.ones((H, m))
    for j in range(m):
        S[:, j] = 1 - 2 * ((idx >> j) & 1)
    Barr = np.array(B)
    best = np.full(H, np.inf)
    for k in range(n):
        z = np.exp(2j * np.pi * k * Barr / n)
        v = np.abs(S @ z)
        np.minimum(best, v, out=best)
    cnt = int((best < tol).sum())
    gap = float(best[best >= tol].min()) if cnt < H else float('nan')
    return cnt, float(best[best < tol].max()) if cnt else 0.0, gap


if __name__ == '__main__':
    named = [
        ('4046 on Z_945', 945, [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]),
        ('4044 on Z_135', 135, [19, 19, 28, 28, 51, 51, 56, 56, 112, 112, 115, 115, 118, 118]),
        ('4038 on Z_135', 135, [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110]),
    ]
    for name, n, B in named:
        st = analyse(B, n)
        fc = floatcount(B, n)
        print(name, B)
        print('   exact:', st)
        print('   floating point: bad %d (largest modulus taken as 0: %.2e; smallest other: %.2e)  %s'
              % (fc[0], fc[1], fc[2], 'EQUAL' if fc[0] == st['total'] else 'DIFFERENT'))
    rng = random.Random(7)
    neq = 0
    ntest = 0
    for n in (45, 135, 105, 63, 225, 315):
        for t in range(4):
            m = rng.choice([6, 9, 11, 14, 14])
            pool = [rng.randrange(n) for _ in range(rng.choice([3, 5, 8, 40]))]
            B = sorted(rng.choice(pool) for _ in range(m))
            st = analyse(B, n)
            fc = floatcount(B, n)
            ntest += 1
            ok = fc[0] == st['total']
            neq += ok
            print('random', n, B, 'exact', st['total'], 'float', fc[0], 'EQUAL' if ok else 'DIFFERENT')
    print('random multisets compared with the floating-point count: %d, equal: %d' % (ntest, neq))
