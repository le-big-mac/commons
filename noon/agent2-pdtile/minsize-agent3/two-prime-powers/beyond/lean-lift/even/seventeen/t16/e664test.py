"""T16, after the referees' reports (the second referee's change 2).  Lemma E664 (1), (2), (3) on multisets that have S' not empty.
Start: a multiset of Z_15 given by the numbers of elements of K, K', D (classes 0, 1, 2 modulo 3) in the five classes modulo 5,
of one of six kinds: alpha, beta, gamma (classes (4,4,4,2,2) modulo 5), b6, c6 (classes (6,4,2,2,2): the configurations
k = (4,2,0,0,0), k' = (0,0,2,2,2), d = (2,2,0,0,0) and its mirror), r10 (the second referee's multiset with |S'| = 10, classes
(4,3,3,3,3)).  Each is spread to Z_105, Z_315, Z_945, Z_525 or Z_1155 with the residues modulo 15 kept and the other components
drawn from small pools (equal elements kept equal half of the time).  Exact (t16lib.badmasks).  Asserted for every multiset:
S' not empty; |S'| <= 18; |S'| <= 4 if the first live level of 5 is one full group (4,4,4,2,2), <= 8 if (6,4,2,2,2);
|S'| + |N'| <= 140; three equal sums <= 1872; III outside F_0 <= 336; outside F_0 at most 2348.
usage: e664test.py SEED SECONDS"""
import sys, time, random
import numpy as np
from collections import Counter
import t16lib
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
def mats():
    out = []
    out.append(('alpha', (2, 2, 2, 0, 0), (2, 2, 2, 0, 0), (0, 0, 0, 2, 2)))
    for c in range(3):
        k = (2, 2, 2, 0, 0); k2 = tuple(2 if (i == c or i > 2) else 0 for i in range(5)); d = tuple(2 if (i < 3 and i != c) else 0 for i in range(5))
        out.append(('beta', k, k2, d)); out.append(('gamma', k2, k, d))
    out.append(('b6', (4, 2, 0, 0, 0), (0, 0, 2, 2, 2), (2, 2, 0, 0, 0))); out.append(('c6', (0, 0, 2, 2, 2), (4, 2, 0, 0, 0), (2, 2, 0, 0, 0)))
    R10 = [0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 14]; cl = Counter(b % 3 for b in R10); order = sorted(cl, key=lambda t: -cl[t])
    out.append(('r10',) + tuple(tuple(sum(1 for b in R10 if b % 3 == t and b % 5 == c) for c in range(5)) for t in order))
    return out
MATS = mats()
el15 = lambda t, c: (10 * t + 6 * c) % 15
def struct5(B, n):
    i = 1
    while n % 5 ** i == 0:
        groups = {}
        for b in B: groups.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
        full = sorted((tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == 5), reverse=True)
        if full: return tuple(full)
        i += 1
    return ()
t0 = time.time(); count = Counter(); nonempty = Counter(); fails = 0; top = {}
while time.time() - t0 < secs:
    kind, k, k2, d = rng.choice(MATS); n = rng.choice([105, 105, 315, 945, 945, 525, 1155]); m = n // 15
    base = [el15(0, c) for c in range(5) for _ in range(k[c])] + [el15(1, c) for c in range(5) for _ in range(k2[c])] + [el15(2, c) for c in range(5) for _ in range(d[c])]
    pool = [rng.randrange(m) for _ in range(rng.randint(1, 6))]; B = []; last = {}
    for b in base:
        if b in last and rng.random() < 0.5: y = last[b]
        else: y = rng.choice(pool) if rng.random() < 0.85 else rng.randrange(m)
        last[b] = y; B.append((b + 15 * y * pow(15, -1, m) * 0 + 15 * y) % n if False else next(z for z in range(b, n, 15) if (z // 15) % m == y % m))
    A, bm = t16lib.badmasks(B, n); s = A.sum(axis=1); F0 = s == 0
    sums = [A[:, :6].sum(axis=1), A[:, 6:12].sum(axis=1), A[:, 12:].sum(axis=1)]; eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
    z = np.zeros(len(s), dtype=bool); N, II, III = z.copy(), z.copy(), z.copy()
    for dd, mk in bm.items():
        v3 = 0; x = dd
        while x % 3 == 0: x //= 3; v3 += 1
        if v3 == 0: N |= mk
        elif v3 == 1: II |= mk
        else: III |= mk
    c2 = lambda mk: 2 * int(mk.sum())
    Sp, Np, T, III_, beyond = c2(II & ~F0 & ~eq), c2(N & ~F0), c2(II & ~F0 & eq), c2(III & ~F0), c2((N | II | III) & ~F0); st = struct5(B, n)
    count[kind] += 1; nonempty[kind] += Sp > 0
    ok = Sp > 0 and Sp <= 18 and Sp + Np <= 140 and T <= 1872 and III_ <= 336 and beyond <= 2348
    if st == ((4, 4, 4, 2, 2),): ok = ok and Sp <= 4
    if st == ((6, 4, 2, 2, 2),): ok = ok and Sp <= 8
    if not ok: fails += 1; print('FAILURE', kind, B, n, Sp, Np, T, III_, beyond, st, flush=True)
    t = top.setdefault(kind, [0, 0, 0, 0])
    t[0] = max(t[0], Sp); t[1] = max(t[1], Np); t[2] = max(t[2], Sp + Np); t[3] = max(t[3], beyond)
print('seed %d: %d multisets in %.0f s, all exact; failures %d' % (seed, sum(count.values()), time.time() - t0, fails))
for kind in sorted(count): print('  kind %s: %d multisets, with S\' not empty %d; largest |S\'| %d, |N\'| %d, |S\'| + |N\'| %d, count outside F_0 %d' % (kind, count[kind], nonempty[kind], *top[kind]))
