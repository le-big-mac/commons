"""A search for a decoration on Z_(p^a) with K_same above 1 + kappa_p (none is expected: Theorem 1).
usage: hill.py p a rmax seconds seed [chain]   (with 'chain': start from the chain of pairs)"""
import sys, random, time
from fractions import Fraction as Fr
from core import K_of, kappa
p, a, rmax, secs, seed = map(int, sys.argv[1:6])
start_chain = len(sys.argv) > 6
rng = random.Random(seed); L = p ** a; t0 = time.time()
cache = {}
def K(D):
    key = tuple(sorted(D))
    if key not in cache: cache[key] = K_of(list(key), p, a)[0]
    return cache[key]
def move(D):
    D = list(D); k = rng.randrange(6)
    if k == 0 and len(D) + 1 <= rmax: D.append(rng.randrange(L))
    elif k == 1 and len(D) + 2 <= rmax: x = rng.randrange(L); D += [x, x]
    elif k == 2 and len(D) > 1: D.pop(rng.randrange(len(D)))
    elif k == 3 and len(D) > 2:
        x = rng.choice(D); D.remove(x)
        if x in D: D.remove(x)
    elif k == 4 and D: D[rng.randrange(len(D))] = rng.randrange(L)
    elif k == 5 and D:
        x = rng.choice(D); y = rng.randrange(L); D = [y if b == x else b for b in D]
    return D
best = Fr(0); bestD = None; evals = 0; restarts = 0
while time.time() - t0 < secs:
    if start_chain and restarts == 0:
        D = [t * p ** (j - 1) for j in range(1, a + 1) for t in range(1, p) for _ in range(2)][:rmax]
    else:
        D = [rng.randrange(L) for _ in range(rng.randint(2, rmax))]
        if rng.random() < .5: D = [x for x in D[:rmax // 2] for _ in range(2)]
    restarts += 1
    cur = K(D); stale = 0
    while stale < 200 and time.time() - t0 < secs:
        E = move(D); v = K(E); evals += 1
        if v > cur or (v == cur and rng.random() < .3): 
            if v > cur: stale = 0
            D, cur = E, v
        else: stale += 1
        if cur > best: best, bestD = cur, sorted(D)
al = kappa(p)
print("hill p=%d Z_%d, at most %d elements, seed %d%s: %d restarts, %d moves tried, %d different decorations evaluated; largest K_same %s = %.9f at %s; above 1 + kappa_p = %s: %s; %.0f s"
      % (p, L, rmax, seed, " (from the chain)" if start_chain else "", restarts, evals, len(cache), best, float(best), bestD, 1 + al, best > 1 + al, time.time() - t0))
