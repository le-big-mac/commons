# Referee: the tensor counter (tens19.bad_at) against the rawest definition on small moduli:
# sum eps_b X^(b mod d) reduced modulo the cyclotomic polynomial Phi_d(X) by exact integer division.
import sys, random, time
import numpy as np
from tens19 import divisors, bad_at, signs_full

def polydivexact(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]
        assert c % den[-1] == 0
        c //= den[-1]
        q[i] = c
        if c:
            for j, dj in enumerate(den):
                num[i + j] -= c * dj
    assert not any(num)
    return q

_phi = {}
def cyclo(d):
    if d not in _phi:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                num = polydivexact(num, cyclo(e))
        _phi[d] = num
    return _phi[d]

def powers_mod_phi(d):
    """matrix R[r] = coefficients of X^r mod Phi_d, r = 0..d-1"""
    phi = cyclo(d)
    deg = len(phi) - 1
    assert phi[-1] == 1
    R = np.zeros((d, deg), dtype=np.int64)
    cur = np.zeros(deg, dtype=np.int64)
    cur[0] = 1
    low = np.array(phi[:-1], dtype=np.int64)
    for r in range(d):
        R[r] = cur
        top = cur[-1]
        nxt = np.zeros(deg, dtype=np.int64)
        nxt[1:] = cur[:-1]
        nxt -= top * low
        cur = nxt
    return R

def main():
    seed, seconds = int(sys.argv[1]), float(sys.argv[2])
    rnd = random.Random(seed)
    moduli = [105, 315, 225, 441, 1155, 495, 363, 735, 135, 195, 1575, 2205, 3465, 1365, 5005, 847, 1183, 27, 125, 2695]
    t0 = time.time()
    nm = nd = nbad = 0
    R = {}
    while time.time() - t0 < seconds:
        n = rnd.choice(moduli)
        m = rnd.randint(3, 11)
        kind = rnd.random()
        if kind < 0.5:
            B = [rnd.randrange(n) for _ in range(m)]
        else:
            # few classes: multiples of a divisor plus a shift, so that bad signings are frequent
            ds = [e for e in divisors(n) if 1 < e < n]
            e = rnd.choice(ds)
            B = [(rnd.randrange(n // e) * e + rnd.choice([0, 0, 0, 1]) * rnd.randrange(n)) % n for _ in range(m)]
        S = signs_full(m)
        for d in divisors(n):
            if d not in R:
                R[d] = powers_mod_phi(d)
            M = R[d][[b % d for b in B]]            # m x deg
            vals = S.astype(np.int64) @ M           # all signings
            raw = np.nonzero(~vals.any(axis=1))[0]
            mine = bad_at(B, d, half=False)
            assert np.array_equal(raw, mine), (n, B, d)
            nd += 1
            nbad += len(raw)
        nm += 1
    print(f"seed {seed}, {int(time.time() - t0)} s: multisets {nm} (3 to 11 elements, {len(moduli)} moduli), pairs (multiset, divisor) {nd}: "
          f"the set of signings bad at d by reduction modulo Phi_d = the set by the tensor counter in every one; "
          f"bad (signing, divisor) pairs met: {nbad}")

main()
