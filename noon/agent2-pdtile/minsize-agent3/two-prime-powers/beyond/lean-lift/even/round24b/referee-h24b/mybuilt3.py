# Referee h24b: ((6,4,4,4,4); 2) on Z_25 alone (a modulus prime to 7 and 11): exactly 15384.
import mycount as mc
import mylib2 as ml
B = [0] * 6 + [5] * 4 + [10] * 4 + [15] * 4 + [20] * 4 + [1, 1]
o = ml.analyse(B, 25)
print("Z_25 | case %s | S = %s | |A| = %d | |N'| = %d | B = %s" % (o["case"], o["S"], o["A"], o["N"], B))
assert o["N"] == 15384 and o["A"] == 0
B = [0] * 6 + [5] * 4 + [10] * 4 + [15] * 4 + [20] * 4 + [1, 6]
o = ml.analyse(B, 25)
print("Z_25, the two others NOT congruent modulo 25 | case %s | S = %s | |A| = %d | |N'| = %d | B = %s" % (o["case"], o.get("S"), o["A"], o["N"], B))
print("done")
