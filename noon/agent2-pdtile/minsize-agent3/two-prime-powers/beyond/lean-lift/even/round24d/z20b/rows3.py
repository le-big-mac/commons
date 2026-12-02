"""Z20b: the two tables of Statements 9 and 10, formed from the numbers of the statements (E and III: Z20's Theorem 7, with
4*2208 for (16,2,2) by Statement 8; the kind E: Statement 7; the new kind: Statement 6).  Prints the tables as Markdown
and ASSERTS the largest numbers (31778, 31792), E against the binomial sums, and the sentences 'above ... only for ...'."""
from math import comb
ROWS = [(16, 2, 2), (8, 6, 6), (12, 4, 4), (10, 6, 4), (12, 6, 2), (8, 8, 4), (14, 4, 2), (10, 8, 2)]
III = {(16, 2, 2): (4 * 2208, "4·2208: Z20's Lemma 2; Statement 8"), (8, 6, 6): (4544, "Z20's Theorem 7 (R866's Lemma III866)"),
       (12, 4, 4): (5256, "Z20's Theorem 7 (Lemma 2; R1244: 36·146)"), (10, 6, 4): (4968, "Z20's Theorem 7 (its Lemma C)"),
       (12, 6, 2): (7408, "Z20's Theorem 7 (T20's column)"), (8, 8, 4): (4512, "Z20's Theorem 7 (T20's column, Lemma P88′)"),
       (14, 4, 2): (6960, "Z20's Theorem 7 (Lemma 2; W18's Lemma 3: 12·580)"), (10, 8, 2): (7008, "Z20's Theorem 7 (T20's column)")}
YE10 = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 0, (10, 6, 4): 8, (8, 8, 4): 0, (8, 6, 6): 2}   # after the reports: Statement 7 (b')
YE9 = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 0, (10, 6, 4): 8, (8, 8, 4): 0, (8, 6, 6): 2}
YN = {(16, 2, 2): 48, (14, 4, 2): 32, (12, 6, 2): 48, (12, 4, 4): 32, (10, 8, 2): 0, (10, 6, 4): 0, (8, 8, 4): 0, (8, 6, 6): 0}
def E(k):
    return sum(comb(k[0], (k[0] + u) // 2) * comb(k[1], (k[1] + u) // 2) * comb(k[2], (k[2] + u) // 2) for u in range(-20, 21, 2) if u != 0 and all(abs(u) <= x for x in k))
assert [E(k) for k in ROWS] == [22880, 27232, 26334, 26640, 23760, 26656, 24024, 23520]
print('TABLE_Z2')
print('| 3-split | E | III (a bound for \\|Z_III(C)\\|) | from | \\|Y_E(C)\\| at most | E + III + Y_E |')
print('|---|---|---|---|---|---|')
t9 = {}
for k in sorted(ROWS, key=lambda k: -(E(k) + III[k][0] + YE9[k])):
    t9[k] = E(k) + III[k][0] + YE9[k]
    print('| (%d,%d,%d) | %d | %d | %s | %d | %s |' % (k + (E(k), III[k][0], III[k][1], YE9[k], ('**%d**' % t9[k]) if t9[k] == max(E(q) + III[q][0] + YE9[q] for q in ROWS) else str(t9[k]))))
print('TABLE_Z3')
print('| 3-split | E | III | \\|Y_E(C)\\| at most | \\|Y_new(C)\\| at most | E + III + Y_E + Y_new | without Y_new |')
print('|---|---|---|---|---|---|---|')
t10 = {}
for k in sorted(ROWS, key=lambda k: -(E(k) + III[k][0] + YE10[k] + YN[k])):
    t10[k] = E(k) + III[k][0] + YE10[k] + YN[k]
    print('| (%d,%d,%d) | %d | %d | %d | %d | %s | %d |' % (k + (E(k), III[k][0], YE10[k], YN[k], ('**%d**' % t10[k]) if t10[k] == max(E(q) + III[q][0] + YE10[q] + YN[q] for q in ROWS) else str(t10[k]), t10[k] - YN[k])))
print('END')
assert max(t9.values()) == 31778 == t9[(8, 6, 6)] and sorted(t9.values())[-2] == 31744 == t9[(16, 2, 2)]
assert all(E(k) + III[k][0] <= 31776 for k in ROWS)
assert max(t10.values()) == 31792 == t10[(16, 2, 2)] and sorted(t10.values())[-2] == 31778 == t10[(8, 6, 6)] and sorted(t10.values())[-3] == 31670
assert (t10[(10, 8, 2)], t10[(10, 6, 4)], t10[(8, 8, 4)]) == (30528, 31616, 31168)
# what the two asked numbers rest on: without Statement 2 (64 for 32 in the row (16,2,2)); with T18's 4896 for T20's 4512 in the row (8,8,4)
print('the row (16,2,2) with the enumeration\'s 64 for the 32 of Statement 7 (a): Z2', 22880 + 8832 + 64, '; Z3', 22880 + 8832 + 64 + 48)
print('the row (8,8,4) with 4896 for 4512: Z2', 26656 + 4896 + YE9[(8, 8, 4)], '; Z3', 26656 + 4896 + YE10[(8, 8, 4)])
print('Z1 against the map\'s numbers: 32428 - 32328 =', 32428 - 32328, '; 32346 - 32328 =', 32346 - 32328, '; 22880 + 518 + 8904 =', 22880 + 518 + 8904)
assert t10[(16, 2, 2)] - YN[(16, 2, 2)] == 31744
assert 22880 + 544 + 4 * 2226 == 32328 and 22880 + 544 + 4 * 2208 == 32256
# with T20's column 5568 for Lemma C's 4968 the row (10,6,4) would be above both asked numbers:
print('the row (10,6,4) with 5568 for 4968: Z2', E((10, 6, 4)) + 5568 + YE9[(10, 6, 4)], '; Z3', E((10, 6, 4)) + 5568 + YE10[(10, 6, 4)], '(asked: 31892, 32178)')
print('all assertions hold: 31778 (Z2), 31792 (Z3), 32328 (Z1)')
