# rw16.py seed seconds -- the weight of Lemma S1284+ on sixteen elements alone (moduli prime to 3), EVERY placing of the class of
# four (all 1820 subsets of four of the sixteen), N'(A) from the definition by rcount.badset.
# Checked for every A: |N'(A)| <= 136; every signing outside F_0 that is bad at a power of 5 has sum +-10; the largest weight over
# all placings is at most 7728; if no signing outside F_0 is bad at a power of 5 (so N_5 is empty): |N'(A)| <= 118, and a note if > 96.
import sys, time, random, itertools
from math import comb
import numpy as np
import rcount

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
ia = np.arange(1 << 16)
sA = 16 - 2 * rcount.popc(ia)
Zs = list(itertools.combinations(range(16), 4))
ZM = np.zeros((len(Zs), 16), dtype=np.int64)
for k, Z in enumerate(Zs):
    ZM[k, list(Z)] = 1
wtab = np.zeros(9, dtype=np.int64)
for t in (-4, -2, 0, 2, 4):
    wtab[t + 4] = comb(8, (8 + t) // 2)
LISTS = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]


def gen():
    m = rng.choice([5, 35, 35, 35, 25, 55, 175, 385, 7, 77])
    r = [0] * 16
    mod = 1
    if m % 5 == 0:
        k = rng.random()
        if k < 0.7:
            l = rng.choice(LISTS); cl = list(range(5)); rng.shuffle(cl)
            r5 = [cl[i] for i, s in enumerate(l) for _ in range(s)]
            if k < 0.1:
                r5[rng.randrange(16)] = rng.randrange(5)
        elif k < 0.85:
            r5 = [rng.randrange(5) for _ in range(16)]
        else:
            r5 = [0] * 16
        if m % 25 == 0:
            r = [a + 5 * rng.choice([0, 0, 0, 1, 2, 3, 4]) for a in r5]; mod = 25
        else:
            r = list(r5); mod = 5
    if m % 7 == 0:
        k = rng.random()
        if k < 0.45:
            l7 = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]; rng.shuffle(l7)
        elif k < 0.6:
            l7 = [0] * 10 + [1, 2, 3, 4, 5, 6]; rng.shuffle(l7)
        elif k < 0.8:
            l7 = [rng.randrange(7) for _ in range(16)]
        else:
            l7 = [0] * 16
        r = [next(y for y in range(r[i], mod * 7, mod) if y % 7 == l7[i]) for i in range(16)]; mod *= 7
    if m % 11 == 0:
        k = rng.random()
        if k < 0.4:
            l11 = [0] * 6 + list(range(1, 11)); rng.shuffle(l11)
        elif k < 0.7:
            l11 = [rng.randrange(11) for _ in range(16)]
        else:
            l11 = [0] * 16
        r = [next(y for y in range(r[i], mod * 11, mod) if y % 11 == l11[i]) for i in range(16)]; mod *= 11
    return m, r


cnt = 0; fails = []; notes = 0
best = (0, None); best0 = (0, None); maxn = 0; maxn0 = 0
byn = {}
while time.time() - t0 < secs:
    m, A = gen()
    es = [e for e in rcount.divisors(m) if e > 1]
    acc = np.zeros(1 << 16, dtype=bool); acc5 = np.zeros(1 << 16, dtype=bool)
    for e in es:
        b = rcount.badset(A, e)
        acc |= b
        if set(rcount.factor(e)) == {5}:
            acc5 |= b
    acc &= sA != 0; acc5 &= sA != 0
    idx = np.nonzero(acc)[0]
    nN = len(idx); cnt += 1
    if nN > 136:
        fails.append(("|N'| > 136", m, A, nN))
    if (np.abs(sA[acc5]) != 10).any():
        fails.append(("sum of a signing bad at a power of 5", m, A))
    n5 = int(acc5.sum())
    if nN == 0:
        continue
    signs = 1 - 2 * ((idx[:, None] >> np.arange(16)) & 1)
    tau = -(signs @ ZM.T)                    # |N'| x 1820
    W = wtab[tau + 4].sum(axis=0)
    wmax = int(W.max())
    if wmax > 7728:
        fails.append(("weight > 7728", m, A, wmax))
    if n5 == 0:
        maxn0 = max(maxn0, nN)
        if nN > 118:
            fails.append(("|N'| > 118 with no signing bad at a power of 5", m, A, nN))
        elif nN > 96:
            notes += 1
        if wmax > best0[0]:
            best0 = (wmax, (m, A, Zs[int(W.argmax())], nN))
    maxn = max(maxn, nN)
    if wmax > best[0]:
        best = (wmax, (m, A, Zs[int(W.argmax())], nN))
    byn[nN] = max(byn.get(nN, 0), wmax)
print("sixteen elements, seed %d: %d multisets, each with all %d placings of the class of four; failures: %d; largest |N'| met: %d; largest weight met: %d at %s"
      % (seed, cnt, len(Zs), len(fails), maxn, best[0], best[1]))
print("   with no signing outside F_0 bad at a power of 5: largest |N'| met %d (multisets with more than 96: %d), largest weight met %d at %s" % (maxn0, notes, best0[0], best0[1]))
print("   largest weight by |N'|: %s" % ", ".join("%d: %d" % kv for kv in sorted(byn.items())))
for f in fails[:10]:
    print("   FAIL", f)
print("%d s" % (time.time() - t0))
