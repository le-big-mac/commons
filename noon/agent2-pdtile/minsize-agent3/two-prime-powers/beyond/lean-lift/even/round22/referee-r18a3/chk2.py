# Referee: a second count from the definition, in floating point (the sums  sum eps_b zeta^b  for every signing and every
# divisor, bad if below 1e-7 in absolute value), against the exact counter cnt22.py.
# usage: chk2.py n b1 b2 ... b22      (22 elements, the class of eighteen first)   or   chk2.py random SEED COUNT
import sys, random
import numpy as np
import cnt22 as L


def count_float(B, n):
    m = len(B)
    h = m // 2
    SL = L.sgn(h).astype(np.float64)
    SR = L.sgn(m - h).astype(np.float64)
    bad = np.zeros((1 << h, 1 << (m - h)), dtype=bool)
    for d in L.divisors(n):
        z = np.exp(2j * np.pi * np.array([b % d for b in B]) / d)
        l = SL @ z[:h]
        r = SR @ z[h:]
        bad |= np.abs(l[:, None] + r[None, :]) < 1e-7
    return int(bad.sum())


def count_exact(B, n):
    m = len(B)
    h = m // 2
    bad = L.bad_at(B, 1, h)
    for d in L.divisors(n):
        if d > 1:
            bad |= L.bad_at(B, d, h)
    return int(bad.sum())


if sys.argv[1] == 'random':
    rng = random.Random(int(sys.argv[2]))
    for _ in range(int(sys.argv[3])):
        n = rng.choice([945, 3465, 8505, 93555, 2835, 1485])
        m = rng.choice([12, 14, 16])
        # a multiset with structure: few distinct residues, so that many signings are bad
        base = [rng.randrange(n) for _ in range(m // 2)]
        B = []
        for b in base:
            B += [b, b if rng.random() < 0.7 else (b + rng.choice([n // 3, n // 5 if n % 5 == 0 else n // 3, n // 7 if n % 7 == 0 else n // 3])) % n]
        a, b = count_float(B, n), count_exact(B, n)
        print('n', n, 'm', m, 'float', a, 'exact', b, 'agree', a == b)
        assert a == b
else:
    n = int(sys.argv[1])
    B = [int(x) for x in sys.argv[2:]]
    a = count_float(B, n)
    print('n', n, 'elements', len(B), 'different values', len(set(B)), 'float count', a)
    if len(B) == 22:
        res = L.pieces(B, n)
        print('exact count', res['total'], 'pieces T, S, W, Np:', res['T'], res['S'], res['W'], res['Np'], 'XW', res['XW'], 'Z', res['Z'], 'NA', res['NA'], res['NA2'], 'agree', a == res['total'])
