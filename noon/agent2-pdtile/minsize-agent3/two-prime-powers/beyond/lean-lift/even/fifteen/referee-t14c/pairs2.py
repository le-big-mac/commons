# First copy's pair test: two multisets C, C2 on one odd modulus n; pairs (eta, eta2) of signings that are bad at
# one common divisor d of n.  Counted from the definition with the test copy's exact remainders (tests/ex14.py:
# remtable, signs, divisors; nothing of the author's).  Statements set against the counts:
#   (7,7): pairs with sums not adding up to 0: at most 462; "sum +-3 on C with +-1/+-5 on C2" and the other order
#          do not both occur;   (9,5): at most 570;   (7,5): at most 128;   (5,5): at most 32;
#   (6,6): pairs not both of sum 0: at most 60.
# usage: pairs2.py kind seed seconds     kind in 77 95 75 55 66
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14c/tests')
from ex14 import remtable, signs, divisors, v3

kind = sys.argv[1]
seed = int(sys.argv[2])
secs = float(sys.argv[3])
m1, m2 = int(kind[0]), int(kind[1])
LIMIT = {'77': 462, '95': 570, '75': 128, '55': 32, '66': 60}[kind]
rng = random.Random(seed)
S1, S2 = signs(m1), signs(m2)
sum1 = S1.sum(axis=1).astype(np.int64)
sum2 = S2.sum(axis=1).astype(np.int64)
_dv = {}


def divs(n):
    if n not in _dv:
        _dv[n] = divisors(n)
    return _dv[n]


def badmat(A, n, S):
    Aarr = np.array(A, dtype=np.int64)
    return np.array([~(S @ remtable(d)[Aarr % d]).any(axis=1) for d in divs(n)])


def analyse(C, C2, n, minv3=0):
    b1 = badmat(C, n, S1)
    b2 = badmat(C2, n, S2)
    use = np.array([v3(d) >= minv3 for d in divs(n)])
    P = (b1[use].astype(np.int64).T @ b2[use].astype(np.int64)) > 0        # half x half
    # the four sign patterns: (eta, eta2), (-eta, -eta2): sums s1 + s2;  (eta, -eta2), (-eta, eta2): s1 - s2
    plus = (sum1[:, None] + sum2[None, :]) != 0
    minus = (sum1[:, None] - sum2[None, :]) != 0
    if kind == '66':
        cnt = 2 * int((P & plus).sum()) + 2 * int((P & minus).sum())   # not both of sum 0: s1, s2 even,
        # both 0 exactly when s1 + s2 = 0 and s1 - s2 = 0; pairs with s1 = -s2 != 0 are wanted too:
        nz = (sum1[:, None] != 0) | (sum2[None, :] != 0)
        cnt = 4 * int((P & nz).sum())
        return cnt, False, P
    cnt = 2 * int((P & plus).sum()) + 2 * int((P & minus).sum())
    both = False
    if kind == '77':
        a3 = np.abs(sum1) == 3
        a15 = (np.abs(sum1) == 1) | (np.abs(sum1) == 5)
        b3 = np.abs(sum2) == 3
        b15 = (np.abs(sum2) == 1) | (np.abs(sum2) == 5)
        o1 = P[np.ix_(a3, b15)].any()
        o2 = P[np.ix_(a15, b3)].any()
        both = bool(o1 and o2)
    return cnt, both, P


MODS = {'77': [135, 405, 315, 945, 225, 675, 45, 105, 525, 1575],
        '95': [135, 405, 315, 945, 225, 675, 45, 1215],
        '75': [135, 405, 315, 945, 225, 675, 45, 105],
        '55': [135, 405, 225, 675, 45, 75, 375, 1125],
        '66': [27, 81, 243, 135, 405, 45, 225, 63, 189, 729]}[kind]


def start(n, m):
    t = rng.random()
    if t < 0.3:
        return [rng.randrange(n) for _ in range(m)]
    pool = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4, 5, 7]))]
    step = [n // p for p in (3, 5, 7, 9, 25, 27) if n % p == 0]
    A = []
    while len(A) < m:
        b = rng.choice(pool)
        if rng.random() < 0.5:
            b = (b + rng.randrange(1, 9) * rng.choice(step)) % n
        A.append(b)
    return A


def move(A, other, n):
    A = A[:]
    i = rng.randrange(len(A))
    t = rng.random()
    if t < 0.25:
        A[i] = rng.randrange(n)
    elif t < 0.6:
        d = rng.choice(divs(n)[1:])
        j = rng.choice(A + other)
        A[i] = (j + d * rng.randrange(n // d)) % n
    elif t < 0.8:
        A[i] = rng.choice(A + other)
    else:
        p = rng.choice([p for p in (3, 5, 7, 9, 27, 25) if n % p == 0])
        A[i] = (A[i] + rng.randrange(1, p) * (n // p)) % n
    return A


t0 = time.time()
best = (-1, None)
nan = 0
nstart = 0
fails = 0
hist = {}
bothseen = 0
while time.time() - t0 < secs:
    n = rng.choice(MODS)
    C, C2 = start(n, m1), start(n, m2)
    cur, both, _ = analyse(C, C2, n)
    nstart += 1
    nan += 1
    stall = 0
    while stall < 150 and time.time() - t0 < secs:
        if rng.random() < 0.5:
            D, D2 = move(C, C2, n), C2
        else:
            D, D2 = C, move(C2, C, n)
        val, both, _ = analyse(D, D2, n)
        nan += 1
        if both:
            bothseen += 1
            fails += 1
            print('FAILURE both orders', n, sorted(D), sorted(D2), val, flush=True)
        if val > LIMIT:
            fails += 1
            print('FAILURE above', LIMIT, ':', val, n, sorted(D), sorted(D2), flush=True)
        if val >= cur:
            stall = 0 if val > cur else stall + 1
            C, C2, cur = D, D2, val
        else:
            stall += 1
    hist[cur] = hist.get(cur, 0) + 1
    if cur > best[0]:
        best = (cur, (n, sorted(C), sorted(C2)))
        print('record', cur, 'of', LIMIT, 'on Z_%d' % n, sorted(C), sorted(C2), flush=True)
print('kind %s seed %d: starts %d, pairs of multisets analysed %d, failures %d, both orders seen %d, seconds %d'
      % (kind, seed, nstart, nan, fails, bothseen, time.time() - t0))
print('   largest met %d (allowed %d) at %s' % (best[0], LIMIT, best[1]))
print('   ends of the climbs (value: climbs):', sorted(hist.items(), reverse=True)[:12])
