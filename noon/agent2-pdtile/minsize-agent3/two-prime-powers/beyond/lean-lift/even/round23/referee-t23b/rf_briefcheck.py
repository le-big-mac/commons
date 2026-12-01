# the brief's multiset: the conditions (i) to (x) read by rf_search.conditions, and the numbers a, b, h
from rf_tests import BRIEF, M
from rf_search import conditions, single_structure, one_class_structure
from math import comb
for n in (111546435, 4849845):
    B = [b % n for b in BRIEF]
    S3, _ = single_structure(B, n, 3); S5, _ = single_structure(B, n, 5); S7, _ = single_structure(B, n, 7)
    T11 = one_class_structure(B, n, 11, 13); T13 = one_class_structure(B, n, 13, 11)
    T17 = one_class_structure(B, n, 17, 7); T19 = one_class_structure(B, n, 19, 5)
    y = (T11 - S3 - S5 - S7).pop()
    a = len(T13 & S7); b = int(y in T13); h = len(T19 & (S7 | {y})); s3 = S3 <= T19
    print('n = %d: reader: %s; a = %d, b = %d, h = %d, S_3 in T_19: %s; elements of S_3 in T_19: %d; formula %d'
          % (n, conditions(B, n), a, b, h, s3, len(S3 & T19), 947100 - 4 * b - 2 * comb(a + b, 3) - 2 * comb(a + b, 2) - 2 * comb(h, 2) - 2 * s3))
# arithmetic of the part
assert 2 * comb(21, 11) == 705432 and 2 * comb(19, 10) == 184756 and 2 * comb(17, 9) == 48620
assert 2 * comb(11, 7) + 6 * comb(11, 6) == 3432 and 705432 + 184756 + 48620 == 938808 and 938808 + 3432 == 942240
assert 2 * comb(13, 7) == 3432 and 2 * comb(7, 5) + 6 * comb(7, 4) == 252 and 2 * comb(5, 4) + 6 * comb(5, 3) == 70 and 2 * 1 + 6 * 3 == 20
assert 3432 + 252 + 70 + 20 == 3774 and 2 * comb(11, 6) == 924 and 924 + 70 == 994 and 2 * comb(7, 4) == 70 and 2 * comb(5, 3) == 20
assert 942240 + 3774 + 994 + 76 + 20 + 2 == 947106 and 3774 + 994 - 4 == 4764 and 942240 + 4764 + 76 + 20 == 947100
assert 938808 + 3774 + (1020 + 2) + 76 + 20 + 2 == 943702
assert 942240 + 2 + (994 + 2) + 76 + 20 + 2 == 943336 and 942240 + 3684 + (994 + 2) + 76 + 20 + 2 == 947018
assert 942240 + 3774 + (944 + 2) + 76 + 20 == 947056
assert 705432 + 184756 + 48620 + 3432 + 3432 + 252 + 70 + 20 + (924 - 4) + 70 + 70 + 6 + 20 == 947100
assert 947100 * 2097152 == 236775 * 8388608 and 3 * 5 * 7 * 11 * 13 * 17 * 19 == 4849845 and 4849845 * 23 == 111546435
assert 942240 + 3774 + 994 + 76 - 4 == 947080 and 942240 + 3774 + 994 + 20 - 4 == 947024 and 942240 + 3774 + 76 + 20 == 946110 and 942240 + 994 + 76 + 20 == 943330
assert 2 + 996 + 2 == 1000 and 3684 + 996 + 2 == 4682 and 3774 + 946 == 4720
assert 906814 + 40286 == 947100 and 906814 + 40284 == 947098 and 942240 - 906814 == 35426
# (D) by modulus is below Proposition 3's formula for every Pi and with or without 23
for bits in range(16):
    Pi = [q for j, q in enumerate((11, 13, 17, 19)) if (bits >> j) & 1]
    for w in (0, 1):
        f = 942240 + 3774 * (11 in Pi) + 994 * (13 in Pi) + 76 * (17 in Pi) + 20 * (19 in Pi) - 4 * (11 in Pi and 13 in Pi) + 2 * ((11 not in Pi) and w)
        d = 938808 + 3774 * (11 in Pi) + (1020 + 2 * (11 in Pi)) * (13 in Pi) + 76 * (17 in Pi) + 20 * (19 in Pi) + 2 * w
        assert d < f, (Pi, w, d, f)
print('the arithmetic of the part: all assertions hold; (D) by modulus is below the formula of Proposition 3 for all 32 cases')
