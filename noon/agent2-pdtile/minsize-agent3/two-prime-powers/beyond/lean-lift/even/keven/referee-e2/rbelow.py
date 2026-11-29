# Referee: the decoration of 2.10 (a pair at 1 with 3 times the third text's record), 26 elements on Z_382725, exact.
from fractions import Fraction as F
from rkm import analyse_m
res = [5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550]
a = analyse_m([(1, 2)] + [(3*b, 2) for b in res], 382725)
print("K_same =", a["Ksame"], float(a["Ksame"]), " (1 + record)/2 = 18265089/16777216 =", float(F(18265089, 16777216)), " K_same - that =", a["Ksame"] - F(18265089, 16777216))
print("K_same(D mod M) =", a["KM"], " E N1 =", a["EN1"], " E N2 =", a["EN2"], " K_other =", a["Kother"])
