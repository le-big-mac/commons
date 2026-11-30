"""Role T21.  A second counter for twenty-one elements, of my own and by another method, against lib21 (the
nineteen-element text's counter by slices): for two primes P = 1 (mod n) and an element g of order n modulo P, a
signing is taken as bad at d when  sum eps_b (g^(n/d))^b = 0  modulo both primes (a bad signing always passes; one
that is not bad passes by accident with a chance of about 1/P^2).  Compared divisor by divisor, all signings with
first sign +.  usage: cross21.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib21, setm21
M = 21
def is_prime(x):
    if x < 2: return False
    i = 2
    while i * i <= x:
        if x % i == 0: return False
        i += 1
    return True
def prime_and_root(n, start):
    P = start - start % n + 1
    while not is_prime(P): P += n
    f = lib21.factor(n)
    for a in range(2, 1000):
        g = pow(a, (P - 1) // n, P)
        if all(pow(g, n // p, P) != 1 for p in f): return P, g
    raise ValueError
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time(); A = lib21.signs(M).astype(np.int64)
n_all = 0; n_div = 0; n_bad = 0; kinds = {}
MODS = [105, 1155, 315, 525, 735, 1365, 3465, 15015, 5775, 1785, 1995, 255255, 19635]
while time.time() - t0 < SECS:
    if rng.random() < 0.5:
        n = rng.choice(MODS); B = [rng.randrange(n) for _ in range(M)] if rng.random() < 0.3 else None; kind = 'random residues'
        if B is None:
            # a few classes at each prime power: structured
            f = lib21.factor(n); mods = [p ** a for p, a in f.items()]; cols = []
            for pe in mods:
                vals = [rng.randrange(pe) for _ in range(rng.choice([2, 3, 4]))]; cols.append([rng.choice(vals) if rng.random() < 0.8 else rng.randrange(pe) for _ in range(M)])
            B = [lib21.crt([c[t] for c in cols], mods) for t in range(M)]; kind = 'few classes at each prime power'
    else:
        exps = {3: rng.choice([1, 2]), 5: 1, 7: 1, 11: 1, 13: rng.choice([0, 1]), 17: rng.choice([0, 0, 1])}
        B, n = setm21.build(rng, exps, disjoint=rng.random() < 0.8, m=M); kind = 'setting M'
    (P1, g1), (P2, g2) = prime_and_root(n, 2 ** 31), prime_and_root(n, 2 ** 31 + 10 ** 8)
    for d in lib21.divisors(n):
        v1 = np.array([pow(g1, (n // d) * b, P1) for b in B], dtype=np.int64); v2 = np.array([pow(g2, (n // d) * b, P2) for b in B], dtype=np.int64)
        other = ((A @ v1) % P1 == 0) & ((A @ v2) % P2 == 0)
        mine = np.zeros(A.shape[0], bool); mine[lib21.bad_at(B, d)] = True
        assert (mine == other).all(), ('the two counters differ', B, n, d)
        n_div += 1; n_bad += int(mine.sum())
    n_all += 1; kinds[kind] = kinds.get(kind, 0) + 1
print('seed %s, %d s: multisets of twenty-one elements: %d (%s); divisors compared: %d; the set of the signings bad at d by lib21 equals the set by the test modulo two primes for every divisor d of the modulus (asserted); signings bad at a divisor, summed over the divisors: %d' % (sys.argv[1], int(time.time() - t0), n_all, sorted(kinds.items()), n_div, 2 * n_bad))
