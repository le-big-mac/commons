# Referee's count, with f8_t.py's exact counter, of two further multisets with first split (8,8,4):
# (1) the multiset of the other text on this row (r884, as returned) for which it reports 33456 outside "sum 0";
# (2) a multiset built by hand so that N_5(X + X') is empty and case 2 of Lemma S884 (1) is not empty
#     (X + X' one full group (10,1^6) at 7 and (12,1,1,1,1) at 5; see the report).
import f8_t

r884 = (4725, [135, 135, 650, 650, 1351, 1351, 1627, 1627, 1678, 1678, 1729, 1729, 2655, 2655, 3350, 3350, 3690, 3690, 4320, 4320])
rec, viol = f8_t.analyse(r884[1], r884[0])
print("r884's multiset on Z_4725 (its text: 33456 = 26656 + 4512 + 448 + 1840; 218212 in all):", rec, "violations:", viol)

t32 = (105, [0, 8, 21, 24, 38, 41, 42, 49, 54, 54, 55, 60, 67, 70, 70, 77, 79, 91, 99, 100])
rec, viol = f8_t.analyse(t32[1], t32[0])
print("the text's multiset with |S'| = 32 and N_5(A) empty (t_884b-all-7.out):", rec, "violations:", viol)

# (residue mod 3, mod 5, mod 7)
X = [(0, s, 0) for s in range(1, 5)] + [(0, 0, r) for r in range(1, 5)]
XP = [(1, 0, 5), (1, 0, 6)] + [(1, 0, 0)] * 6
for label, Z in [("Z = the two other single elements of 7 and a pair elsewhere", [(2, 0, 5), (2, 0, 6), (2, 1, 3), (2, 1, 3)]),
                 ("Z = the two other single elements of 7 and two of the core", [(2, 0, 5), (2, 0, 6), (2, 0, 0), (2, 0, 0)])]:
    B = [f8_t.crt(list(t), [3, 5, 7]) for t in X + XP + Z]
    rec, viol = f8_t.analyse(B, 105)
    print("hand-built, N_5(A) empty,", label, ":", rec, "violations:", viol)
