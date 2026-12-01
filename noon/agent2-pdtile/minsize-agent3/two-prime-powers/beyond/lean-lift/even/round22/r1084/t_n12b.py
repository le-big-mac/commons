"""R1084: one built multiset of twelve elements on Z_35 with N_7 not empty (the other branch of the step of Lemma S1084):
six single elements in the classes 1, ..., 6 modulo 7, all in the class 0 modulo 5, and six elements in the class 0
modulo 7, one in each class modulo 5 and a second one in the class 0.  Printed: |N'| and the sums of its signings.
ASSERTED: |N'| <= 6, and the sums are not all +-10 (so the first branch does not apply to it)."""
import numpy as np
import r1084lib as L
B = sorted(next(x for x in range(35) if x % 7 == a and x % 5 == b) for a, b in [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 0)])
sg = L.signs(12); sm = sg.sum(axis=1); bad = np.zeros(4096, dtype=bool); byd = {}
for d in (5, 7, 35):
    b = L.bad_at(B, d, sg) & (sm != 0); byd[d] = int(b.sum()); bad |= b
k = int(bad.sum()); sums = sorted(set(int(x) for x in sm[bad]))
assert k <= 6 and sums not in ([], [-10, 10])
print('Z_35 %s: |N\'| = %d (outside F_0 and bad at 5: %d, at 7: %d, at 35: %d); the sums of its signings: %s' % (B, k, byd[5], byd[7], byd[35], sums))
