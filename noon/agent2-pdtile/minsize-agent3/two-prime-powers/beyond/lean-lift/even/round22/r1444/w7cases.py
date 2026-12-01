"""R1444: the six built multisets of eighteen elements on Z_35 behind Lemma W7 and Statement C18+ (the structures of 7 with
254/252, 252, 210, 210, 200 by Tool 2), counted exactly: |N'|, the signings at 5 outside F_0, the signings outside F_0
bad at 7 or 35 and not at 5 (M7), and the largest weight W(A, Y) over all 3060 positions of Y."""
import itertools
import numpy as np
import lib22
CASES = [('(12,1^6) at 7, (14,1,1,1,1) at 5', [0] * 12 + [1, 2, 3, 4, 5, 6], [0] * 8 + [1, 2, 3, 4] + [0] * 6),
         ('(12,1^6) at 7, (9,6,1,1,1) at 5', [0] * 12 + [1, 2, 3, 4, 5, 6], [0] * 9 + [2, 3, 4] + [1] * 6),
         ('(9,4,1^5) at 7, (14,1,1,1,1) at 5', [0] * 9 + [1] * 4 + [2, 3, 4, 5, 6], [0] * 9 + [1, 2, 3, 4] + [0] * 5),
         ('(10,3,1^5) at 7, (14,1,1,1,1) at 5', [0] * 10 + [1] * 3 + [2, 3, 4, 5, 6], [0] * 6 + [1, 2, 3, 4] + [0] * 3 + [0] * 5),
         ('(7,6,1^5) at 7, (14,1,1,1,1) at 5', [0] * 7 + [1] * 6 + [2, 3, 4, 5, 6], [0] * 7 + [0, 0, 1, 2, 3, 4] + [0] * 5),
         ('(8,5,1^5) at 7, (14,1,1,1,1) at 5', [0] * 8 + [1] * 5 + [2, 3, 4, 5, 6], [0] * 4 + [1, 2, 3, 4] + [0] * 5 + [0] * 5)]
YS = np.array(list(itertools.combinations(range(18), 4))); WTAB = np.zeros(9, dtype=np.int64); WTAB[[0, 2, 4, 6, 8]] = [1, 4, 6, 4, 1]
for name, l7, l5 in CASES:
    A = [(21 * a + 15 * b) % 35 for a, b in zip(l5, l7)]          # 21 = 1 mod 5, 0 mod 7; 15 = 0 mod 5, 1 mod 7
    assert all(x % 5 == a and x % 7 == b for x, a, b in zip(A, l5, l7))
    bs = lib22.bad_sets(A, 35); H = lib22.half_signs(18); F0 = bs[1]
    P5 = bs[5] & ~F0; M7 = (bs[7] | bs[35]) & ~F0 & ~P5; Np = (bs[5] | bs[7] | bs[35]) & ~F0
    R = np.concatenate([H[Np], -H[Np]]).astype(np.int64); W = np.zeros(len(YS), dtype=np.int64)
    for s in range(0, len(R), 512): W += WTAB[R[s:s + 512][:, YS].sum(axis=2) + 4].sum(axis=0)
    print('%s: classes modulo 7 %s, modulo 5 %s: |N\'| = %d, at 5: %d, M7 = %d, largest W(A, Y) = %d' % (name, lib22.classes(A, 7), lib22.classes(A, 5), 2 * int(Np.sum()), 2 * int(P5.sum()), 2 * int(M7.sum()), int(W.max())))
