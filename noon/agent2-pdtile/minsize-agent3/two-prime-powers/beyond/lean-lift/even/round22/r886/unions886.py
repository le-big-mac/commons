"""R886: tests of what Lemma S886 takes from fourteen and sixteen elements (T14's Lemma N14 with Remark N14', T16's Lemma N16 with
Remark N16'), on moduli prime to 3, by exact counts over all signings (lib886.nprime: the counter exactn.py).
mode 14: A = X u Y, eight and six elements.  Asserted: |N'(A)| <= 34; rho = the largest number of signings of N'(A) with one part on X
   is at most 11, unless A is one full group (6,2,2,2,2) at its first live level of 5 and Y is its class of six ('special'): then
   at most 16, and at most ONE signing of N'(A) has a given part on Y; for one full group (4,4,2,2,2): rho <= 10.
mode 16: A = X u X', eight and eight.  Asserted: |N'(A)| <= 136; |N'(A)| <= 96 unless A is one full group (4,4,4,2,2), (6,4,2,2,2),
   (8,2,2,2,2) at its first live level of 5; for these: the signings bad at 5^(i_1) outside F_0 are exactly 128, 120, 112, the
   largest number of them with one part on X is exactly the number a of tab886.py, and at most 8 signings of N'(A) are not among them;
   if A has no live level of 5: |N'(A)| <= 80 (added for the second run).
usage: unions886.py MODE SEED SECONDS"""
import sys, time, random
import numpy as np
from collections import Counter
import lib886, gen886, exactn
mode, seed, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
PPS = [[(5, 1)], [(5, 2)], [(5, 1), (7, 1)], [(5, 2), (7, 1)], [(5, 1), (11, 1)], [(5, 1), (7, 1), (11, 1)], [(5, 1), (7, 1), (13, 1)], [(7, 1), (11, 1)], [(7, 1), (13, 1)], [(5, 1), (7, 2)], [(7, 1)], [(5, 3)]]
st = Counter(); mx = Counter(); k = 0
while time.time() - t0 < secs:
    pps = rng.choice(PPS); n = 1
    for p_, k_ in pps: n *= p_ ** k_
    A = gen886.multiset(rng, pps, mode)
    if rng.random() < 0.4: A = [A[i // 2 * 2] for i in range(mode)]
    r = rng.random()
    if r < 0.4: rng.shuffle(A)
    elif r < 0.6: A = A[::-1]
    N1 = lib886.nprime(A, n); nn = len(N1); k += 1
    i1, L, g = lib886.levels5(A, n)
    if mode == 14:
        X, Y = A[:8], A[8:]
        rho = lib886.max_restrict(N1, range(8)); rhoY = lib886.max_restrict(N1, range(8, 14))
        sp = (L == (6, 2, 2, 2, 2) and len(set(b % 5 ** i1 for b in Y)) == 1)
        assert nn <= 34, (A, n)
        assert rho <= (16 if sp else 11), ('rho', A, n, rho, sp)
        if sp: assert rhoY <= 1, ('special: the part on Y', A, n)
        if L == (4, 4, 2, 2, 2): assert rho <= 10, ('(4,4,2,2,2)', A, n)
        key = 'special' if sp else ('one full group %s' % (L,) if L in ((6, 2, 2, 2, 2), (4, 4, 2, 2, 2)) else 'other')
        st[key] += 1; mx[key + ': largest rho'] = max(mx[key + ': largest rho'], rho); mx[key + ': largest |N\'|'] = max(mx[key + ': largest |N\'|'], nn)
        if nn > 22: st['|N\'| > 22'] += 1
    else:
        X, X2 = A[:8], A[8:]
        assert nn <= 136, (A, n)
        if L in lib886.THREE:
            S = exactn.Signings(16); b5 = S.bad_at(A, 5 ** i1); b5 = b5[lib886.sigma(16, range(16))[b5] != 0]
            assert len(b5) == {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112}[L], (A, n)
            rest = np.setdiff1d(N1, b5); assert len(rest) <= 8 and len(np.setdiff1d(b5, N1)) == 0, ('N\' minus N_5', A, n)
            keys = sorted(set(b % 5 ** i1 for b in A)); kx = tuple(sum(1 for b in X if b % 5 ** i1 == c) for c in keys); kx2 = tuple(sum(1 for b in X2 if b % 5 ** i1 == c) for c in keys)
            a = lib886.best_part(kx, kx2); assert lib886.max_restrict(b5, range(8)) == a, ('a', A, n)
            assert lib886.max_restrict(N1, range(8)) <= a + 4
            key = 'one full group %s' % (L,); mx[key + ': largest |N\' minus N_5|'] = max(mx[key + ': largest |N\' minus N_5|'], len(rest)); mx[key + ': largest a'] = max(mx[key + ': largest a'], a)
        else:
            assert nn <= 96, ('n1 <= 96', A, n, nn); key = 'other'
            if i1 is None:
                assert nn <= 80 and nn <= 8, ('U16 (iii), (iii prime: R14a Fact E16)', A, n, nn); st['no live level of 5 (U16 (iii) asserted)'] += 1; mx['no live level of 5: largest |N\'|'] = max(mx['no live level of 5: largest |N\'|'], nn)
        st[key] += 1; mx[key + ': largest |N\'|'] = max(mx[key + ': largest |N\'|'], nn)
        if nn > 40: st['|N\'| > 40'] += 1
print('mode %d, seed %d, %.0f s: %d multisets of %d elements, every clause asserted' % (mode, seed, time.time() - t0, k, mode))
for key in sorted(st): print('   %s: %d multisets' % (key, st[key]))
for key in sorted(mx): print('   %s: %d' % (key, mx[key]))
