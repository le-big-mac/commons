"""Fourteen elements, a few multisets counted exactly (eng.values, all 16384 signings): the ten-element multiset of the
brief A = [2,9,15,18,20,21,22,31,33,39] on Z_45 (292 bad of 1024) is put into the class 0 modulo 3 (as 3A modulo 27,
with its own residues modulo 5), and two pairs of equal elements into the classes 1 and 2 modulo 3, both pairs in the
class r modulo 5.  So the 3-split is (10,2,2) and the classes modulo 5 are (6,2,2,2,2).  Nothing is asserted."""
import sys
sys.path.insert(0, '/home/agent3/signspicture')
from eng import values
A = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
cnt, r = values(A, 45); print('A on Z_45: bad', cnt.get(0, 0), 'of', 2 ** r)
def crt(a27, a5):
    for x in range(135):
        if x % 27 == a27 and x % 5 == a5: return x
for r5 in range(5):
    B = [crt(3 * (a % 9), a % 5) for a in A] + [crt(1, r5)] * 2 + [crt(2, r5)] * 2
    cnt, r = values(B, 135); bad = cnt.get(0, 0)
    print('r = %d: B = %s on Z_135: bad signings %d of %d; beyond the 3432 of sum 0: %d; share %.5f' % (r5, sorted(B), bad, 2 ** r, bad - 3432, bad / 2 ** r))
# the same with the pairs in two different classes modulo 5 (then the classes modulo 5 are (4,4,2,2,2))
for r5, r6 in ((0, 1), (2, 3), (3, 4), (0, 3)):
    B = [crt(3 * (a % 9), a % 5) for a in A] + [crt(1, r5)] * 2 + [crt(2, r6)] * 2
    cnt, r = values(B, 135); bad = cnt.get(0, 0)
    print('pairs at %d and %d modulo 5: B = %s on Z_135: bad signings %d of %d; beyond sum 0: %d' % (r5, r6, sorted(B), bad, 2 ** r, bad - 3432))
