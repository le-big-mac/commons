"""R16a: test of Lemma V18 on multisets of eighteen elements that lie in one class modulo 5^(i-1) (i = 1 or 2) with classes of
sizes (4,4,4,3,3) modulo 5^i; residues modulo 7 so that each class of three with each class of four is one full group (1^7)
(the two signings of the proof), or the heavy structures of 7, or anything; now and then 11 or 13.  ASSERTED: |N'(A)| <= 34.
usage: v18.py SEED SECONDS"""
import sys, time, random
import numpy as np
from collections import Counter
import lib18
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); M = 18; AM = lib18.signs(M); SUM = AM.sum(axis=1, dtype=np.int64)
def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m = n // q; x += r * m * pow(m, -1, q)
    return x % n
t0 = time.time(); cnt = 0; vals = Counter(); two = 0
while time.time() - t0 < secs:
    idx = list(range(M)); rng.shuffle(idx); cls = [idx[0:4], idx[4:8], idx[8:12], idx[12:15], idx[15:18]]
    lev = rng.choice([1, 1, 2]); r5 = [0] * M
    for c, mem in enumerate(cls):
        for b in mem: r5[b] = c if lev == 1 else 3 + 5 * c
    mods = [5 ** lev]; res = [r5]; h = rng.random(); r7 = [0] * M
    if h < 0.45:                                    # threes on residues a, b, c; fours on d, e, f, g
        p = list(range(7)); rng.shuffle(p)
        for mem in cls[:3]:
            for t, b in enumerate(mem): r7[b] = p[3 + t]
        for mem in cls[3:]:
            for t, b in enumerate(mem): r7[b] = p[t]
    elif h < 0.8:
        sz = rng.choice([(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (5, 1, 1, 1, 1, 1, 1, 7), (3, 3, 2, 2, 2, 2, 2, 2), (12, 1, 1, 1, 1, 1, 1)]); pm = list(range(M)); rng.shuffle(pm); k = 0
        for c, s_ in enumerate(sz):
            for b in pm[k:k + s_]: r7[b] = c % 7
            k += s_
    else: r7 = [rng.randrange(7) for _ in range(M)]
    if rng.random() < 0.2: r7[rng.randrange(M)] = rng.randrange(7)
    mods.append(7); res.append(r7)
    if rng.random() < 0.3:
        q = rng.choice([11, 13]); big = rng.choice([6, 8]) if q == 11 else 6; pm = list(range(M)); rng.shuffle(pm)
        rq = [0] * M
        for t, b in enumerate(pm): rq[b] = 0 if t < big else (t - big + 1) % q
        mods.append(q); res.append(rq)
    n = 1
    for q in mods: n *= q
    A = [crt([res[i][b] for i in range(len(mods))], mods) for b in range(M)]
    assert sorted(Counter(b % 5 ** lev for b in A).values()) == [3, 3, 4, 4, 4]
    anyb = np.zeros(len(AM), dtype=bool); at5 = np.zeros(len(AM), dtype=bool)
    for d in lib18.divisors(n):
        if d > 1:
            b = lib18.bad_at(A, d, AM); anyb |= b
            if d % 5 == 0: at5 |= b
    npr = 2 * int((anyb & (SUM != 0)).sum()); n5 = 2 * int((at5 & (SUM != 0)).sum()); cnt += 1
    assert npr <= 32, ('Lemma V18, after the reports: 32', A, n, npr); vals[npr] += 1; two += (n5 > 0)
    assert n5 <= 2 + 32, (A, n, n5)
print('seed %d: %d multisets of eighteen elements with classes (4,4,4,3,3) at level 1 or 2 of 5, %.0f seconds; asserted |N\'| <= 32 for each' % (seed, cnt, time.time() - t0))
print('values of |N\'| met (value: multisets): %s; multisets with a signing of N\' bad at a divisor with 5: %d' % (sorted(vals.items()), two))
