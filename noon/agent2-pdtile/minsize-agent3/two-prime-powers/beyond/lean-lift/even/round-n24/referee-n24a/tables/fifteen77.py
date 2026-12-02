# Referee n24a, copy T: fifteen elements on Z_77 with (9,1^6) modulo 7 and (5,1^10) modulo 11:
# the signings bad at some 7^b 11^a (here 1, 7, 11, 77), counted from the definition, exactly.
# bad at a prime p: the p sums over the classes modulo p are equal; bad at 77: the 7 x 11 table f(i, j) of
# signed counts has f(i, j) - f(i, 0) - f(0, j) + f(0, 0) = 0 for all i, j (the sum at a primitive 77th root
# vanishes exactly if f is a sum of a function of i and a function of j).
from itertools import product
r7 = [0] * 9 + [1, 2, 3, 4, 5, 6]
r11 = [0] * 5 + list(range(1, 11))
B = [next(x for x in range(77) if x % 7 == a and x % 11 == b) for a, b in zip(r7, r11)]
assert sorted(sorted(r7).count(c) for c in set(r7)) == [1] * 6 + [9] and len(B) == 15
bad = {1: 0, 7: 0, 11: 0, 77: 0}
anyb = 0
for eps in product((1, -1), repeat=15):
    s7 = [0] * 7; s11 = [0] * 11; f = [[0] * 11 for _ in range(7)]
    for e, a, b in zip(eps, r7, r11):
        s7[a] += e; s11[b] += e; f[a][b] += e
    b1 = sum(eps) == 0
    b7 = len(set(s7)) == 1
    b11 = len(set(s11)) == 1
    b77 = all(f[i][j] - f[i][0] - f[0][j] + f[0][0] == 0 for i in range(7) for j in range(11))
    bad[1] += b1; bad[7] += b7; bad[11] += b11; bad[77] += b77
    anyb += (b1 or b7 or b11 or b77)
print("B =", sorted(B), "on Z_77")
print("signings bad at 1, 7, 11, 77:", bad, "; bad at some 7^b 11^a:", anyb)
assert anyb > 252
print("asserted: more than 252")
