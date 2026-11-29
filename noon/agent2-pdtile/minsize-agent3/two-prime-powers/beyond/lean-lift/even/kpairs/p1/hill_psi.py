"""A search for a decoration on Z_(p^a) with Psi = (K_same - 1)/kappa_p + 2^(p-2) K_other above 1 (none is expected: Theorem 2).
usage: hill_psi.py p a rmax seconds seed"""
import sys, random, time
from fractions import Fraction as Fr
from core import K_of, kappa
p, a, rmax, secs, seed = map(int, sys.argv[1:6])
rng = random.Random(seed); L = p ** a; t0 = time.time()
al = kappa(p); be = Fr(1, 2 ** (p - 2))
cache = {}
def K(D):
    key = tuple(sorted(D))
    if key not in cache:
        Ks, Ko = K_of(list(key), p, a); cache[key] = (Ks - 1) / al + Ko / be
    return cache[key]
def move(D):
    D = list(D); k = rng.randrange(7)
    if k == 0 and len(D) + 1 <= rmax: D.append(rng.randrange(L))
    elif k == 1 and len(D) + 2 <= rmax: x = rng.randrange(L); D += [x, x]
    elif k == 2 and len(D) > 1: D.pop(rng.randrange(len(D)))
    elif k == 3 and len(D) > 2:
        x = rng.choice(D); D.remove(x)
        if x in D: D.remove(x)
    elif k == 4 and D: D[rng.randrange(len(D))] = rng.randrange(L)
    elif k == 5 and D:
        x = rng.choice(D); y = rng.randrange(L); D = [y if b == x else b for b in D]
    elif k == 6 and len(D) + p <= rmax and a >= 2:      # a full group of single elements
        x = rng.randrange(L); D += [(x + j * L // p) % L for j in range(p)] if rng.random() < .5 else [(x + j * p ** (a - 2) * 1) % L for j in range(p)]
    return D
best = Fr(0); bestD = None; evals = 0; restarts = 0; ones = 0
while time.time() - t0 < secs:
    kind = rng.randrange(3)
    if kind == 0: D = [rng.randrange(L) for _ in range(rng.randint(2, rmax))]
    elif kind == 1: D = [p ** (a - 1) * t % L for t in range(1, p)] + [rng.randrange(L) for _ in range(rng.randint(0, 3))]
    else: D = [x for x in (rng.randrange(L) for _ in range(rmax // 2)) for _ in range(2)]
    D = D[:rmax]
    restarts += 1
    cur = K(D); stale = 0
    while stale < 150 and time.time() - t0 < secs:
        E = move(D)[:rmax]
        if not E: continue
        v = K(E); evals += 1
        if v > cur or (v == cur and rng.random() < .3):
            if v > cur: stale = 0
            D, cur = E, v
        else: stale += 1
        if cur > best: best, bestD = cur, sorted(D)
ones = sum(1 for v in cache.values() if v == 1); above = sum(1 for v in cache.values() if v > 1)
print("hill for Psi, p=%d Z_%d, at most %d elements, seed %d: %d restarts, %d moves tried, %d different decorations evaluated; largest Psi %s at %s; decorations with Psi = 1: %d; above 1: %d; %.0f s"
      % (p, L, rmax, seed, restarts, evals, len(cache), best, bestD, ones, above, time.time() - t0))
