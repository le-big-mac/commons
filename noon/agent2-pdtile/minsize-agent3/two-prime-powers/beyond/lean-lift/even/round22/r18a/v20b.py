"""R18a, after the reports: the second referee's 5.2 (Lemma V20 with 128).  Multisets of twenty elements that lie in one
group of 5 with sizes (5,4,4,4,3) or (6,4,4,3,3), on Z_35 or Z_385: built so that the signings of the proof's case k = i
exist (the classes of three in three classes modulo 7, each class of four in the four others), and changed at random.
ASSERTS for every multiset: if some signing of N'(A) is outside E(A) (not bad at any e > 1 prime to 15), then E(A) is
empty and |N'(A)| <= 12; otherwise N'(A) = E(A); so |N'(A)| <= 128.     usage: v20b.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib22
from lib22 import exactn
seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time(); done = 0; mx = {}
while time.time() - t0 < budget:
    n = rng.choice([35, 35, 385])
    lst = rng.choice([(5, 4, 4, 4, 3), (6, 4, 4, 3, 3)])
    p7 = list(range(7)); rng.shuffle(p7)
    three, four = p7[:3], p7[3:]
    r5 = []; r7 = []
    cl = list(range(5)); rng.shuffle(cl)
    for size, c in zip(lst, cl):
        if size == 3: res = list(three)
        elif size == 4: res = list(four)
        elif size == 5: res = list(three) + [rng.choice(p7), rng.choice(p7)]
        else: res = list(four) + [rng.choice(p7), rng.choice(p7)]
        rng.shuffle(res)
        r5 += [c] * size; r7 += res
    k = rng.choice([0, 0, 1, 2, 6])
    for _ in range(k):
        r7[rng.randrange(20)] = rng.randrange(7)
    A = []
    for e in range(20):
        x = (r5[e] * 21 + r7[e] * 15) % 35
        if n == 385:
            y = rng.choice([0, 0, 0, rng.randrange(11)])
            x = (x * 11 * pow(11, -1, 35) + y * 35 * pow(35, -1, 11)) % 385
        A.append(x)
    bs = lib22.badsets(A, n)
    N = 1 << 20
    F0 = bs[1]; Np = np.zeros(N, dtype=bool); E = np.zeros(N, dtype=bool)
    for e, a in bs.items():
        if e == 1: continue
        Np |= a
        if e % 5: E |= a
    Np &= ~F0; E &= ~F0
    nnp, ne, nout = int(Np.sum()), int(E.sum()), int((Np & ~E).sum())
    if nout:
        assert ne == 0 and nnp <= 12, (nnp, ne, nout, A, n)
    assert nnp <= 128, (nnp, A, n)
    key = (lst, 'with a signing outside E(A)' if nout else 'N\'(A) = E(A)')
    m = mx.setdefault(key, [0, 0])
    m[0] += 1; m[1] = max(m[1], nnp)
    done += 1
print('done %d multisets in %.0f s; no assertion failed' % (done, time.time() - t0))
for k in sorted(mx, key=str): print('   %s %s: %d multisets, largest |N\'(A)| %d' % (k[0], k[1], mx[k][0], mx[k][1]))
