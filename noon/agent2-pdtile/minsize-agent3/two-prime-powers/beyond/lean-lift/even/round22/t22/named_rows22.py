"""T22: the column 'II' of (R5) and of (R6) on two BUILT multisets on Z_15 (the random multisets of test_rows22.py had
II empty for every first split with a single element or of mixed parity).
 V1, first split (20,1,1), rule (R5): the class A of twenty has sixteen elements in the class 0 modulo 5 and one in each
     other class; the two single elements lie in the class 0 modulo 5.  Then A with one single element is one full
     group (17,1,1,1,1) of 5, and II should have 2*C(16,9) + 2*C(16,8) = 48620 signings (column 62838).
 V2, first split (17,3,2), rule (R6): X (two elements) in the classes 1, 2 modulo 5; Z (three) in the classes 0, 3, 4;
     Y (seventeen): fifteen in the class 0 and one in each of 3, 4.  II should have 2*C(15,8) = 12870 signings (column 16668).
Counted over all 2^22 signings at every divisor of 15 (fast22); ASSERTED: |II| is the number expected and at most the
column; every bad signing outside F_0 is in N', II or III; the whole count is at most the row."""
from math import comb
import numpy as np
import fast22, tlib22, tables22
n = 15; ROWS = {r[0]: r for r in tables22.rows22()}
def run(name, B, expected):
    j0, s, parts = tlib22.split3(B, n); bs = fast22.bad_sets(B, n); F0 = bs[1]
    II = bs[3] | bs[15]; Np = bs[5] & ~F0; bad = (bs[3] | bs[5] | bs[15]) & ~F0
    sp, e, ii, iii_rules, iii, npr, first, tot, why = ROWS[s]; c = lambda x: 2 * int(x.sum())
    print('%s: Z_15 %s, first split %s: |II| = %d (expected %d; column %d); N\' %d; bad outside F_0 %d (row %d)' % (name, sorted(B), s, c(II), expected, ii, c(Np), c(bad), tot))
    assert j0 == 1 and c(II) == expected <= ii and c(bad) <= tot and c(Np) <= 8206 and not (bad & ~Np & ~II).any()
run('V1 (R5)', [0] * 16 + [6, 12, 3, 9] + [10] + [5], 2 * comb(16, 9) + 2 * comb(16, 8))
run('V2 (R6)', [6, 12] + [10] * 15 + [13, 4] + [5, 8, 14], 2 * comb(15, 8))
