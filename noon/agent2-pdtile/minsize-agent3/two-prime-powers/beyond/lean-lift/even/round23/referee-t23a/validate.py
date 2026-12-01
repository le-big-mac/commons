# Validation of ex23.py against the bare definition on small cases:
# for each d | n and each signing, sum_b eps_b X^(b mod d) reduced modulo the cyclotomic polynomial Phi_d(X), integers.
import sys, random, itertools
import numpy as np
from ex23 import MS, bad_at, divisors, uni, EMPTY

def polydiv_exact(a, b):
    a = list(a); q = [0]*(len(a)-len(b)+1)
    for i in range(len(a)-len(b), -1, -1):
        c = a[i+len(b)-1]//b[-1]
        q[i] = c
        for j, bj in enumerate(b): a[i+j] -= c*bj
    assert all(x == 0 for x in a)
    return q

_phi = {}
def phi(d):
    if d in _phi: return _phi[d]
    p = [-1] + [0]*(d-1) + [1]
    for e in range(1, d):
        if d % e == 0: p = polydiv_exact(p, phi(e))
    _phi[d] = p
    return p

def powers_mod(d):
    P = phi(d); deg = len(P)-1
    out = []; cur = [1] + [0]*(deg-1) if deg > 0 else []
    for r in range(d):
        out.append(list(cur))
        nxt = [0] + cur          # times X, degree deg
        c = nxt[deg]
        nxt = [nxt[j] - c*P[j] for j in range(deg)]
        cur = nxt
    return np.array(out, dtype=np.int64)   # d x deg

def direct_bad(n, els, d):
    m = len(els)
    V = powers_mod(d)[[b % d for b in els]]      # m x deg
    idx = np.arange(1 << m, dtype=np.int64)
    S = np.stack([((idx >> j) & 1)*2 - 1 for j in range(m)], axis=1)
    val = S @ V
    return idx[(val == 0).all(axis=1)].astype(np.int32)

def main(seed, cases):
    rng = random.Random(seed)
    mods = [{3:1,5:1,7:1}, {3:2,5:1}, {3:1,5:1,11:1}, {3:1,11:1,13:1}, {3:2,5:1,7:1}, {5:2,3:1}, {3:1,5:1,7:1,11:1},
            {3:3,5:1}, {11:2,3:1}, {3:1,7:2}, {5:1,7:1,11:1}, {3:2,5:2}, {3:1,13:1,5:1}]
    nfail = 0; tot = 0; nonempty = 0
    for c in range(cases):
        k = rng.choice(mods); m = rng.randint(4, 13)
        res = {}
        for p, e in k.items():
            # structured residues: few classes, so that many bad signings exist
            pool = [rng.randrange(p**e) for _ in range(rng.randint(1, min(p**e, p+2)))]
            if rng.random() < 0.4: pool = list(range(p)) if e == 1 else [x*p**(e-1)+pool[0] % p**(e-1) for x in range(p)]
            res[p] = [rng.choice(pool) for _ in range(m)]
        B = MS(m, k, res)
        n, els = B.integers()
        for dexp in divisors(B):
            d = 1
            for p, i in dexp: d *= p**i
            if d == 1:
                continue
            # two orders of the primes in my machinery
            a1 = np.sort(bad_at(B, list(dexp)))
            a2 = np.sort(bad_at(B, list(reversed(dexp))))
            a0 = np.sort(direct_bad(n, els, d))
            tot += 1
            if len(a0): nonempty += 1
            if not (np.array_equal(a0, a1) and np.array_equal(a0, a2)):
                nfail += 1
                print('FAIL', n, els, d, len(a0), len(a1), len(a2))
    print('validate: seed', seed, 'multisets', cases, 'pairs (multiset, divisor > 1) compared', tot,
          'with a nonempty exact set', nonempty, 'failures', nfail)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
