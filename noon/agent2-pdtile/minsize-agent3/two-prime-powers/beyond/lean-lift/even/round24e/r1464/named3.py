r"""R1464, after the reports: the two pairs of referee r1464a's change R5, counted by my program (fifth form; every
assertion of t_pairs24.check on each).  (1) T14's multiset with 4046 bad signings as X, with Y six equal elements: the
number of case (C1).  (2) A pair with X of 3-split (10,2,2), X_10 = (6,2,2) and v_Y < j_6.
usage: named3.py"""
import time
import t_pairs24
stats = {}; t0 = time.time()
X = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]; Y = [0] * 6
c, case = t_pairs24.check(X, Y, 945, stats)
print('referee r1464a, R5 (1): Z_945 X = %s Y = %s: |PP| = %d, case %s' % (X, Y, c, case))
X = [324, 324, 918, 918, 1431, 1431, 327, 327, 1869, 1869, 325, 325, 2270, 2270]; Y = [574, 574, 259, 259, 2779, 2779]
c, case = t_pairs24.check(X, Y, 2835, stats)
print('referee r1464a, R5 (2): Z_2835 X = %s Y = %s: |PP| = %d, case %s' % (X, Y, c, case))
t_pairs24.report(stats, time.time() - t0)
