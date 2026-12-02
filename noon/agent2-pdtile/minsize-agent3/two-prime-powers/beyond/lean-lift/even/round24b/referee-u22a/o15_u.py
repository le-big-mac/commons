# Referee u22a: Fact O15 by exact count: multisets of fifteen elements on moduli made of 7, 11, 13; all 2^15 signings
# (the half with first sign +); every signing bad at any divisor d > 1 must have |sum| in {7, 11, 13}.
# The test of "bad at d" is the same exact one as in ucount.py: sum_b eps_b x^b prod_{p | d}(1 - x^(d/p)) = 0 in Z[x]/(x^d - 1).
import sys, time, random
from collections import Counter
import numpy as np
import ucount as U
seed, secs = int(sys.argv[1]), float(sys.argv[2])
R = random.Random(seed)
NE = 15
idx = np.arange(1 << (NE - 1))
E = np.ones((1 << (NE - 1), NE), dtype=np.int32)
for k in range(1, NE):
    E[:, k] = 1 - 2 * ((idx >> (k - 1)) & 1)
sig = E.sum(axis=1)
MODS = [7, 49, 11, 13, 77, 91, 143, 1001, 539, 637, 847, 1183, 121, 169]

def struct(p, q):
    """residues modulo q = p or p^2 for fifteen elements"""
    u = R.random()
    if u < 0.35:
        big = NE - (p - 1)
        rs = R.sample(range(p), p)
        out = [rs[0]] * big + rs[1:]
        if R.random() < 0.4 and big >= 3:
            # move a few elements of the large class
            for _ in range(R.choice([1, 2, 2, 3])):
                out[R.randrange(big)] = R.choice(rs)
    elif u < 0.6:
        k = R.choice([1, 2, 2, 3, 4])
        vals = R.sample(range(p), min(k, p))
        out = [R.choice(vals) for _ in range(NE)]
    elif u < 0.8:
        # pairs and triples congruent
        out = []
        while len(out) < NE:
            out += [R.randrange(p)] * R.choice([1, 2, 2, 3])
        out = out[:NE]
    else:
        out = [R.randrange(p) for _ in range(NE)]
    R.shuffle(out)
    if q != p:
        m = R.randrange(3)
        if m == 0:
            c = R.randrange(p)
            out = [c + p * x for x in out]
        elif m == 1:
            out = [x + p * R.randrange(p) for x in out]
        else:
            g = [R.randrange(p) for _ in range(NE)]
            g2 = R.sample(range(p), 2)
            out = [(g2[0] if i < 13 else g2[1]) + p * x for i, x in enumerate(out)]
    return out

t0 = time.time()
nm = nb = 0
sums = Counter()
bykind = Counter()
fails = 0
while time.time() - t0 < secs:
    n = R.choice(MODS)
    res = {}
    m = n
    for p in U.primes_of(n):
        q = p ** U.vp(n, p)
        res[q] = struct(p, q)
    A = []
    for i in range(NE):
        x = 0
        for q, r in res.items():
            mm = n // q
            x += r[i] * mm * pow(mm, -1, q)
        A.append(x % n)
    nm += 1
    anybad = False
    for d in U.divisors_gt1(n):
        terms = U.gterms(d)
        cols = {}
        rows = []
        for b in A:
            row = {}
            for o, s in terms:
                pos = (b + o) % d
                row[pos] = row.get(pos, 0) + s
            for k in row:
                cols.setdefault(k, len(cols))
            rows.append(row)
        W = np.zeros((NE, len(cols)), dtype=np.int32)
        for i, row in enumerate(rows):
            for k, v in row.items():
                W[i, cols[k]] = v
        bad = ~np.any((E @ W) != 0, axis=1)
        if bad.any():
            anybad = True
            for s in np.unique(np.abs(sig[bad])):
                c = int((np.abs(sig[bad]) == s).sum())
                sums[int(s)] += 2 * c
                bykind[(tuple(U.primes_of(d)), int(s))] += 2 * c
                if int(s) not in (7, 11, 13):
                    fails += 1
                    print('FAIL', A, n, d, int(s), flush=True)
    nb += anybad
print('Fact O15, seed', seed, ': multisets of fifteen elements', nm, '; with a bad signing', nb, '; %d s' % (time.time() - t0))
print('   signings bad at some d > 1 (counted once for every divisor), by |sum|:', dict(sorted(sums.items())))
print('   by (primes of the divisor, |sum|):', dict(sorted(bykind.items())))
print('   failures:', fails)
