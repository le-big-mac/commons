"""T14.  The statement taken from the PROOF of T12's Lemma N12 and used in the row (10,2,2): for a multiset A of twelve
elements, a signing whose signs do not add up to 0 and which is bad at a divisor e prime to 3 is bad at a divisor e' of e
with e' = 5^i or e' = 7^l * 5^i (i the first live level of 5 of A, l a live level of 7 of A).  Also |N'(A)| <= 8.
Exact (t14lib.badmasks).  usage: test12prime.py SEED SECONDS MOD [MOD ...]"""
import sys, time, random
import numpy as np
from t14lib import badmasks, live_levels, v
seed, secs = int(sys.argv[1]), float(sys.argv[2]); MODS = [int(x) for x in sys.argv[3:]]
rng = random.Random(seed); t0 = time.time(); done = 0; fails = 0; nonempty = 0; hist = {}
SH5 = [(4,2,2,2,2), (3,1,1,1,1,1,1,1,1,1), (2,2,2,2,2,2), (1,1,1,1,1,1,1,1,1,1,2), (6,1,1,1,1,1,1), (6,3,1,1,1), (6,2,2,1,1), (7,2,1,1,1), (8,1,1,1,1), (6,6), (12,), (6,4,1,1), (5,3,2,1,1)]
SH7 = [(6,1,1,1,1,1,1), (4,3,1,1,1,1,1), (4,1,1,1,1,1,1,2), (1,1,1,1,1,1,1,5), (12,), (2,2,2,2,2,1,1), (3,3,1,1,1,1,1,1), (5,1,1,1,1,1,1,1)]
def digits(p, shapes, m=12):
    if rng.random() < 0.3:
        k = rng.randint(1, p); pool = rng.sample(range(p), k); return [(rng.choice(pool), 0) for _ in range(m)]
    sh = rng.choice(shapes); out = []; cls = list(range(p)); rng.shuffle(cls)
    for t, size in enumerate(sh): out += [(cls[t % p], t // p)] * size
    rng.shuffle(out); return out
def build(n):
    B = [0] * 12; mod = 1
    for p in (5, 7, 11):
        a = v(p, n)
        if not a: continue
        q = p ** a
        if p == 11: pool = rng.sample(range(q), rng.randint(1, 3)); res = [rng.choice(pool) for _ in range(12)]
        else:
            dg = digits(p, SH5 if p == 5 else SH7)
            if a == 1: res = [c for c, g in dg]
            elif rng.random() < 0.5: res = [(c + p * (g + (rng.randrange(p) if rng.random() < 0.15 else 0))) % q for c, g in dg]
            else: res = [((g % p) + p * c) % q for c, g in dg]
        inv = pow(mod, -1, q); B = [(b + mod * (((x - b) * inv) % q)) % (mod * q) for b, x in zip(B, res)]; mod *= q
    return B
while time.time() - t0 < secs:
    n = rng.choice(MODS); A12 = build(n); A, bm = badmasks(A12, n); s = A.sum(axis=1); done += 1; bad = []
    l5 = live_levels(A12, n, 5); l7 = live_levels(A12, n, 7); i = min(l5) if l5 else None
    allowed = []
    if i is not None:
        allowed.append(5 ** i)
        for l in l7: allowed.append(7 ** l * 5 ** i)
    Np = np.zeros(len(s), dtype=bool)
    for e, mk in bm.items():
        if e == 1 or e % 3 == 0: continue
        o = mk & (s != 0)
        if not o.any(): continue
        Np |= o; cover = np.zeros(len(s), dtype=bool)
        for g in allowed:
            if e % g == 0 and g in bm: cover |= bm[g]
        if (o & ~cover).any(): bad.append('a signing of N prime bad at %d and at none of %s dividing it' % (e, allowed))
    c = 2 * int(Np.sum()); hist[c] = hist.get(c, 0) + 1
    if c: nonempty += 1
    if c > 8: bad.append("N' = %d > 8" % c)
    if bad: fails += 1; print('FAILURE', n, sorted(A12), bad, flush=True)
print('seed %d moduli %s: multisets of twelve elements %d (with N\' not empty: %d), failures %d, seconds %.0f; N\' met (value: multisets): %s' % (seed, MODS, done, nonempty, fails, time.time() - t0, sorted(hist.items())))
