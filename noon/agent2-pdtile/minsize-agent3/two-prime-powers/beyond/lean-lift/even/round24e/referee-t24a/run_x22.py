# Referee: T22's Remark X (ii) one size up for the first split (22,2): the column III of (R2) with the record of twenty-two
import time
import mycount as mc
PAIRS = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
A = [x for x in PAIRS for _ in range(2)]
t0 = time.time()
bad, sums = mc.count_all(A, 93555)
print('the eleven pairs on Z_93555: bad', 2 * int(bad.sum()), '; outside F0', 2 * int((bad & (sums != 0)).sum()), '(%.0f s)' % (time.time() - t0))
B = [9 * a for a in A] + [1, 1]
t0 = time.time()
r = mc.pieces(B, 9 * 93555)
mc.show('nine times the record of twenty-two with 1, 1', B, 9 * 93555, r, time.time() - t0)
print('column III of (22,2): 262996; counted', r['IIIout'])
