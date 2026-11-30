"""T16.  Lemma E664 (2), (3) exhaustively on Z_15: ALL multisets of sixteen elements of Z_15 with classes (6,6,4) modulo 3 and
classes of sizes s modulo 5, s = (4,4,4,2,2) or (6,4,2,2,2) in one order of the classes (see the comment in the loop); exact (t16lib.badmasks).
For each: S' (signings of II outside F_0 whose three class sums are not all equal), N', the whole count.
Asserted: |S'| <= 4 for (4,4,4,2,2), <= 8 for (6,4,2,2,2); |S'| + |N'| <= 140; bad signings outside F_0 at most 2348.
A multiset on Z_15 is a 3 x 5 matrix of multiplicities; classes modulo 3 are taken as K (row 0), K' (row 1), D (row 2);
matrices that differ by exchanging K and K' are both counted.  usage: exh15.py 44422 | 64222"""
import sys, itertools
import numpy as np
import t16lib
s0 = tuple(int(c) for c in sys.argv[1])
def rows(total, caps):
    def rec(i, left):
        if i == len(caps):
            if left == 0: yield ()
            return
        for x in range(min(caps[i], left) + 1):
            for rest in rec(i + 1, left - x): yield (x,) + rest
    return rec(0, total)
el = lambda t, c: (10 * t + 6 * c) % 15       # the element of Z_15 that is t modulo 3 and c modulo 5
count = 0; hist = {}; worst = (0, None); fails = 0
for s in [s0]:   # one order of the classes modulo 5 is enough: 'bad at 5' and 'bad at 15' are 'five equal sums' and 'five equal slices at a
                 # root of order 3' (F1), which do not change when the five classes are permuted (a first run over all orders was stopped by me: too long)
    for d in rows(4, s):
        for k in rows(6, tuple(a - b for a, b in zip(s, d))):
            k2 = tuple(a - b - c for a, b, c in zip(s, d, k))
            B = [el(0, c) for c in range(5) for _ in range(k[c])] + [el(1, c) for c in range(5) for _ in range(k2[c])] + [el(2, c) for c in range(5) for _ in range(d[c])]
            A, bm = t16lib.badmasks(B, 15); sm = A.sum(axis=1); F0 = sm == 0
            sums = [A[:, :6].sum(axis=1), A[:, 6:12].sum(axis=1), A[:, 12:].sum(axis=1)]
            eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
            N = bm[1] | bm[5]; II = bm[3] | bm[15]
            Sp = 2 * int((II & ~F0 & ~eq).sum()); Np = 2 * int((N & ~F0).sum()); beyond = 2 * int(((N | II) & ~F0).sum())
            count += 1; hist[(Sp, Np)] = hist.get((Sp, Np), 0) + 1
            if Sp > (4 if s0 == (4, 4, 4, 2, 2) else 8) or Sp + Np > 140 or beyond > 2348:
                fails += 1; print('FAILURE', B, Sp, Np, beyond, flush=True)
            if beyond > worst[0]: worst = (beyond, B)
print('classes %s modulo 5 (in this order), classes (6,6,4) modulo 3, on Z_15: %d multisets, failures %d' % (s0, count, fails))
print('number of multisets by (|S\'|, |N\'|): ' + '; '.join('(%d, %d): %d' % (a, b, c) for (a, b), c in sorted(hist.items())))
print('largest count outside F_0: %d, at %s' % worst)
