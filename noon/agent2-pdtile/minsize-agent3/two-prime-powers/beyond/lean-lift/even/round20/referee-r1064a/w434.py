# referee, third look: the weight of the signings of N_5 (bad at 5^(i_1), sum not 0) of fourteen elements, sum over them of w(tau) + 1,
# for every choice of the four elements of Z, for some of the "seven other structures" of T14's Lemma N14; my own library (rf).
import itertools, random
from math import comb
import numpy as np
import rf
def weight_max(A, n, d5):
    V = rf.values(A, d5); bad = ~np.any(V, axis=1); s = rf.sums(len(A)); idx = np.nonzero(bad & (s != 0))[0]
    S = rf.signs(len(A))[idx]            # the signings of N_5
    # every other divisor prime to 3: which further signings of N'(A) exist (only reported)
    anyb = np.zeros(1 << len(A), dtype=bool)
    for d in rf.divisors(n):
        if d % 3: anyb |= ~np.any(rf.values(A, d), axis=1)
    nprime = int((anyb & (s != 0)).sum())
    best = (-1, None); hist = {}
    for Z in itertools.combinations(range(len(A)), 4):
        tau = -S[:, list(Z)].sum(axis=1)
        w = sum(comb(6, (6 + int(t)) // 2) + 1 for t in tau)
        hist[w] = hist.get(w, 0) + 1
        if w > best[0]: best = (w, Z)
    return len(idx), nprime, best, len(hist)
def lift(A25, n, rng):                  # the same classes modulo 25, other residues at random
    out = []
    for a in A25:
        cands = [x for x in range(n) if x % 25 == a]; out.append(rng.choice(cands))
    return out
def el(g, t): return g + 5 * t
structs = {
 '(5,1,1,1,1) and (1,1,1,1,1)': [el(0, 0)] * 5 + [el(0, t) for t in range(1, 5)] + [el(1, t) for t in range(5)],
 '(3,1,1,1,1) twice': [el(0, 0)] * 3 + [el(0, t) for t in range(1, 5)] + [el(1, 0)] * 3 + [el(1, t) for t in range(1, 5)],
 '(3,3,1,1,1) and (1,1,1,1,1)': [el(0, 0)] * 3 + [el(0, 1)] * 3 + [el(0, t) for t in range(2, 5)] + [el(1, t) for t in range(5)],
 '(4,2,2,2,2) and two further in one subclass of another group': [el(0, 0)] * 4 + [el(0, t) for t in range(1, 5) for _ in (0, 1)] + [el(1, 0)] * 2,
}
rng = random.Random(5)
for name, A in structs.items():
    assert len(A) == 14
    k, npr, best, nh = weight_max(A, 25, 25)
    print('%s on Z_25: signings bad at 25 outside F_0: %d (N\' in all: %d); the largest weight over the 1001 choices of Z: %d, at Z = %s' % (name, k, npr, best[0], best[1]))
    for n in (175, 125):
        B = lift(A, n, rng) if n == 175 else [5 * a for a in A]      # on Z_125 the same structure one level up
        k2, npr2, best2, _ = weight_max(B, n, 25 if n == 175 else 125)
        print('    the same structure on Z_%d: signings bad at %d outside F_0: %d (N\' in all: %d); the largest weight: %d' % (n, 25 if n == 175 else 125, k2, npr2, best2[0]))
        assert (k2, best2[0]) == (k, best[0])
