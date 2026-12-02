# Referee's climb, second form: starts are the BUILT multisets of n18ref.py (structures at 5, 25, 7, 11, 13) that are not
# large; one element (or an equal pair) is moved at a time in one digit of one prime; a step is kept if |N'| does not fall
# and the multiset stays not large.  Exact counts by rblib.  usage: hc18b.py n SEED SECONDS
import sys, random, time
import numpy as np
from rblib import *
import n18b
n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
pp = dict(factor(n)); assert n % 3 and 5 in pp
rng = random.Random(seed)
DIV = [e for e in divisors(n) if e > 1]
NZ = (sums(9)[:, None] + sums(9)[None, :]) != 0
mods = [q**a for q, a in pp.items()]
def val(A):
    U = np.zeros((512, 512), dtype=bool)
    for e in DIV: U |= bad_at(A, e)
    return int((U & NZ).sum())
def move(A):
    B = list(A); t = rng.randrange(18); k = rng.randrange(len(mods)); q = list(pp)[k]; a = pp[q]
    d = [B[t] % m for m in mods]; lev = rng.randrange(a)
    cur = (d[k] // q**lev) % q
    if rng.random() < 0.5: new = rng.randrange(q)
    else: new = ((A[rng.randrange(18)] % mods[k]) // q**lev) % q          # the digit of another element
    if new == cur: return None
    d[k] += (new - cur) * q**lev
    y = crt(d, mods); x = B[t]; B[t] = y
    if rng.random() < 0.5:
        for u in range(18):
            if u != t and A[u] == x: B[u] = y; break
    return B
t0 = time.time(); best = (-1, None); evals = 0; starts = 0; ends = {}; gains = 0
while time.time() - t0 < secs:
    A = n18b.build(rng, pp)
    if n18b.large_level(A, pp[5] + 1): continue
    v = val(A); evals += 1
    if v < 200 and rng.random() < 0.8: continue          # climb mostly from the structures that have many
    starts += 1; v0 = v; stale = 0
    while stale < 120 and time.time() - t0 < secs:
        B = move(A)
        if B is None or n18b.large_level(B, pp[5] + 1): continue
        w = val(B); evals += 1
        assert w <= 456, ("456 fails", B, w)
        if w >= v:
            stale = 0 if w > v else stale + 1
            A, v = B, w
        else: stale += 1
    gains += (v > v0)
    ends[v] = ends.get(v, 0) + 1
    if v > best[0]: best = (v, sorted(A))
print("climb from built multisets of eighteen elements that are not large, Z_%d, seed %d: %d exact counts, %d climbs (%d ended above their start); every count <= 456 ASSERTED" % (n, seed, evals, starts, gains))
print("   largest |N'| met: %d at %s" % best)
print("   ends of the climbs (value: how often):", ", ".join("%d: %d" % (k, ends[k]) for k in sorted(ends, reverse=True)[:10]))
