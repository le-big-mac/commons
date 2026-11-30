# Copy B: seven, nine, eleven elements: the number of signings bad at some divisor > 1 of n (exact, all signings),
# split into "bad at a power of 7" and "bad at some divisor > 1" (they differ when 11 | n).
import sys, time
import numpy as np
from itertools import combinations_with_replacement
import exlib

def counts(B, n, cache={}):
    m = len(B)
    if m not in cache:
        cache[m] = exlib.signs_of(np.arange(1 << m), m)
    S = cache[m]
    p7 = np.zeros(1 << m, dtype=bool)
    anyd = np.zeros(1 << m, dtype=bool)
    for d in exlib.divisors(n):
        if d == 1:
            continue
        bad = ~(S @ exlib.elem_rows(B, d)).any(axis=1)
        anyd |= bad
        f = exlib.factor(d)
        if set(f) == {7}:
            p7 |= bad
    zero = (S.sum(axis=1) == 0)
    assert not zero.any() or m % 2 == 0
    return int(p7.sum()), int(anyd.sum())

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
t0 = time.time()
for m, bound in ((7, 2), (9, 6), (11, 20)):
    best = (0, None)
    cnt = 0
    for B in combinations_with_replacement(range(7), m):
        c7, ca = counts(B, 7)
        assert c7 == ca
        cnt += 1
        if c7 > best[0]:
            best = (c7, B)
    print(m, "elements of Z_7: all", cnt, "multisets; largest number bad at 7:", best, " bound", bound, flush=True)
    assert best[0] == bound

def structured(m, n, rng):
    # residues modulo each prime power of n drawn with few classes, random matching
    fac = exlib.factor(n)
    res = np.zeros(m, dtype=np.int64)
    mod = 1
    for p, a in fac.items():
        pa = p ** a
        k = int(rng.integers(1, min(pa, m) + 1))
        pool = rng.choice(pa, size=k, replace=False)
        if rng.random() < 0.5:
            r = np.array([pool[i % k] for i in range(m)])
        else:
            r = rng.choice(pool, size=m)
        rng.shuffle(r)
        # CRT combine
        new = np.zeros(m, dtype=np.int64)
        inv = pow(mod, -1, pa) if mod > 1 else 1
        for i in range(m):
            x = int(res[i])
            t = ((int(r[i]) - x) * inv) % pa
            new[i] = x + mod * t
        res = new
        mod *= pa
    return tuple(sorted(int(x) for x in res))

for n in (49, 343, 77, 539):
    for m, bound in ((7, 2), (9, 6), (11, 20)):
        b7 = (0, None)
        ba = (0, None)
        N = 1500 if m == 11 else 2500
        for it in range(N):
            B = structured(m, n, rng)
            c7, ca = counts(B, n)
            if c7 > b7[0]:
                b7 = (c7, B)
            if ca > ba[0]:
                ba = (ca, B)
        print(m, "elements of Z_%d:" % n, N, "structured random multisets; largest number bad at a power of 7:", b7[0], "(bound %d)" % bound,
              "; largest number bad at some divisor > 1:", ba, flush=True)
        assert b7[0] <= bound

# built: eleven elements with classes (5,1^6) modulo 7 and (1^11) modulo 11 on Z_77
B = []
r7 = [0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6]
for i in range(11):
    x = [y for y in range(77) if y % 7 == r7[i] and y % 11 == i][0]
    B.append(x)
print("built on Z_77, (5,1^6) modulo 7 and (1^11) modulo 11:", sorted(B), " (bad at a power of 7, bad at some divisor > 1) =", counts(tuple(B), 77))
B = []
r7 = [0, 0, 0, 1, 2, 3, 4, 5, 6]
for i in range(9):
    x = [y for y in range(77) if y % 7 == r7[i] and y % 11 == i][0]
    B.append(x)
print("built on Z_77, nine elements (3,1^6) modulo 7, distinct modulo 11:", sorted(B), counts(tuple(B), 77))
print("seconds", round(time.time() - t0))
