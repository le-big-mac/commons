r"""R1464, after the referees' reports: the hand counts of the statements added (the form of hc24.py; every number that
the added clauses state is ASSERTED here, none is only printed).
usage: hc24b.py"""
T14II = {(12, 1, 1): 330, (11, 2, 1): 0, (10, 3, 1): 276, (10, 2, 2): 436, (9, 4, 1): 254, (9, 3, 2): 176, (8, 5, 1): 260, (8, 4, 2): 460,
         (8, 3, 3): 276, (7, 6, 1): 280, (7, 5, 2): 104, (7, 4, 3): 312, (6, 6, 2): 450, (6, 5, 3): 260, (6, 4, 4): 494, (5, 5, 4): 338}
SUM0 = {12: 1848, 11: 0, 10: 1512, 9: 252, 8: 1400, 7: 280, 6: 1400, 5: 260}
rows = {sp: SUM0[sp[0]] + c for sp, c in T14II.items()}
top2 = sorted(rows.items(), key=lambda t: -t[1])[:3]
assert max(rows.values()) == 2178 == rows[(12, 1, 1)] and top2[1] == ((10, 2, 2), 1948) and top2[2] == ((6, 4, 4), 1894)
print('Fact II14 row by row (r1464a\'s O6): |II(X)| <= %d for three classes (the row (12,1,1): 1848 + 330); the next rows: %s' % (2178, top2[1:]))
# Lemma P+ : O1 to O5
assert 2 * (252 + 2) + 8 * 38 + 2 * 2 == 816 and 20 * 428 + 4 * 824 == 11856          # O1: R1064's Lemma A+ for (X_10, Y)
assert 20 * 450 + 2 * 1248 == 11496                                                    # O2: T18's Lemma 666
assert max(140, 208, 8 * 8 + 2 * 70, 8 * 10 + 2 * 40) == 208 and 8 * 8 + 2 * 70 == 204 and 8 * 10 + 2 * 40 == 160 and 20 * 460 + 12 * 208 == 11696      # O3
assert 20 * 494 + 36 * 56 == 11896 and 20 * 494 + 36 * 40 == 11320                     # O4: T16's Statement 66+
E644 = 2 * (15 * 4 * 4 + 6 * 1 * 1); assert E644 == 492 and 20 * 492 + 36 * 56 == 11856  # O5
others = [11600, 11844, 11856, 11840, 11784, 11656, 11368]
assert max(others) == 11856 and 6 * 11856 == 71136
print('Lemma P+ (r1464a\'s O1 to O5): (10,2,2) 20 * 428 + 4 * 824 = 11856 (816 in its sub-case (a)); (6,6,2) 20 * 450 + 2 * 1248 = 11496; (8,4,2) 20 * 460 + 12 * 208 = 11696 (204 and 160 in the split of sub-case (iii)); (6,4,4) with 492 for 494: 11856; 6 * 11856 = 71136 (all asserted)')
# Remark S+ : r1464b's change 7
pure = {(4, 4, 4, 4, 2): (8192, 512, 32), (6, 4, 4, 2, 2): (8352, 480, 32), (6, 6, 2, 2, 2): (7830, 450, 32), (8, 4, 2, 2, 2): (7840, 448, 32), (10, 2, 2, 2, 2): (7332, 420, 64)}
wl = {s: a + 21 * x for s, (a, c, x) in pure.items()}; assert max(wl.values()) == 9024
w1 = max(21 * 428, 21 * 288, max(wl.values())); assert w1 == 9024 and 21 * 428 == 8988
E = 384384; goal = 501954
assert w1 + 2178 == 11202 and E + 71376 + 11202 + 30928 == 497890 and goal - 497890 == 4064
wb = {s: a - c + 20 * x for s, (a, c, x) in pure.items()}
assert [wb[s] for s in pure] == [8320, 8512, 8020, 8032, 8192]
s2 = max(20 * 456, 20 * 288, max(wb.values())); assert s2 == 9120 and E + 71376 + 9120 + 30928 == 495808 and goal - 495808 == 6146
assert 8704 - 544 == 8160 == 544 * 15
assert E + 71136 + 11754 + 30928 == 498202 and goal - 498202 == 3752
print('Remark S+ (r1464b\'s change 7): (i) given T18\'s Remark N18\': W+(A) <= %d, |S\'| <= 11202, the row <= 497890 (4064 below 501954); (ii) if N\'(Y u Z) is empty: |S\'| <= %d (the five lists: %s), the row <= 495808 (6146 below); with |III°| <= 71136 (Lemma P+ (O5)): 498202 (3752 below) (all asserted)' % (w1, s2, [wb[s] for s in pure]))
