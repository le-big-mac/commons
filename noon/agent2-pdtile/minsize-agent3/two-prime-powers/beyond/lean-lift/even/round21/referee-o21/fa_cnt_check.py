# Copy A of the referee: the counter of fa_lib.py against the DEFINITION: a signing is bad at d if the polynomial
# sum of eps_b X^(b mod d) is divisible by the d-th cyclotomic polynomial (integer long division), for small multisets.
import sys, random, itertools, time
from fa_lib import Signings, divisors


def polydivmod_monic(a, b):
    a = a[:]
    db = len(b) - 1
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            for k in range(db + 1):
                a[i - db + k] -= c * b[k]
    return a[:db]


def polydiv_exact(a, b):
    a = a[:]
    db = len(b) - 1
    q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        q[i - db] = c
        if c:
            for k in range(db + 1):
                a[i - db + k] -= c * b[k]
    assert not any(a), "inexact"
    return q


CYC = {}


def cyclo(d):
    if d in CYC:
        return CYC[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = polydiv_exact(num, cyclo(e))
    CYC[d] = num
    return num


def bad_by_definition(B, d, eps):
    a = [0] * d
    for b, e in zip(B, eps):
        a[b % d] += e
    if d == 1:
        return a[0] == 0
    r = polydivmod_monic(a, cyclo(d))
    return not any(r)


seed = int(sys.argv[1])
secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
cases = 0
pairs = 0
nonempty = 0
MODS = [15, 21, 35, 45, 63, 75, 105, 175, 245, 315, 147, 225, 385, 525, 735, 1225, 343, 125, 1715]
while time.time() - t0 < secs:
    n = rng.choice(MODS)
    m = rng.randint(2, 11)
    style = rng.random()
    if style < 0.4:
        B = [rng.randrange(n) for _ in range(m)]
    elif style < 0.7:
        # few residues modulo each prime power: more bad signings
        ds = divisors(n)
        d = rng.choice([x for x in ds if x > 1])
        B = [(rng.randrange(3) * (n // d) * rng.randrange(1, 4) + rng.randrange(d) * rng.choice([0, 1, d])) % n
             for _ in range(m)]
    else:
        base = [rng.randrange(n) for _ in range(3)]
        steps = [n // p for p in set(q for x in [n] for q in [3, 5, 7, 11] if n % q == 0)]
        B = [(rng.choice(base) + rng.choice(steps) * rng.randrange(0, 7)) % n for _ in range(m)]
    S = Signings(B, n)
    for d in divisors(n):
        got = set(int(k) for k in S.bad_at(d))
        want = set()
        for k in range(1 << (m - 1)):
            eps = [1] + [1 - 2 * ((k >> (j - 1)) & 1) for j in range(1, m)]
            if bad_by_definition(B, d, eps):
                want.add(k)
        assert got == want, (B, n, d, sorted(got)[:5], sorted(want)[:5])
        pairs += 1
        if want:
            nonempty += 1
    cases += 1
print("seed %d: multisets of 2 to 11 elements: %d; (multiset, divisor) pairs compared: %d, of them with a bad signing: %d; "
      "the counter by slices and the definition by division by the cyclotomic polynomial gave the same set every time"
      % (seed, cases, pairs, nonempty))
