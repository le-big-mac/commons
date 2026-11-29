"""U_2 with the weight of the pattern 15 lowered from 2053/524288 to 1/256 by Proposition 4 (one cell: 1281/524288; two cells: 1/256 by case N)."""
from fractions import Fraction as Fr
U2 = Fr(23789661603374729212873888111098347955200631, 1088903574147003083082798743781658276659200000)
U1 = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
print("U_2 =", float(U2), "  U_2 - 5/524288 =", float(U2 - Fr(5, 524288)), "  U_2 - U_1* =", float(U2 - U1))
print("weights of 15: k = 1 (Prop. 4):", float(Fr(1281, 524288)), " k = 2, case N:", float(Fr(1, 256)), " k = 2, case C:", float(Fr(3073, 1048576)), " k = 3, case N:", float(Fr(1, 512)))
print("if case N with two cells were at most 3073/1048576 for powers of 5 (NOT PROVED): weight of 15 =", float(Fr(3073, 1048576)), ", sum", float(U2 - Fr(2053, 524288) + Fr(3073, 1048576)))
print("1 + (4/3)(1/8 + U_1*) =", float(1 + Fr(4, 3) * (Fr(1, 8) + U1)))
