"""Role O23, after the referee's report.  The numbers of the statements added after the report (the referee's items
"true and not drawn" 2, 3, 4, 5, 6, and what (O2) reads given N22's Lemma N22).  tab23.py (the tables of the text as
returned) is not changed."""
from math import comb
import tab23 as t
from tab19 import partitions
# R2: omega(18) for the powers of 5 with T18's Lemma C18 (5) (eighteen elements: |N_5 outside sum 0| <= 512)
OM18R = comb(18, 9) + 512; MAX7R = 2 * (OM18R // 2)
assert t.MAX7 == 2 * t.N5[17] == 49164 and t.T7_23[t.HEAVY7] == 49164
N23_NOT5_R = t.SEC5 + MAX7R + t.REST; CASE_NOT5_0_R = t.X23 + N23_NOT5_R
# R3: the nineteen elements at pure powers of 7
T7P_19 = t.pureq(7, 19, False); PURE7_19 = max(T7P_19.values())
D22_E5_R = t.LIVE7_22 * t.PURE7_22 + PURE7_19 + t.DREST; CASE_O3_OTHER_R = t.X23 + t.MAX5 + t.THIRD7H + t.REST + D22_E5_R
# R4: Lemma N22c sharper: the shape (4,3^6) has at most 2 * 3^6 signings; the classes modulo 5^i are of even size
S43 = ((4, 3, 3, 3, 3, 3, 3), 0); PHI43 = 2 * 3 ** 6
T7_22R = dict(t.T7_22); T7_22R[S43] = PHI43; PL7_22R = max(T7_22R.values())
TB_22_EVEN = {p: v for p, v in t.TB_22.items() if all(c % 2 == 0 for c in p)}; TMAX_22R = max(TB_22_EVEN.values())
N5_22R = t.PURE5_22 + TMAX_22R; N22CR = N5_22R + t.LIVE7_22 * PL7_22R + t.DREST
# R6: the row (15,5,3)
M1553 = t.msum(15, 5, 3); II1553 = M1553 + comb(5, 3) * t.NUP[18]
def row_r(split):
    N, II, III = t.row(split)
    if tuple(split) == (15, 5, 3): II = II1553
    return (N, II, III)
TOP5 = sorted(((sum(row_r(s)), s) for s in t.ROWS), reverse=True)[:5]
# R5: (15,3,1^5) with N_7(D) empty
CASE_153_EMPTY = t.X23 + t.MAX5 + t.PURE7_153 + t.REST + t.DREST
# given N22's Lemma N22
NU22 = 8206
if __name__ == '__main__':
    print('R2: omega(18) for the powers of 5 = C(18,9) + 512 = %d; (B7): |N_7(B)| <= %d (as returned %d); not heavy at 5: |N(B)| <= %d + %d + %d = %d (as returned %d); (O2): %d + |N\'(D)| (as returned %d)' % (OM18R, MAX7R, t.MAX7, t.SEC5, MAX7R, t.REST, N23_NOT5_R, t.N23_NOT5, CASE_NOT5_0_R, t.CASE_NOT5_0))
    print('R3: nineteen elements, one level of 7, pure:', t.top(T7P_19, 4), '; Lemma E23: %d * %d + %d + %d = %d (as returned %d); (O3), another structure of 7: %d (as returned %d)' % (t.LIVE7_22, t.PURE7_22, PURE7_19, t.DREST, D22_E5_R, t.D22_E5, CASE_O3_OTHER_R, t.CASE_O3_OTHER))
    print('R4: twenty-two elements: one level of 7 outside sum 0, with %d at (4,3^6):' % PHI43, t.top(T7_22R, 4), '; the classes modulo 5^i of even size:', t.top(TB_22_EVEN, 4), '; |N\'(D)| <= (%d + %d) + %d * %d + %d = %d (as returned %d); (O2) with it: %d + %d = %d' % (t.PURE5_22, TMAX_22R, t.LIVE7_22, PL7_22R, t.DREST, N22CR, t.N22C, CASE_NOT5_0_R, N22CR, CASE_NOT5_0_R + N22CR))
    print('R5: (15,3,1^5) at 7 with N_7(D) empty: %d + %d + %d + %d + %d = %d' % (t.X23, t.MAX5, t.PURE7_153, t.REST, t.DREST, CASE_153_EMPTY))
    print('R6: the row (15,5,3): II <= %d + %d * %d = %d (as returned %d); the row %s, total %d (as returned %d); the five largest rows: %s' % (M1553, comb(5, 3), t.NUP[18], II1553, t.row((15, 5, 3))[1], row_r((15, 5, 3)), sum(row_r((15, 5, 3))), sum(t.row((15, 5, 3))), TOP5))
    print("given N22's Lemma N22 (|N'| <= %d): (O2): %d + %d = %d with the number as returned, %d + %d = %d with R2; outside the setting M: %d" % (NU22, t.CASE_NOT5_0, NU22, t.CASE_NOT5_0 + NU22, CASE_NOT5_0_R, NU22, CASE_NOT5_0_R + NU22, max(t.CASE_O3_153, t.CASE_NOT5_0 + NU22)))
    print('Theorem O23 with R2, R3, R4, R6: (O1) %d; (O2) %d; (O3) another structure of 7: %d; (O3) ((15,3,1^5); 0): %d' % (TOP5[0][0], CASE_NOT5_0_R + N22CR, CASE_O3_OTHER_R, t.CASE_O3_153))
    assert (OM18R, MAX7R, N23_NOT5_R, CASE_NOT5_0_R) == (49132, 49132, 199482, 904914) and (PURE7_19, D22_E5_R, CASE_O3_OTHER_R) == (3432, 5400, 934398)
    assert (PHI43, PL7_22R, TMAX_22R, N5_22R, N22CR) == (1458, 3466, 544, 8236, 19066) and CASE_NOT5_0_R + N22CR == 923980 and t.CASE_NOT5_0 + t.N22C == 928450
    assert (M1553, II1553, sum(row_r((15, 5, 3)))) == (436150, 441590, 753920) and TOP5[0] == (798668, (19, 3, 1)) and CASE_153_EMPTY == 933720
    assert t.CASE_NOT5_0 + NU22 == 913152 and CASE_NOT5_0_R + NU22 == 913120 and 936492 - 913152 == 23340
    assert 947098 - 904914 == 42184 and 936492 - 904914 == 31578 and 237866 - 237842 == 24
    print('the sums of the statements added after the report hold')
