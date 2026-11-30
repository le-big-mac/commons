"""Role O21, after the referee's report.  The numbers of the statements added after the report (the referee's E1 to
E4): |N(B)| <= 62702 (E1); the rows with it, and the row (15,3,3) with E4; (O3) with E2; Corollary P with E1 and E3.
tab21.py (the tables of the text as returned) is not changed."""
from math import comb
import tab21
REST = tab21.MAX11 + tab21.MAX13 + tab21.MAX17 + tab21.MAX19
E7_HEAVY = 2 * comb(15, 8)          # heavy at 7 and (heavy at 5 or the modulus prime to 5): N_7(B) = E_7(B)
N21D = max(tab21.MAX5 + max(E7_HEAVY, tab21.SEC7), tab21.SEC5 + tab21.MAX7) + REST          # E1
def pure7(s):
    """one full group of 7 with the sizes s: the number of signings with seven equal sums"""
    if len({r % 2 for r in s}) > 1: return 0
    tot = 0
    for t in range(-min(s), min(s) + 1, 2):
        w = 1
        for r in s: w *= comb(r, (r + t) // 2)
        tot += w
    return tot
# E2: B heavy at 5; N_7(B) by the structure of the first live level: exact where the level is one full group with a
# single element that holds all of B, the number of Lemma B21's table elsewhere
T7H = {k: (pure7(k[0]) if (k[1] == 0 and 1 in k[0]) else v) for k, v in tab21.T7_21.items()}
THIRD7H = max(v for k, v in T7H.items() if k not in (tab21.HEAVY7, tab21.S133))
CASE_O3_OTHER_D = tab21.X21 + tab21.MAX5 + THIRD7H + REST + tab21.D20_E5
M1533 = sum(comb(15, (15 + t) // 2) * comb(3, (3 + t) // 2) ** 2 for t in (-3, -1, 1, 3))
def row_d(split, N=None):
    """the row with |N(B)| <= 62702 (E1) and, for (15,3,3), II <= M + 3 * 544 (E4)"""
    N0, II, III = tab21.row(split)
    if tuple(split) == (15, 3, 3): II = M1533 + 3 * tab21.NUP[18]
    return (N21D if N is None else N, II, III)
ROWS = [s for s in tab21.SPLITS if s != (19, 1, 1)]
TOP_ROW = max((sum(row_d(s)), s) for s in ROWS)
# Corollary P with E1 and E3
P3 = N21D
N_NO5_H7 = E7_HEAVY + REST; N_NO5_NOT7 = tab21.SEC7 + REST
P5_H7 = tab21.X21 + N_NO5_H7 + 26; P5_NOT7 = tab21.X21 + N_NO5_NOT7 + 128
P5_ROWS = max(sum(row_d(s, N_NO5_H7)) for s in ROWS)
P5 = max(P5_H7, P5_NOT7, P5_ROWS)
P7_ROWS = max(sum(row_d(s, tab21.MAX5 + REST)) for s in ROWS)
if __name__ == '__main__':
    print('E1: |N(B)| <= max(%d + max(%d, %d), %d + %d) + %d = %d' % (tab21.MAX5, E7_HEAVY, tab21.SEC7, tab21.SEC5, tab21.MAX7, REST, N21D))
    print('E2: heavy at 5, the first live level of 7 one full group with a single element holding all of B: the five largest exact numbers:', sorted(((v, k) for k, v in T7H.items() if k[1] == 0 and 1 in k[0]), reverse=True)[:5])
    print('E2: heavy at 5, the largest number at 7 outside ((15,1^6); 0) and ((13,3,1^5); 0):', THIRD7H, [k for k, v in T7H.items() if v == THIRD7H and k not in (tab21.HEAVY7, tab21.S133)], '; the largest that is not exact:', max(v for k, v in T7H.items() if not (k[1] == 0 and 1 in k[0])))
    print('E2: (O3), another structure of 7: %d + %d + %d + %d + %d = %d' % (tab21.X21, tab21.MAX5, THIRD7H, REST, tab21.D20_E5, CASE_O3_OTHER_D))
    print('E4: the row (15,3,3): II <= %d + 3 * %d = %d; the row with E1: %s, total %d' % (M1533, tab21.NUP[18], M1533 + 3 * tab21.NUP[18], row_d((15, 3, 3)), sum(row_d((15, 3, 3)))))
    print('the five largest rows with E1 and E4:', sorted(((sum(row_d(s)), s) for s in ROWS), reverse=True)[:5])
    print('every row but (15,3,3) falls by', tab21.N21 - N21D, '; rows:', len(ROWS))
    print('Theorem O with E1, E2, E4: (O1) %d; (O2) %d; (O3) another structure of 7: %d; (O3) ((13,3,1^5); 0): %d' % (TOP_ROW[0], tab21.CASE_NOT5, CASE_O3_OTHER_D, tab21.CASE_5_133))
    print('Corollary P with E1 and E3: prime to 3: %d; prime to 5: heavy at 7 %d + %d + 26 = %d, not heavy at 7 %d + %d + 128 = %d, other first splits %d: %d; prime to 7: other first splits %d (the two cases of (19,1,1) as before: 226756, 234708)' % (P3, tab21.X21, N_NO5_H7, P5_H7, tab21.X21, N_NO5_NOT7, P5_NOT7, P5_ROWS, P5, P7_ROWS))
    assert N21D == 62702 and CASE_O3_OTHER_D == 244880 and sum(row_d((15, 3, 3))) == 208790 and TOP_ROW == (210194, (17, 3, 1)) and P5 == 198864 and THIRD7H == 9240
