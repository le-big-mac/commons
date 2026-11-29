r"""Referee, second look, Remark D'.  (1) an even modulus: fourteen elements on Z_2.  (2) the author's family (E2's
residues modulo 189, every placement of the seven pairs modulo 5) with my own counter (primes p = 1 mod d, as lift.py;
errs only upward): the largest count, the number with 4046, the shape "(4,4,2,2,2) at 5 with P u P' one class of four";
for a sample of those with 4046, exactly (rlib): the count, N'(A), N'(A'), and that A, A' have classes (4,2,2,2,2) modulo 5.
(3) is this family the one of my first report (E2 modulo 27 with the pairs in the classes 0..6 modulo 7)?
usage: d2.py SEED"""
import sys, time, random, itertools
from collections import Counter
import numpy as np
src = open('lift.py').read(); exec(src[:src.index('t0 = time.time(); res = Counter()')].replace('SECS = float(sys.argv[2])', 'SECS = 0'))
print('(1) seven 0 and seven 1 on Z_2: %d bad signings of 16384; fourteen 0 on Z_2: %d' % (rlib.count([0] * 7 + [1] * 7, 2), rlib.count([0] * 14, 2)))
E2 = [97, 127, 298, 469, 481, 500, 870]; n = 945
r7 = [b % 7 for b in E2]
aff = [(u, t) for u in range(1, 7) for t in range(7) if [(u * k + t) % 7 for k in range(7)] == r7]
print('(3) E2\'s pairs modulo 7: %s; my first family had %s; maps y -> uy + t modulo 7 from the one to the other: %d' % (r7, list(range(7)), len(aff)))
t0 = time.time(); hist = Counter(); n46 = 0; nshape = 0; both = 0; sample = []
c3 = Counter(b % 3 for b in E2); small = [b for b in E2 if c3[b % 3] == 1]          # the pairs P, P' (classes of one pair modulo 3)
for pl in itertools.product(range(5), repeat=7):
    B = [rlib.crt([b % 189, x], [189, 5]) for b, x in zip(E2, pl) for _ in (0, 1)]
    c = hcount(B, n); hist[c] += 1
    c5 = Counter(pl); pp = [x for b, x in zip(E2, pl) if b in small]
    sh = sorted(c5.values()) == [1, 1, 1, 2, 2] and pp[0] == pp[1]
    nshape += sh
    if c >= 4046:
        n46 += 1; both += sh
        if rng.random() < 0.04: sample.append(B)
print('(2) placements %d; by count, the largest: %s; with 4046 or more: %d; of the shape: %d; with 4046 and of the shape: %d; seconds %d'
      % (sum(hist.values()), dict(sorted(hist.items(), reverse=True)[:5]), n46, nshape, both, time.time() - t0))
ok = 0
for B in sample:
    j0, cls = rlib.split3(B, n); C = [B[i] for i in cls[0]]; P = [B[i] for i in cls[1]]; P2 = [B[i] for i in cls[2]]
    res = []
    for X in (C + P, C + P2):
        pc = rlib.pieces(X, n); res.append((2 * int((pc['N'] & ~pc['F0']).sum()), sorted(Counter(b % 5 for b in X).values())))
    good = rlib.count(B, n) == 4046 and all(r == (8, [2, 2, 2, 2, 4]) for r in res)
    ok += good
    if not good: print('   DIFFERENT', B, res)
print('    sample of those with 4046 examined exactly: %d; with count 4046, N\'(A) = N\'(A\') = 8 and classes (4,2,2,2,2) modulo 5 for A and A\': %d' % (len(sample), ok))
