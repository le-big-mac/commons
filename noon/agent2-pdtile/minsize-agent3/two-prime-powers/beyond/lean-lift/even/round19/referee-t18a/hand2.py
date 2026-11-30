# The wording of Lemma N18 (a): "at most 6 with largest prime 11" read without "all levels live".
# Eighteen multiples of 11 on Z_77 with the classes (4,4,2,2,2,2,2) modulo 7; and the same idea for 13 on Z_91.
import numpy as np
from rc import bad_at, signs, all_live
S, zero = signs(18); nz = ~zero
for q, n in ((11, 77), (13, 91)):
    B = [q*r % n for r in [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]]
    b7 = bad_at(B, 7) & nz; bq = bad_at(B, q) & nz; bn = bad_at(B, n) & nz
    print('Z_%d' % n, sorted(B), ': signings outside sum 0 bad at 7:', 2*int(b7.sum()), ' at %d:' % q, 2*int(bq.sum()), ' at %d:' % n, 2*int(bn.sum()),
          ' bad at %d and not at 7:' % n, 2*int((bn & ~b7).sum()), ' levels of %d all live:' % n, all_live(B, n))
