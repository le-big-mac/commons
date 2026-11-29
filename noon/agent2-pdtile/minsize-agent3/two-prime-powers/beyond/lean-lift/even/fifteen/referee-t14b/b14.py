"""Theorem B14: recount of the named multisets, by divisor, with the referee's library; and from the definition in
floating point (every n-th root of unity), and wholly in int64."""
import numpy as np, sys
from collections import Counter
import rlib

NAMED = [
 ('E2 Z_945', [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945),
 ('E1 Z_135', [19, 19, 28, 28, 51, 51, 56, 56, 112, 112, 115, 115, 118, 118], 135),
 ('E1b Z_135', [10, 10, 25, 40, 73, 73, 82, 82, 99, 99, 104, 104, 106, 121], 135),
 ('brief Z_135', [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], 135),
 ('ten of the brief Z_45', [2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45),
 ('twelve Z_45', [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45),
]
for name, B, n in NAMED:
    m = len(B)
    pc = rlib.pieces(B, n); A = pc['A']; mk = pc['mk']; F0 = pc['F0']
    total = 2 * int(pc['BAD'].sum())
    # int64 cross-check
    mi = rlib.masks_int(B, n)
    same = all(np.array_equal(mk[d], mi[d]) for d in mk)
    # floating point from the definition: every n-th root of unity
    Af = A.astype(np.complex128)
    badf = np.zeros(A.shape[0], dtype=bool); big0 = 0.0; small1 = 9.0
    for k in range(n):
        z = np.exp(2j * np.pi * k * np.array(B) / n)
        val = np.abs(Af @ z)
        is0 = val < 1e-7
        if is0.any(): big0 = max(big0, float(val[is0].max()))
        if (~is0).any(): small1 = min(small1, float(val[~is0].min()))
        badf |= is0
    print('%s %s: bad %d of %d; sum 0: %d; beyond: %d; int64 masks equal: %s; floating definition: %d (largest taken as 0 %.2e, smallest other %.2e) %s'
          % (name, B, total, 2 ** m, 2 * int(F0.sum()), total - 2 * int(F0.sum()), same, 2 * int(badf.sum()), big0, small1,
             'EQUAL' if np.array_equal(badf, pc['BAD']) else 'DIFFERENT'))
    least = Counter(); each = {}
    seen = np.zeros(A.shape[0], dtype=bool)
    for d in sorted(mk):
        x = mk[d] & ~F0
        if x.any(): each[d] = 2 * int(x.sum())
        new = x & ~seen
        if new.any(): least[d] = 2 * int(new.sum())
        seen |= x
    print('   outside sum 0, by the least divisor at which bad:', dict(least))
    print('   outside sum 0, bad at d, each d:', each)
    s = np.abs(A.sum(axis=1)); bs = Counter()
    for v in s[pc['BAD']]: bs[int(v)] += 2
    print('   bad by the absolute sum of the signs:', dict(sorted(bs.items())))
    print('   3-split level', pc['j0'], 'classes', [len(c) for c in pc['cls']],
          '; N\' %d; II\\F0 %d; III\\F0 %d; LOW subset of N: %s' % (2 * int((pc['N'] & ~F0).sum()), 2 * int((pc['II'] & ~F0).sum()),
           2 * int((pc['III'] & ~F0).sum()), not (pc['LOW'] & ~pc['N']).any()))
    for q in (3, 9, 27, 5, 25, 7):
        if n % q == 0: print('   classes modulo %d: %s' % (q, sorted(Counter(b % q for b in B).values(), reverse=True)), end='')
    print()
