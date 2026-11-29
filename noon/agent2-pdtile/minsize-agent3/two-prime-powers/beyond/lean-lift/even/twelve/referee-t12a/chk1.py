# single multisets: the numbers per divisor of the Z_45 example (to compare with section 17's second text), and
# examples for the referee's remark that Corollary B's conditions are not sufficient without "III has 32"
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t12a')
import numpy as np
from rlib import *
from ra_common import *

B = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
r = analyse(B, 45)
print('Z_45 example, signings bad at d (all, sum 0 included):', {d: int(mk.sum()) for d, mk in r['masks'].items()}, 'bad in all', int(r['bad'].sum()))
print('  classes modulo 3:', {c: sorted(b for b in B if b % 3 == c) for c in range(3)}, ' modulo 5:', {c: sorted(b for b in B if b % 5 == c) for c in range(5)})
print('  the eight alone: bad', count_bad([b for b in B if b % 3 == 2], 45), 'of 256')

def show(B, n, what):
    r = analyse(B, n)
    f1, info = check_row(B, n, r)
    f2, info2 = check_N12(B, n, r)
    print(what, sorted(B), 'on Z_%d:' % n, 'bad', int(r['bad'].sum()), 'split', info['sizes'], 'II\\F0', info['ii'], 'III\\F0', info['iii'],
          "N'", info['np'], 'extra', info['extra'], 'structure at 5', live_levels(B, n, 5), 'failures', f1 + f2)

# one element of the pair {22, 22} moved to 37 (same class modulo 3 and modulo 5, another class modulo 9)
show([5, 5, 22, 37, 26, 26, 27, 27, 29, 29, 38, 38], 45, 'pair {22,37}:')
# both pairs split modulo 9
show([5, 5, 22, 37, 26, 26, 27, 42, 29, 29, 38, 38], 45, 'pairs {22,37},{27,42}:')
# on Z_135: the pair's elements congruent modulo 9 and modulo 5 but not modulo 27 (lift of the example: b -> 3b' with 45 | ...)
B135 = [b + 45 * t for b, t in zip([5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], [0, 0, 0, 1, 0, 0, 0, 2, 0, 0, 0, 0])]
show(B135, 135, 'Z_135, pairs congruent modulo 45 only:')
# the pair in another class modulo 5 than the other pair (structure (4,2,2,2,2) with the class of four inside the eight)
show([5, 5, 20, 20, 11, 11, 17, 17, 13, 13, 9, 9], 45, 'class of four inside the eight:')
