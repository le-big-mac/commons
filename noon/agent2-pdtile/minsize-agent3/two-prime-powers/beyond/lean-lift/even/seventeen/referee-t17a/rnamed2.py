# More built multisets, counted from the definition (rc.py) and put through check17.
from rnamed import show, place

r11 = place(17, [list(range(10, 17))] + [[j] for j in range(10)])
r13 = place(17, [[0, 1, 2, 3, 4]] + [[j] for j in range(5, 17)])
r17 = list(range(17))

# 1. the second value at 7: ((9,3,1^5); 0) with T_9 + b_0 = five classes of two modulo 5, the class of three and the
#    single elements of 7 in the class of b_0
r7 = place(17, [list(range(0, 9)), [9, 10, 11], [12], [13], [14], [15], [16]])
r5 = [0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * 8
show('((9,3,1^5); 0) at 7 with (2,2,2,2,2) at 5 on T_9 + b_0, on Z_35', [(5, r5), (7, r7)])

# 2. heavy at 7, T_7 + b_0 with (4,2,2,2,2) at 5, b_0 in a class of two: B has (7,4,2,2,2) at 5
r7c = place(17, [list(range(0, 11)), [11], [12], [13], [14], [15], [16]])
r5b = place(17, [[0, 1, 2, 3], [4, 11, 12, 13, 14, 15, 16], [5, 6], [7, 8], [9, 10]])
show('heavy at 7, (4,2,2,2,2) on T_7 + b_0 with b_0 in a class of two', [(5, r5b), (7, r7c)])

# 3. |N_7| = 932 together with a level of 5 below: B has (9,2,2,2,2) modulo 5 and, inside the class of nine,
#    (5,1,1,1,1) modulo 25; the pairs stay together modulo 25
second = {0: 0, 1: 0, 2: 0, 11: 0, 12: 0, 13: 1, 14: 2, 15: 3, 16: 4}
r25 = [None] * 17
for e, d in second.items():
    r25[e] = 0 + 5 * d
for cls, pair in ((1, (3, 4)), (2, (5, 6)), (3, (7, 8)), (4, (9, 10))):
    for e in pair:
        r25[e] = cls
show('|N_7| = 932 with (9,2,2,2,2) modulo 5 and (5,1,1,1,1) modulo 25 inside the class of nine, on Z_175', [(25, r25), (7, r7c)])
show('the same with the structures of 11, 13, 17', [(25, r25), (7, r7c), (11, r11), (13, r13), (17, r17)])
