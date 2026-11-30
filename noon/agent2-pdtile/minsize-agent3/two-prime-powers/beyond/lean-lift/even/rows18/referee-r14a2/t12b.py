# t12b.py SEED SECONDS -- twelve elements, built so that signings of N' with a least divisor 7^l 5^i occur (the second
# form of T14's Statement N12+): one full group at a level of 7 whose single elements are congruent modulo the power of
# 5, the other elements placed at random modulo 5 (or 25).  Checks |N'| <= 8 and "one of the divisors prime to 3 at
# which the signing is bad divides all the others".
import sys, time, random
import numpy as np
from rc import *

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
PAT7 = [(6, 1, 1, 1, 1, 1, 1), (5, 2, 1, 1, 1, 1, 1), (4, 3, 1, 1, 1, 1, 1), (4, 2, 2, 1, 1, 1, 1), (3, 3, 2, 1, 1, 1, 1),
        (3, 2, 2, 2, 1, 1, 1), (2, 2, 2, 2, 2, 1, 1), (6, 1, 1, 1, 1, 1, 1), (6, 1, 1, 1, 1, 1, 1)]
PAT7R = [(1,) * 7, (2, 1, 1, 1, 1, 1, 1), (3, 1, 1, 1, 1, 1, 1), (4, 1, 1, 1, 1, 1, 1), (2, 2, 1, 1, 1, 1, 1), (3, 2, 1, 1, 1, 1, 1)]


def crt_all(res, mods):
    n = 1
    for q in mods:
        n *= q
    out = []
    for i in range(len(res[0])):
        x = 0
        for r, q in zip(res, mods):
            M = n // q
            x = (x + r[i] * M * pow(M, -1, q)) % n
        out.append(x)
    return n, out


count = fails = worst = multi = 0
least = {}
hist = {}
while time.time() - t0 < secs:
    m = 12
    if rng.random() < 0.6:
        q7 = 7
        pat = rng.choice(PAT7)
        cls = rng.sample(range(7), 7)
        r7 = []
        single = []
        for c, s in zip(cls, pat):
            for _ in range(s):
                single.append(s == 1)
                r7.append(c)
    else:
        q7 = 49
        pat = rng.choice(PAT7R)
        a, a2 = rng.sample(range(7), 2)
        cls = rng.sample(range(7), 7)
        r7 = []
        single = []
        for c, s in zip(cls, pat):
            for _ in range(s):
                single.append(s == 1)
                r7.append(a + 7 * c)
        R = m - sum(pat)
        x = rng.randrange(7)
        for t in range(R):
            single.append(False)
            r7.append(a2 + 7 * (x if rng.random() < 0.8 else rng.randrange(7)))
    q5 = rng.choice([5, 5, 25])
    r0 = rng.randrange(q5)
    r5 = []
    others = [i for i in range(m) if not single[i]]
    # the others: a random filling that tends to meet all five classes (first digit) or to pair up
    base = rng.sample(range(5), 5)
    hi = rng.randrange(5)
    for i in range(m):
        if single[i]:
            r5.append(r0)
        else:
            dg = rng.choice(base[:rng.choice([2, 3, 5, 5, 5])]) if rng.random() < 0.8 else r0 % 5
            if q5 == 25:
                dg += 5 * (r0 // 5 if rng.random() < 0.7 else rng.randrange(5))
            r5.append(dg)
    if rng.random() < 0.5 and len(others) >= 6:
        # the template: the non-single elements: two at r0 and four at the four other residues (first digit)
        oth = [c for c in range(5) if c != r0 % 5]
        for t, i in enumerate(others[:6]):
            dg = r0 % 5 if t < 2 else oth[t - 2]
            r5[i] = dg + (5 * (r0 // 5) if q5 == 25 else 0)
    res, mods = [r7, r5], [q7, q5]
    if rng.random() < 0.15:
        q = rng.choice([11, 13, 3])
        y = rng.randrange(q)
        res.append([y if rng.random() < 0.9 else rng.randrange(q) for _ in range(m)])
        mods.append(q)
    if rng.random() < 0.25:
        t = rng.randrange(len(mods))
        res[t][rng.randrange(m)] = rng.randrange(mods[t])
    n, A = crt_all(res, mods)
    ds = [d for d in divisors(n) if d % 3]
    tab = bad_table(A, n, ds)
    Np = orr(tab, ds, m) & ~tab[1]
    k = int(Np.sum())
    count += 1
    hist[k] = hist.get(k, 0) + 1
    worst = max(worst, k)
    if k > 8:
        fails += 1
        print('FAILURE N12 |N\'| =', k, n, A, flush=True)
    if k:
        idx = np.nonzero(Np)[0]
        first = np.zeros(len(idx), dtype=np.int64)
        nb = np.zeros(len(idx), dtype=np.int64)
        for e in ds:
            b = tab[e][idx]
            first[b & (first == 0)] = e
            nb += b
        for e in ds:
            b = tab[e][idx]
            if (e % first[b]).any():
                fails += 1
                print('FAILURE N12+ last sentence', n, A, e, flush=True)
        multi += int((nb > 1).sum())
        for e in first:
            least[int(e)] = least.get(int(e), 0) + 1
print('t12b seed %d: %d multisets of twelve elements, %d seconds; failures %d; largest |N\'| met %d; signings of N\' with more than one bad divisor prime to 3: %d'
      % (seed, count, time.time() - t0, fails, worst, multi))
print('|N\'| (value: multisets):', sorted(hist.items()))
print('least divisors of the signings of N\' (divisor: signings):', sorted(least.items()))
