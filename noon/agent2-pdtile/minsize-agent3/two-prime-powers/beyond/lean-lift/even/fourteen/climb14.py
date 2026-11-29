"""agent3, 29 November 2026.  A hill-climb for multisets of m elements on a few odd moduli, counting bad signings exactly
(count14.count).  Starts: random multisets with a prescribed first split modulo 3 (sizes drawn from the partitions of m
into at most three parts with the largest part at least m - 6), residues otherwise random; moves: one element gets a
new residue (random, or congruent to another element modulo a random divisor), accepted if the count does not fall by
more than a tolerance that shrinks.  Prints every new record and, at the end, the best per modulus.
usage: climb14.py M SEED SECONDS"""
import sys, time, random
from count14 import count
import eng
m, seed, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
MODS = [135, 135, 225, 315, 405, 675, 945]
t0 = time.time(); best = {}; record = 0; evals = 0; starts = 0
def start(n):
    while True:
        a = rng.randint(max(m - 6, (m + 2) // 3), m); b = rng.randint(0, m - a); c = m - a - b
        if a >= b >= c: break
    sizes = [a, b, c]; rng.shuffle(sizes); B = []
    for cls, k in enumerate(sizes):
        B += [(3 * rng.randrange(n // 3) + cls) % n for _ in range(k)]
    if rng.random() < 0.5:                      # pairs: make the two small classes into pairs of equal elements
        B = sorted(B, key=lambda x: x % 3); out = []
        for cls in range(3):
            E = [x for x in B if x % 3 == cls]
            if len(E) <= 4 and len(E) % 2 == 0: E = [E[i - i % 2] for i in range(len(E))]
            out += E
        B = out
    return B
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs = [d for d in eng.divisors(n) if d > 1]
    B = start(n); cur = count(B, n); evals += 1; starts += 1; tol = 24; still = 0
    while still < 400 and time.time() - t0 < secs:
        i = rng.randrange(m); C = B[:]
        if rng.random() < 0.6:
            d = rng.choice(divs); j = rng.randrange(m); C[i] = (B[j] + d * rng.randrange(n // d)) % n
        else: C[i] = rng.randrange(n)
        if C[i] == B[i]: continue
        c = count(C, n); evals += 1
        if c >= cur - tol:
            if c > cur: still = 0
            B, cur = C, c
        still += 1
        if still % 80 == 0 and tol > 0: tol = max(0, tol - 6)
        if cur > best.get(n, (0,))[0]: best[n] = (cur, sorted(B))
        if cur > record:
            record = cur; print('%.0f s: record %d of %d on Z_%d: %s' % (time.time() - t0, cur, 2 ** m, n, sorted(B)), flush=True)
print('starts %d, counts %d, seconds %.0f; best per modulus:' % (starts, evals, time.time() - t0))
for n in sorted(best): print('   Z_%d: %d  %s' % (n, best[n][0], best[n][1]))
print('RECORD: %d of %d' % (record, 2 ** m))
