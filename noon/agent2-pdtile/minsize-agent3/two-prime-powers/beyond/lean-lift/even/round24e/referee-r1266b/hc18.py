# Referee's climb: multisets of eighteen elements that are NOT large, moved one element (or one pair) at a time
# to make |N'| big; exact counts by rblib.  usage: hc18.py n SEED SECONDS
import sys, random, time
import numpy as np
from rblib import *
LIST5 = {(4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2), (10,2,2,2,2)}
n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
pp = dict(factor(n)); assert n % 3 and 5 in pp
rng = random.Random(seed)
DIV = [e for e in divisors(n) if e > 1]
NZ = (sums(9)[:, None] + sums(9)[None, :]) != 0
def is_large(A):
    for i in range(1, pp[5] + 1):
        cl = {}
        for a in A: cl[a % 5**i] = cl.get(a % 5**i, 0) + 1
        if len(cl) == 1: continue
        return len(cl) == 5 and tuple(sorted(cl.values(), reverse=True)) in LIST5
    return False
def val(A):
    U = np.zeros((512, 512), dtype=bool)
    for e in DIV: U |= bad_at(A, e)
    return int((U & NZ).sum())
def digits_of(x):
    return [x % q**a for q, a in pp.items()]
mods = [q**a for q, a in pp.items()]
def start():
    # residues by digits from small pools, pairs kept with probability 1/2
    res = []
    for q, a in pp.items():
        col = [0] * 18
        for lev in range(a):
            pool = rng.sample(range(q), rng.choice([1, 2, 3, min(q, 5), q]))
            dig = [rng.choice(pool) for _ in range(18)]
            if rng.random() < 0.6:
                for t in range(0, 18, 2): dig[t + 1] = dig[t]
            for t in range(18): col[t] += dig[t] * q**lev
        res.append(col)
    return [crt([res[k][t] for k in range(len(mods))], mods) for t in range(18)]
def move(A):
    B = list(A); t = rng.randrange(18); k = rng.randrange(len(mods)); q = list(pp)[k]; a = pp[q]
    d = digits_of(B[t]); lev = rng.randrange(a)
    old = d[k]; cur = (old // q**lev) % q; new = rng.randrange(q)
    if new == cur: return None
    d[k] = old + (new - cur) * q**lev
    y = crt(d, mods); x = B[t]; B[t] = y
    if rng.random() < 0.4:
        for u in range(18):
            if u != t and A[u] == x: B[u] = y; break
    elif rng.random() < 0.3:      # copy the whole residue of another element at this prime
        u = rng.randrange(18); d2 = digits_of(B[t]); d2[k] = digits_of(A[u])[k]; B[t] = crt(d2, mods)
    return B
t0 = time.time(); best = (-1, None); evals = 0; restarts = 0; hist = {}
while time.time() - t0 < secs:
    A = start()
    if is_large(A): continue
    v = val(A); evals += 1; restarts += 1; stale = 0
    while stale < 250 and time.time() - t0 < secs:
        B = move(A)
        if B is None or is_large(B): continue
        w = val(B); evals += 1
        assert w <= 456, ("456 fails", B, w)
        if w >= v:
            stale = 0 if w > v else stale + 1
            A, v = B, w
        else: stale += 1
    hist[v] = hist.get(v, 0) + 1
    if v > best[0]: best = (v, sorted(A))
print("climb on eighteen elements that are not large, Z_%d, seed %d: %d exact counts, %d starts; every count <= 456 ASSERTED" % (n, seed, evals, restarts))
print("   largest |N'| met: %d at %s" % best)
print("   ends of the climbs (value: how often):", ", ".join("%d: %d" % (k, hist[k]) for k in sorted(hist, reverse=True)[:8]))
