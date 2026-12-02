# Referee: the rest of II in the row (18,4,2) when the class of eighteen is (4,4,4,4,2) modulo 5 and the classes of four and of two
# lie in its class of two (by hand: a = 1026, b = 1024, |S'| = 4a + 6b = 10248); on Z_15, and with a level of 9 on Z_45.
from t1842 import check, crt
out, fails = [], []
r5 = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [4] * 4 + [4] * 2
r3 = [0] * 18 + [1] * 4 + [2] * 2
B = [crt([r3[i], r5[i]], [3, 5]) for i in range(24)]
check(B, 15, 'X (4,4,4,4,2) modulo 5, Y and Z in its class of two, Z_15', out, fails)
r9 = [0, 3, 6] * 6 + [1] * 4 + [2] * 2
B = [crt([r9[i], r5[i]], [9, 5]) for i in range(24)]
check(B, 45, 'the same with the class of eighteen (6,6,6) modulo 9, Z_45', out, fails)
r7 = [0] * 18 + [0] * 4 + [1] * 2
B = [crt([r3[i], r5[i], r7[i]], [3, 5, 7]) for i in range(24)]
check(B, 105, 'the same on Z_105 with the class of two apart modulo 7', out, fails)
print('failures:', len(fails))
