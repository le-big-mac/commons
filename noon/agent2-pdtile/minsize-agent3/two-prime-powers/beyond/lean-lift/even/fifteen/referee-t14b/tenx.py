r"""Referee's test of the ten-element statement that the row (10,2,2) takes from the PROOF of N1's Theorem 5:
for every multiset C of ten elements on an odd modulus, the number of signings in (II(C) u III(C)) \ F0(C) is at most
the number of its row (in signings of 1024): the bound of the theorem less the 2 for N'; in particular at most 38.
From the definition, exact (remainders modulo Phi_d, all signings with first sign +, doubled), in batches.
usage: tenx.py all N          every multiset of ten elements of Z_N that contains 0
       tenx.py rand SEED SECONDS n1,n2,...   built and random multisets"""
import sys, time, random, itertools
from collections import Counter
import numpy as np
import rlib

ROW = {(10,): 0, (9, 1): 0, (8, 2): 16, (7, 3): 36, (6, 4): 12, (5, 5): 32, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24,
       (5, 4, 1): 20, (6, 2, 2): 38, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
A = rlib.signsf(10); F0 = rlib.signs(10).sum(axis=1) == 0

def batch(Bs, n, stat):
    """Bs: integer array (k, 10).  Updates stat; returns list of failures."""
    k = Bs.shape[0]; a = rlib.v3(n); fails = []
    j0 = np.zeros(k, dtype=np.int64)            # 0 = split (10)
    split = [None] * k
    for j in range(a, 0, -1):
        r = Bs % 3 ** j
        multi = (r != r[:, :1]).any(axis=1)
        j0[multi] = j
    for t in range(k):
        if j0[t] == 0: split[t] = (10,)
        else: split[t] = tuple(sorted(Counter((Bs[t] % 3 ** int(j0[t])).tolist()).values(), reverse=True))
    N = np.zeros((k, A.shape[0]), dtype=bool); X = N.copy(); LOW = N.copy()
    for d in rlib.divisors(n):
        R = rlib.redf(d)
        rem = np.matmul(A[None, :, :], R[Bs % d])            # (k, 512, phi)
        m = ~np.any(rem != 0, axis=2)
        v = rlib.v3(d)
        if v == 0: N |= m
        else:
            hi = (j0 > 0) & (v >= j0)
            X[hi] |= m[hi]; LOW[~hi] |= m[~hi]
    XO = X & ~F0[None, :]; c = 2 * XO.sum(axis=1)
    NP = 2 * (N & ~F0[None, :]).sum(axis=1)
    lowbad = (LOW & ~N).any(axis=1)
    tot = 2 * ((X | N | LOW) & ~F0[None, :]).sum(axis=1)
    for t in range(k):
        s = split[t]; st = stat.setdefault(s, [0, 0, 0, 0])
        st[0] += 1; st[1] = max(st[1], int(c[t])); st[2] = max(st[2], int(tot[t])); st[3] = max(st[3], int(NP[t]))
        why = []
        if c[t] > ROW[s]: why.append('(II u III) outside F0: %d > %d' % (c[t], ROW[s]))
        if NP[t] > 2: why.append('N\' %d > 2' % NP[t])
        if tot[t] > ROW[s] + 2: why.append('total %d' % tot[t])
        if lowbad[t]: why.append('Lemma T first case')
        if why: fails.append((n, Bs[t].tolist(), s, why))
    return fails

def report(stat, fails, head):
    print(head + ': multisets %d, failures %d' % (sum(v[0] for v in stat.values()), len(fails)))
    print('   3-split: multisets, largest (II u III) outside F0 met (allowed by the row), largest Bad outside F0 met, largest N\' met')
    for s in sorted(stat, key=lambda s: (len(s), [-x for x in s])):
        v = stat[s]; print('   %-10s %8d   %3d (%2d)   %3d   %d' % (s, v[0], v[1], ROW[s], v[2], v[3]))
    for f in fails[:20]: print('   FAILURE', f)

mode = sys.argv[1]; t0 = time.time()
if mode == 'all':
    n = int(sys.argv[2]); stat = {}; fails = []
    it = itertools.combinations_with_replacement(range(n), 9)
    while True:
        chunk = list(itertools.islice(it, 3000))
        if not chunk: break
        Bs = np.zeros((len(chunk), 10), dtype=np.int64); Bs[:, 1:] = np.array(chunk, dtype=np.int64)
        fails += batch(Bs, n, stat)
    report(stat, fails, 'ALL multisets of ten elements of Z_%d that contain 0 (seconds %d)' % (n, time.time() - t0))
else:
    seed = int(sys.argv[2]); secs = float(sys.argv[3]); MODS = [int(x) for x in sys.argv[4].split(',')]
    rng = random.Random(seed); stat = {}; fails = []; bymod = Counter()
    def factor(n):
        f = []; p = 3
        while n > 1:
            if n % p == 0:
                q = 1
                while n % p == 0: n //= p; q *= p
                f.append((p, q))
            p += 2
        return f
    def pool(p, q, k):
        s = rng.choice([1, 2, 2, 3, 3, 4, 5, 5, 7, q]); P = []
        for _ in range(s):
            if P and rng.random() < 0.3: P.append((rng.choice(P) + (q // p) * rng.randrange(p)) % q)
            else: P.append(rng.randrange(q))
        return [rng.choice(P) for _ in range(k)]
    SHAPES = [(6, 2, 2), (6, 2, 2), (7, 3), (4, 3, 3), (5, 5), (5, 3, 2), (4, 4, 2), (8, 2), (6, 4), (8, 1, 1), (6, 3, 1), (5, 4, 1)]
    def three(q):
        """3-part: a chosen first split at a random level, each class again a small tree"""
        a = rlib.v3(q)
        if rng.random() < 0.25: return pool(3, q, 10)
        j = rng.randrange(1, a + 1); base = rng.randrange(3 ** (j - 1)); rest = q // 3 ** j
        sh = rng.choice(SHAPES); perm = rng.sample(range(3), 3); out = []
        for cls, size in zip(perm, sh):
            if rest == 1: low = [0] * size
            else:
                r = rng.random()
                if r < 0.35: v = rng.randrange(rest); low = [v] * size
                elif r < 0.7:
                    # split the class again into up to three subclasses as evenly as possible (pairs where possible)
                    sub = rng.sample(range(3), 3); r3 = rest // 3
                    low = [sub[(t // 2) % 3] + 3 * (rng.randrange(r3) if rng.random() < 0.2 else 0) for t in range(size)]
                else: low = [rng.randrange(rest) for _ in range(size)]
            out += [(base + 3 ** (j - 1) * (cls + 3 * l)) % q for l in low]
        return out
    while time.time() - t0 < secs:
        n = rng.choice(MODS); f = factor(n); mods = [q for p, q in f]; rows = []
        for _ in range(400):
            comps = []
            kind = rng.choice(['pool', 'pairs', 'pool'])
            for p, q in f:
                if p == 3: c = three(q)
                elif kind == 'pairs': h = pool(p, q, 5); c = [h[t // 2] for t in range(10)]
                else: c = pool(p, q, 10)
                comps.append(c)
            rows.append([rlib.crt([c[t] for c in comps], mods) for t in range(10)])
        fails += batch(np.array(rows, dtype=np.int64), n, stat); bymod[n] += len(rows)
    report(stat, fails, 'built and random multisets of ten elements, seed %d, moduli %s (seconds %d)' % (seed, dict(sorted(bymod.items())), time.time() - t0))
