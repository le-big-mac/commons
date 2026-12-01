# The referee's counter (rk_lib.bad_at) against the definition: sum eps_b x^b reduced modulo the d-th cyclotomic
# polynomial, in integers, for every divisor d of n and every signing with first sign +.
import sys, random, time
import numpy as np
sys.path.insert(0, '.')
import rk_lib as L

def pdiv(a, b):  # exact division of integer polynomials (lists, low degree first), b monic
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]; q[i] = c
        if c:
            for j, bj in enumerate(b): a[i + j] -= c * bj
    assert not any(a)
    return q

_cyc = {}
def cyclo(d):
    if d not in _cyc:
        a = [-1] + [0] * (d - 1) + [1]
        for e in range(1, d):
            if d % e == 0: a = pdiv(a, cyclo(e))
        _cyc[d] = a
    return _cyc[d]

def powers_mod(d):
    c = cyclo(d); phi = len(c) - 1
    R = np.zeros((d, phi), dtype=np.int64)
    v = np.zeros(phi, dtype=np.int64); v[0] = 1
    low = np.array(c[:-1], dtype=np.int64)
    for j in range(d):
        R[j] = v
        top = v[-1]; v = np.roll(v, 1); v[0] = 0; v -= top * low
    return R

def from_definition(B, d):
    m = len(B); R = powers_mod(d) if d > 1 else np.ones((1, 1), dtype=np.int64)
    X = R[[b % d for b in B]]
    codes = np.arange(1 << (m - 1), dtype=np.int64)
    S = np.ones((codes.size, m), dtype=np.int64)
    for i in range(1, m): S[:, i] = 1 - 2 * ((codes >> (i - 1)) & 1)
    V = S @ X
    return set(np.flatnonzero(~V.any(axis=1)).tolist())

def main(seed, secs):
    rnd = random.Random(seed); t0 = time.time(); cases = 0; nb = 0; nz = 0; byn = {}
    mods = [45, 63, 75, 105, 135, 225, 315, 165, 195, 495, 1155, 429, 143, 1001, 2145, 363, 507, 33, 39, 231, 273, 525, 585]
    while time.time() - t0 < secs:
        n = rnd.choice(mods); fac = L.factor(n)
        m = rnd.choice([6, 7, 8, 9, 10, 11, 12, 13, 14]) if max(fac) >= 11 else rnd.choice([5, 6, 7, 8, 9, 10, 11])
        digs = {}
        for p, e in fac.items():
            pe = p ** e
            style = rnd.random()
            if style < 0.4 and m >= p:   # make a full group with many single elements
                perm = list(range(m)); rnd.shuffle(perm); r = [0] * m
                for t, i in enumerate(perm): r[i] = (t if t < p else rnd.choice([0, 0, 1, rnd.randrange(p)])) % p
                if e > 1: r = [x + p * rnd.choice([0, 0, rnd.randrange(p)]) for x in r] if rnd.random() < 0.5 else [rnd.choice([0, 1]) + p * x for x in r]
                digs[p] = [x % pe for x in r]
            else:
                pool = [rnd.randrange(pe) for _ in range(rnd.choice([2, 3, 4, p, p + 2]))]
                digs[p] = [rnd.choice(pool) for _ in range(m)]
        nn, B = L.crt_build(digs, fac); assert nn == n
        for d in L.divisors(fac):
            dd = 1
            for p, k in d: dd *= p ** k
            mine = set(L.bad_at(B, d).tolist())
            ref = from_definition(B, dd)
            assert mine == ref, (n, B, dd, len(mine), len(ref))
            cases += 1; nb += len(ref); nz += bool(ref)
        byn[n] = byn.get(n, 0) + 1
    print('seed %d: multisets %d; (multiset, divisor) cases with the set of bad signings from the definition EQUAL to rk_lib.bad_at (ASSERTED): %d; of them nonempty: %d; signings in all: %d' % (seed, sum(byn.values()), cases, nz, nb))
    print('by modulus:', sorted(byn.items()))

main(int(sys.argv[1]), float(sys.argv[2]))
