# Classes of eighteen with 3-split (6,6,6): the referee's claim (E):  |S'| <= 36 if n_1 = n_2 = n_3 = 8,
# |S'| <= (n_1 n_2 + n_1 n_3 + n_2 n_3)/2 always (T18's Lemma E666 (1)), hence |S'| <= 80 and |Z(C)| <= 8512.
# n_c = |N'| of the union of the two classes other than K_c.   usage: t666.py SEED SECONDS
import sys, time, random
import numpy as np
import reflib as L
import refgen as G

seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
B = sorted(REC + REC)
j0, cl = L.split3(B)
recC = sorted(set(B[i] % 243 for i in cl[0]))
C0 = [x for x in recC for _ in range(2)]
j1, cls0 = L.split3(C0)
classes = [sorted(set(C0[i] for i in c)) for c in cls0]
STRUCT = [
    [[0, 0, 1, 2, 3, 4]] * 3,
    [[0, 0, 0, 2, 3, 4], [1, 1, 0, 2, 3, 4], [1, 1, 0, 2, 3, 4]],
    [[0, 0, 1, 1, 3, 4], [0, 0, 2, 2, 3, 4], [1, 1, 2, 2, 3, 4]],
]
def nprime(A, n):
    tab = L.bad_table(A, n)
    N = np.zeros(1 << len(A), dtype=bool)
    for d, a in tab.items():
        if d % 3:
            N |= a
    return int((N & ~tab[1]).sum())
cnt = 0
all8 = 0
mx = {}
hist = {}
while time.time() - t0 < budget:
    m7 = rng.choice([1, 1, 7])
    r = rng.random()
    if r < 0.5:
        st = [list(v) for v in rng.choice(STRUCT)]
        for v in st:
            rng.shuffle(v)
        rng.shuffle(st)
        if rng.random() < 0.3:      # one element moved to another class modulo 5
            st[rng.randrange(3)][rng.randrange(6)] = rng.randrange(5)
    elif r < 0.8:
        k = rng.choice([2, 3, 4, 5])
        st = [[rng.randrange(k) for _ in range(6)] for _ in range(3)]
    else:
        # pairs of equal elements, dealt to few classes
        k = rng.choice([3, 4, 5])
        st = [[x for x in [rng.randrange(k) for _ in range(3)] for _ in range(2)] for _ in range(3)]
    perm = rng.sample(range(5), 5)
    C = []
    for t in range(3):
        for kk, a in enumerate(classes[t]):
            for x in st[t][2 * kk:2 * kk + 2]:
                y = G.crt(a, 243, perm[x], 5)
                if m7 > 1:
                    y = G.crt(y, 1215, rng.choice([0, 0, 1, 2, 3]), 7)
                C.append(y)
    n = 1215 * m7
    pc = L.pieces(C, n)
    cl3 = pc['cls']
    assert [len(c) for c in cl3] == [6, 6, 6]
    s = [L.sigma(18, c) for c in cl3]
    eq = (s[0] == s[1]) & (s[1] == s[2])
    Sp = pc['II'] & ~pc['F0'] & ~eq
    nS = int(Sp.sum())
    nIII = int((pc['III'] & ~pc['F0']).sum())
    nZ = int(pc['Z'].sum())
    K = [[C[i] for i in c] for c in cl3]
    nc = [nprime(K[1] + K[2], n), nprime(K[0] + K[2], n), nprime(K[0] + K[1], n)]
    assert all(v in (0, 4, 6, 8) for v in nc), ("N12", n, C, nc)
    cap = (nc[0] * nc[1] + nc[0] * nc[2] + nc[1] * nc[2]) // 2
    assert nS <= cap, ("E666 (1) FAILS", n, C, nS, nc)
    if nc == [8, 8, 8]:
        all8 += 1
        assert nS <= 36, ("CLAIM (36) FAILS", n, C, nS)
    assert nS <= 80 and nZ <= 8512, ("CLAIM (80, 8512) FAILS", n, C, nS, nZ)
    assert nIII <= 1248
    key = tuple(sorted(nc, reverse=True))
    h = hist.setdefault(key, [0, -1, -1])
    h[0] += 1
    h[1] = max(h[1], nS)
    h[2] = max(h[2], nZ)
    cnt += 1
print("done: %d multisets with 3-split (6,6,6) (the record's 3-tree), seed %d; no assertion failed; with n_1 = n_2 = n_3 = 8: %d; seconds %.0f" % (cnt, seed, all8, time.time() - t0))
for key in sorted(hist, reverse=True):
    print("   (n_c) = %s: %d multisets, largest |S'| %d (cap by E666 (1): %d), largest |Z(C)| %d" % (
        key, hist[key][0], hist[key][1], (key[0] * key[1] + key[0] * key[2] + key[1] * key[2]) // 2, hist[key][2]))
