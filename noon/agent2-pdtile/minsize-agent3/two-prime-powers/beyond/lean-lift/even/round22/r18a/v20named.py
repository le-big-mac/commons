"""R18a: two built multisets of twenty elements on Z_35 for Lemma V20 (one group of 5 with a class of three), in which the
signings of the proof's case k = i exist: seven equal signs on the class of three with each class of four, and the class
of five (of six) with sum 3t (-4t).  Held against every assertion of u20.analyse (among them |N'(A)| <= 140); the numbers
of signings bad at 35 and not at 5 or 7 are printed and asserted to be positive and at most 10 (12)."""
import numpy as np
import u20, lib22

def el(a, b):   # a modulo 5, b modulo 7
    return (a * 21 + b * 15) % 35

def run(name, cls, cap):
    A = [el(a, b) for a, bs in enumerate(cls) for b in bs]
    assert len(A) == 20
    nnp, nexc, f = u20.analyse(A, 35)
    bs = lib22.badsets(A, 35)
    z = np.zeros(1 << 20, dtype=bool)
    only35 = bs.get(35, z) & ~bs.get(5, z) & ~bs.get(7, z) & ~bs[1]
    k = int(only35.sum())
    print('%s: classes modulo 5 %s, modulo 7 %s: |N\'(A)| = %d, bad at 35 and not at 5, 7, 1: %d (bound %d), |Exc| = %d' % (name, f, lib22.classes(A, 7), nnp, k, cap, nexc))
    assert 0 < k <= cap and nnp <= 140

# (5,4,4,4,3): U_3 in the classes 0,1,2 modulo 7; each class of four in 3,4,5,6; the class of five in 0,1,2,0,0
run('(5,4,4,4,3)', [[0, 1, 2], [3, 4, 5, 6], [3, 4, 5, 6], [3, 4, 5, 6], [0, 1, 2, 0, 0]], 10)
# (6,4,4,3,3): both classes of three in 0,1,2; both classes of four in 3,4,5,6; the class of six in 3,4,5,6,3,3
run('(6,4,4,3,3)', [[0, 1, 2], [0, 1, 2], [3, 4, 5, 6], [3, 4, 5, 6], [3, 4, 5, 6, 3, 3]], 12)
print('no assertion failed')
