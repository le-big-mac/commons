# Referee: Lemma V.  Sixteen elements, all in one class modulo 5^(i-1), meeting all five classes modulo 5^i (i = 1 or 2),
# two of the five classes with 3 or 5 elements together: |N'(A)| <= 10 (the referee's sharper number: 8).
# usage: vref.py SEED SECONDS
import sys, time, random, itertools
from collections import Counter as Cnt
import numpy as np
from cyc16 import Counter, crt_combine

SEED = int(sys.argv[1])
SECS = float(sys.argv[2])
rng = random.Random(SEED)
t0 = time.time()

SIZES = [s for s in itertools.product(range(1, 13), repeat=5) if sum(s) == 16 and
         any(s[i] + s[j] in (3, 5) for i in range(5) for j in range(i + 1, 5))]
OTHER = {
    7: [[4, 2, 2, 2, 2, 2, 2], [10, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 10], [3, 3, 2, 2, 2, 2, 2], [16], [14, 2], [7, 7, 2],
        [9, 7], [8, 2, 2, 1, 1, 1, 1], [3, 1, 1, 1, 1, 1, 8], [6, 1, 1, 1, 1, 1, 5], [2, 2, 2, 2, 2, 2, 4]],
    11: [[6] + [1] * 10, [1] * 10 + [6], [4, 3] + [1] * 9, [1] * 9 + [3, 4], [16], [11, 5], [14, 2], [5, 2] + [1] * 9],
    13: [[4] + [1] * 12, [1] * 12 + [4], [16], [3, 2] + [1] * 11, [13, 3]],
}


def seq_from(sizes, p):
    vals = rng.sample(range(p), len(sizes))
    seq = []
    for s, v in zip(sizes, vals):
        seq += [v] * s
    if rng.random() < 0.45:
        sh = rng.randrange(16)
        seq = seq[sh:] + seq[:sh]
    if rng.random() < 0.08:
        rng.shuffle(seq)
    return seq


def other_digit(p):
    if rng.random() < 0.7:
        sizes = list(rng.choice(OTHER[p]))
    else:
        k = rng.randint(1, p)
        cuts = [0] + sorted(rng.sample(range(1, 16), k - 1)) + [16]
        sizes = [cuts[i + 1] - cuts[i] for i in range(k)]
    if rng.random() < 0.3:
        sizes.reverse()
    seq = seq_from(sizes, p)
    if rng.random() < 0.1:
        seq[rng.randrange(16)] = rng.randrange(p)
    return seq


MODULI = [35, 385, 455, 5005, 55, 65, 175, 1925, 245, 2695, 2275]
CS = {}
dist = Cnt()
nms = 0
fail = 0
maxE = 0
while time.time() - t0 < SECS:
    n = rng.choice(MODULI)
    if n not in CS:
        CS[n] = Counter(n, 16, seed=SEED * 31 + n)
    C = CS[n]
    mods = []
    res = []
    for p, a in C.fac.items():
        r = [0] * 16
        if p == 5:
            st = list(rng.choice(SIZES))
            seq = []
            for v, s in enumerate(st):
                seq += [v] * s
            c0 = rng.randrange(5)
            if a == 1:
                r = seq
            else:
                r = [c0 + 5 * x for x in seq]  # level 2: one class modulo 5, the structure at the second digit
        else:
            for t in range(a):
                dg = other_digit(p)
                r = [r[i] + dg[i] * p ** t for i in range(16)]
        mods.append(p ** a)
        res.append(r)
    A = [crt_combine([res[k][i] for k in range(len(mods))], mods) for i in range(16)]
    bad = C.bad(A).reshape(len(C.divs), -1)
    sig = C.sig.ravel()
    m = bad.any(0) & (sig != 0)
    nms += 1
    c = 2 * int(m.sum())
    dist[c] += 1
    if c > 8:
        fail += 1
        print('  MORE THAN 8:', n, A, c)
    if c:
        # every signing of N' here must be bad at some divisor prime to 5 (the proof: k = 0 only)
        p5 = [k for k, d in enumerate(C.divs) if d % 5]
        if not (bad[p5].any(0) | ~m).all():
            fail += 1
            print('  FAIL: a signing of N\' bad at no divisor prime to 5:', n, A)
print('seed %d: Lemma V on %d multisets (moduli %s), %d seconds; |N\'| (value: multisets): %s; failures or values above 8: %d' % (
    SEED, nms, MODULI, time.time() - t0, sorted(dist.items()), fail))
