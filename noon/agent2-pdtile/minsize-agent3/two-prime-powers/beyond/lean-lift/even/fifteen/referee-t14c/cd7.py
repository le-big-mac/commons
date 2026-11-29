# First copy: the statements (C) and (D) of the proof of T12's Lemma X, tested directly for multisets of seven
# elements, from the definition (exact remainders of tests/ex14.py):
#   A of seven elements, i its live level of 5 (if any), eta bad at d, k = v_5(d):
#   (C) if eta has sum +-3 and i exists, then i > k;   (D) if eta has sum +-1 or +-5, then i exists and i <= k.
# Also Lemma 7s' list of sums (+-3, +-1/+-5, +-7) and the numbers 20, 6, 2.
# usage: cd7.py seed seconds
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14c/tests')
from ex14 import remtable, signs, divisors

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
S = signs(7)
ssum = np.abs(S.sum(axis=1)).astype(np.int64)


def vp(p, d):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k


def live5(A, n):
    out = []
    i = 1
    while n % 5 ** i == 0:
        g = {}
        for b in A:
            g.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(c) == 5 for c in g.values()):
            out.append(i)
        i += 1
    return out


def crt(n, parts):
    # parts: list of (prime power q with q || n, residue); the unique b mod n
    b = 0
    for q, r in parts:
        m = n // q
        b = (b + r * m * pow(m, -1, q)) % n
    return b


def build(n):
    a3, a5, a7 = vp(3, n), vp(5, n), vp(7, n)
    q3, q5, q7 = 3 ** a3, 5 ** a5, 7 ** a7
    i = rng.randrange(1, a5 + 1)
    shape = rng.choice([(3, 1, 1, 1, 1), (2, 2, 1, 1, 1), (1, 1, 1, 1, 1, 'pair'), (2, 1, 1, 1, 1, 'one'), (3, 1, 1, 1, 1), (2, 2, 1, 1, 1)])
    base = rng.randrange(5 ** (i - 1))
    r5 = []
    for t, s in enumerate(x for x in shape if isinstance(x, int)):
        for _ in range(s):
            r5.append((base + t * 5 ** (i - 1) + 5 ** i * rng.randrange(q5 // 5 ** i)) % q5)
    while len(r5) < 7:      # the outside elements: another class modulo 5^(i-1) if there is one, else anywhere
        if shape[-1] == 'pair' and len(r5) == 6:
            r5.append(r5[5] if rng.random() < 0.8 else rng.randrange(q5))
        else:
            r5.append(rng.randrange(q5))
    rng.shuffle(r5)
    pool3 = [rng.randrange(q3) for _ in range(rng.choice([1, 2, 3, 3, 4]))]
    if rng.random() < 0.6 and a3 >= 2:
        c = rng.randrange(q3)
        pool3 = [(c + t * 3 ** rng.randrange(0, a3)) % q3 for t in range(3)] + [c]
    pool7 = [rng.randrange(q7) for _ in range(rng.choice([1, 1, 2, 3]))]
    return [crt(n, [(q3, rng.choice(pool3)), (q5, r5[t]), (q7, rng.choice(pool7))]) for t in range(7)]


MODS = [45, 135, 225, 675, 75, 375, 105, 315, 525, 1575, 405, 2025]
t0 = time.time()
nms = 0
by = {}
fail = 0
cC = cD = 0
mx = {3: 0, 15: 0, 7: 0}
other = 0
kinds = {'built': 0, 'uniform': 0}
while time.time() - t0 < secs:
    n = rng.choice(MODS)
    if rng.random() < 0.85:
        A = build(n)
        kinds['built'] += 1
    else:
        A = [rng.randrange(n) for _ in range(7)]
        kinds['uniform'] += 1
    nms += 1
    lv = live5(A, n)
    assert len(lv) <= 1
    i = lv[0] if lv else None
    Aarr = np.array(A, dtype=np.int64)
    u3 = np.zeros(len(S), dtype=bool)
    u15 = u3.copy()
    u7 = u3.copy()
    for d in divisors(n):
        bad = ~(S @ remtable(d)[Aarr % d]).any(axis=1)
        if not bad.any():
            continue
        k = vp(5, d)
        s = ssum[bad]
        n3 = int((s == 3).sum())
        n15 = int(((s == 1) | (s == 5)).sum())
        other += int((s == 7).sum() == 0 and False)
        u3 |= bad & (ssum == 3)
        u15 |= bad & ((ssum == 1) | (ssum == 5))
        u7 |= bad & (ssum == 7)
        if n3 and i is not None:
            cC += n3
            key = ('C', 'i>k' if i > k else 'i<=k')
            by[key] = by.get(key, 0) + n3
            if not i > k:
                fail += 1
                print('FAILURE (C)', n, sorted(A), 'd', d, 'i', i, flush=True)
        if n15:
            cD += n15
            okD = i is not None and i <= k
            key = ('D', 'i exists, i<=k' if okD else 'not')
            by[key] = by.get(key, 0) + n15
            if not okD:
                fail += 1
                print('FAILURE (D)', n, sorted(A), 'd', d, 'i', i, flush=True)
    c3, c15, c7 = 2 * int(u3.sum()), 2 * int(u15.sum()), 2 * int(u7.sum())
    mx[3] = max(mx[3], c3)
    mx[15] = max(mx[15], c15)
    mx[7] = max(mx[7], c7)
    if c3 > 20 or c15 > 6 or c7 > 2:
        fail += 1
        print('FAILURE Lemma 7s counts', n, sorted(A), c3, c15, c7, flush=True)
print('seed %d: multisets of seven elements %d (built %d, uniform %d), failures %d, seconds %d'
      % (seed, nms, kinds['built'], kinds['uniform'], fail, time.time() - t0))
print('   pairs (signing with first sign +, divisor) on which (C) was tested (sum +-3, a live level of 5): %d; (D) (sum +-1 or +-5): %d' % (cC, cD))
print('   by outcome:', sorted(by.items()))
print('   largest numbers of bad signings met: sum +-3: %d (allowed 20); sum +-1 or +-5: %d (allowed 6); sum +-7: %d (allowed 2)' % (mx[3], mx[15], mx[7]))
