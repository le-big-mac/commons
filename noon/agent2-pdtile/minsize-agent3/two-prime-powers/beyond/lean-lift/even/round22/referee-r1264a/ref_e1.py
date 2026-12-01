"""Referee: moduli with at most two levels of 3 above the first split: 3032 pairs and |III°| = 18192 (the like of R1064's Remark E1)."""
import ref_lib as L
import ref_pairs as RP
import ref_22 as R22

X = [0] * 4 + [1] * 4 + [2] * 4
Y = [0, 0, 3, 3, 6, 6]
print('the pair on Z_9:', RP.check(X, Y, 9, direct=True))
B = [0] * 4 + [3] * 4 + [6] * 4 + [1, 1, 10, 10, 19, 19] + [2] * 4
R22.analyse(B, 27, 'mine, on Z_27 (two levels of 3 above the first split):')
# one level above the first split: X = (4,4,4) at level 2, Y six equal elements, on Z_9
B = [0] * 4 + [3] * 4 + [6] * 4 + [1] * 6 + [2] * 4
R22.analyse(B, 9, 'mine, on Z_9 (one level of 3 above the first split):')
RP.report(False)
