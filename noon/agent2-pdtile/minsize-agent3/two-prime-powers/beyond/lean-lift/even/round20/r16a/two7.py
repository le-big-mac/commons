"""R16a: test of Fact E20 (i) on multisets of twenty elements with TWO live levels of 7 (exact, lib18.bad_at).
n = 49 * m (m in 1, 5, 11, 13, 55); level 1 of 7 full, and one class modulo 7 (of 7 to 14 elements) contains a full group at
level 2; the other classes by pairs (equal second digits, or not) or anything; the residues modulo m by blocks or anything.
ASSERTED: if the levels 1 and 2 of 7 are both live, no signing at all is bad at a divisor d of n with 49 | d.
(For multisets with one live level the divisors with 49 are counted, to show that the test is not empty.)
usage: two7.py SEED SECONDS"""
import sys, time, random
import numpy as np
from collections import Counter
import lib18
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); M = 20
AM = lib18.signs(M)
def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m = n // q; x += r * m * pow(m, -1, q)
    return x % n
def build():
    m = rng.choice([1, 1, 5, 5, 11, 13, 55]); idx = list(range(M)); rng.shuffle(idx)
    big = rng.choice([7, 8, 8, 8, 9, 10, 12, 14]) if rng.random() < 0.8 else rng.randrange(7, 15)
    rest = M - big; r49 = [0] * M
    K0 = idx[:big]
    # the class 0 modulo 7: a full group at level 2 (second digits 0..6), the others of it by pairs or anything
    for t, b in enumerate(K0): r49[b] = 7 * (t % 7 if t < 7 else (rng.randrange(7) if rng.random() < 0.6 else (t // 2) % 7))
    others = idx[big:]; k = 0; c = 1; how = rng.random()
    while k < len(others):
        if how < 0.7: sz = 2
        else: sz = rng.choice([1, 2, 2, 3, 4])
        d2 = rng.randrange(7)
        for b in others[k:k + sz]: r49[b] = (c % 7 if c < 7 else rng.randrange(7)) + 7 * (d2 if rng.random() < 0.8 else rng.randrange(7))
        k += sz; c += 1
    res = [r49]; mods = [49]
    for p in lib18.ppfac(m) if m > 1 else []:
        q = p[1]; hw = rng.random()
        if hw < 0.4: r = [0] * M
        elif hw < 0.7:
            r = [0] * M; perm = list(range(M)); rng.shuffle(perm)
            for t in range(0, M, 2):
                cc = rng.randrange(q); r[perm[t]] = cc; r[perm[t + 1]] = cc
        else: r = [rng.randrange(q) for _ in range(M)]
        res.append(r); mods.append(q)
    n = 1
    for q in mods: n *= q
    return n, [crt([res[i][b] for i in range(len(mods))], mods) for b in range(M)]
t0 = time.time(); cnt = 0; both = 0; one = 0; bad49one = 0; sizes = Counter()
while time.time() - t0 < secs:
    n, A = build(); cnt += 1
    c7 = Counter(b % 7 for b in A); live1 = len(c7) == 7
    live2 = any(len(set(b % 49 for b in A if b % 7 == c)) == 7 for c in c7)
    d49 = [d for d in lib18.divisors(n) if d % 49 == 0]
    nb = 0
    for d in d49: nb += int(lib18.bad_at(A, d, AM).sum())
    if live1 and live2:
        both += 1; sizes[tuple(sorted(c7.values(), reverse=True))] += 1
        assert nb == 0, ('Fact E20 (i)', A, n, nb)
    elif live2: one += 1; bad49one += (nb > 0)
print('seed %d: %d multisets of twenty elements on Z_(49 m), %.0f seconds; with both levels of 7 live: %d, and none of them has a signing bad at a divisor with 49 (asserted)' % (seed, cnt, time.time() - t0, both))
print('with level 2 live and level 1 not: %d multisets, of which %d have a signing bad at a divisor with 49 (so the divisors with 49 do carry bad signings)' % (one, bad49one))
print('classes modulo 7 of the multisets with both levels live (sizes: multisets): %s' % sorted(sizes.items(), key=lambda kv: -kv[1])[:12])
