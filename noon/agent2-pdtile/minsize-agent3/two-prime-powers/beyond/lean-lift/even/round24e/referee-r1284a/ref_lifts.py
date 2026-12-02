# Referee: |III°| of the lifts to twenty-four elements (Z = four equal elements) of the named pairs; lift_iii of ref_more
# after the repair of its integer types (the lift lines of more.out are void).  The lift of (a) is counted by ref_known
# (count24) as well: the two must agree.
from reflib import *
from ref_more import lift_iii

r81 = [0, 0, 0, 0, 18, 18, 9, 9, 2, 2, 1, 1]
Xg = [crt([a, c], [81, 5]) for a, c in zip(r81, [0, 0, 1, 1, 2, 2, 3, 4, 3, 4, 3, 4])]
Xa = [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252]
Ya = [0, 0, 0, 0, 165, 165, 330, 330]
Ya2 = [0, 0, 0, 0, 135, 135, 270, 270]
lift_iii('(a)', 405, Xa, Ya)
lift_iii('(a2)', 405, Xa, Ya2)
lift_iii('(g1)', 405, Xg, Ya)
lift_iii('(a3)', 405, Xg, Ya2)
lift_iii('(c)', 81, [0, 0, 3, 3, 3, 3, 6, 6, 27, 27, 54, 54], [1, 1, 1, 1, 10, 10, 19, 19])
lift_iii('(d)', 405, [0, 0, 27, 27, 81, 81, 84, 84, 249, 249, 378, 378], [0, 0, 0, 0, 245, 245, 325, 325])
Xe = [0, 0, 84, 84, 378, 378, 1701, 1701, 1869, 1869, 2457, 2457]
Ye = [0, 0, 0, 245, 1135, 1540, 2430, 2675]
lift_iii('(e)', 2835, Xe, Ye)
X2 = [0, 0, 204204, 204204, 918918, 918918, 4135131, 4135131, 4543539, 4543539, 5972967, 5972967]
Y2 = [0, 0, 0, 6197555, 4191265, 2309230, 5904900, 898535]
lift_iii('(lead)', 6891885, X2, Y2)
