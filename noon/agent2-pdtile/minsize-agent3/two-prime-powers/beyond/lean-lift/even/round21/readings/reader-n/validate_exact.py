"""Validation of exactn.py against plain exact cyclotomic arithmetic: for small multisets, every signing, every divisor d of n,
the signed mask sum eps_b X^(b mod d) is reduced modulo Phi_d(X) with integer polynomial division (Phi_d monic), and
'remainder zero' is compared with the forms of exactn.py.  Moduli: squarefree, with squares, even, divisible by 4 and 8."""
import random, sys, time
import numpy as np
from exactn import divisors, Signings, forms_at


def polydivmod_exact(a, b):
    """a, b lists of ints, lowest degree first, b monic: remainder of a by b"""
    a = a[:]
    db = len(b) - 1
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    return a[:db]


def polydiv_exact(a, b):
    a = a[:]
    db = len(b) - 1
    q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        q[i - db] = c
        if c:
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    assert not any(a[:db])
    return q


PHI = {}
def phi(d):
    if d not in PHI:
        a = [-1] + [0] * (d - 1) + [1]          # X^d - 1
        for e in divisors(d):
            if e < d:
                a = polydiv_exact(a, phi(e))
        PHI[d] = a
    return PHI[d]


def brute(B, n):
    m = len(B)
    out = {}
    for d in divisors(n):
        P = phi(d)
        bad = []
        for s in range(1 << m):
            a = [0] * max(d, len(P))
            for i, b in enumerate(B):
                a[b % d] += -1 if s >> i & 1 else 1
            if not any(polydivmod_exact(a, P)):
                bad.append(s)
        out[d] = bad
    return out


random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
t0 = time.time()
tests = 0; nonempty = 0; total_bad = 0
moduli = [15, 21, 30, 45, 60, 63, 75, 90, 105, 12, 18, 36, 24, 72, 210, 315, 180, 165, 195, 225, 120, 420, 1155]
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
    n = random.choice(moduli)
    m = random.randint(2, 9)
    kind = random.random()
    if kind < 0.4:
        B = [random.randrange(n) for _ in range(m)]
    elif kind < 0.8:
        # structured: sums of a few multiples of n/p, so that vanishing sums are frequent
        steps = [n // p for p in set(x for x in range(2, n + 1) if n % x == 0 and all(x % y for y in range(2, x)))]
        B = [sum(random.randrange(4) * random.choice(steps) for _ in range(random.randint(1, 3))) % n for _ in range(m)]
    else:
        base = [random.randrange(n) for _ in range(3)]
        B = [random.choice(base) for _ in range(m)]
    S = Signings(m)
    ref = brute(B, n)
    for d in divisors(n):
        mine = [int(x) for x in S.bad_at(B, d)]
        assert mine == ref[d], (n, B, d, mine[:5], ref[d][:5])
        tests += 1
        if ref[d]:
            nonempty += 1; total_bad += len(ref[d])
print('exactn.py against integer polynomial division by Phi_d: %d pairs (multiset, divisor) compared, %d with a nonempty bad set, %d bad signings in all; no difference; %.0f s'
      % (tests, nonempty, total_bad, time.time() - t0))
