"""Z20, test of Lemma D: first split (16,2,2) under (H) with i = 1, on Z_(3*25*7), Z_(3*5*7*11), Z_(3*5*7*13), Z_(3*5*7):
the signings c of Y(C) whose difference of class sums sigma(C_16) - sigma(P) is one of +-14, +-4, +-18, +-6 (kind E)
number at most 32, and c -> (c on C_16, -c on P) is one-to-one on them.  Since 9 does not divide the modulus,
Y(C) = Z(C) minus the signings with three equal class sums.  The sixteen and P are laid modulo 7 as (4,4,2,2,2,2,2)
at random (so P lies in a class of two, in a class of four, or in two classes), P' congruent to P modulo 7 element by
element, or exchanged, or with one residue changed; modulo 11 or 13 zero, random or in pairs; the classes modulo 5 are
(6,6,4,4) at random.  Exact (zcnt).  ASSERTS both clauses for every multiset.   usage: test_d.py SEED SECONDS"""
import sys, time, random
import numpy as np
import zcnt
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed)
S = zcnt.Signings(20)
BITS = (1 - 2 * ((np.arange(1 << 20)[:, None] >> np.arange(20)) & 1)).astype(np.int8)
SE = {14, -14, 4, -4, 18, -18, 6, -6}
t0 = time.time(); num = 0; withE = 0; mx = 0; tau0 = 0; hist = {}
while time.time() - t0 < secs:
    mods = rng.choice(([25, 7], [5, 7], [5, 7, 11], [5, 7, 13], [25, 7]))
    c5 = [0] * 6 + [1] * 6 + [2] * 4 + [3] * 4; rng.shuffle(c5)
    r5 = [c + 5 * rng.randrange(mods[0] // 5) for c in c5]
    a7 = [0] * 4 + [1] * 4 + [2, 2, 3, 3, 4, 4, 5, 5, 6, 6]; rng.shuffle(a7)        # the eighteen of A = C_16 u P
    w = rng.choice(('same', 'same', 'swap', 'one'))
    p7 = [a7[16], a7[17]] if w == 'same' else [a7[17], a7[16]] if w == 'swap' else [a7[16], rng.randrange(7)]
    r7 = a7 + p7
    res = [r5, r7]
    if len(mods) == 3:
        q = mods[2]; st = rng.choice(('zero', 'random', 'pairs'))
        res.append([0] * 20 if st == 'zero' else [rng.randrange(q) for _ in range(20)] if st == 'random' else [(t // 2) % q for t in rng.sample(range(20), 20)])
    cls3 = [0] * 16 + [1, 1, 2, 2]
    n = 3
    for q in mods: n *= q
    C = [zcnt.crt([cls3[t]] + [r[t] for r in res], [3] + mods) for t in range(20)]
    Z = np.flatnonzero(zcnt.analyse(C, n, S, want_sets=True)['sets']['Z'])
    sg = BITS[Z].astype(np.int16)
    aC = sg[:, :16].sum(axis=1); aP = sg[:, 16:18].sum(axis=1); aQ = sg[:, 18:20].sum(axis=1)
    kindE = np.array([int(x - y) in SE for x, y in zip(aC, aP)], dtype=bool) & ~((aC == aP) & (aP == aQ))
    k = int(kindE.sum()); num += 1; withE += k > 0; mx = max(mx, k); hist[k] = hist.get(k, 0) + 1
    assert k <= 32, (C, n, k)
    eta = {tuple(int(v) for v in row[:18]) for row in sg[kindE]}
    assert len(eta) == k, (C, n, k, len(eta))
    tau0 += int((aP[kindE] == 0).sum())
print('seed %d: %d multisets in %d s, %d with signings of the kind E; at most 32 of them and c -> eta one-to-one in every multiset (asserted); the largest number: %d; numbers met with their multisets: %s; signings of the kind E with opposite signs on P, over all multisets: %d'
      % (seed, num, time.time() - t0, withE, mx, sorted(hist.items(), reverse=True)[:8], tau0))
