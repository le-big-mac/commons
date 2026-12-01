# Fact W8: built multisets for the numbers of (5,3) and (3,3,2)
from rf_lib import *
import t_cases as T
def show(label, n, Y):
    iy = info_class(Y, n); T.check_eight(n, Y, iy)
    print("%s: Z_%d %s: 3-split %s, j_Y %s, |W(Y)| = %d at v %s, |O(Y)| = %d" % (label, n, Y, iy['split'], iy['j'], int(iy['W'].sum()), sorted(iy['Wv']), int(iy['O'].sum())))
Y53 = [crt([(r, 9), (0, 5)]) for r in (0, 0, 0, 3, 6)] + [crt([(r, 9), (1, 5)]) for r in (1, 4, 7)]
show("(5,3)", 45, Y53)
Y332 = [crt([(r, 9), (0, 5)]) for r in (0, 3, 6)] + [crt([(r, 9), (1, 5)]) for r in (1, 4, 7)] + [crt([(2, 9), (0, 5)])] * 2
show("(3,3,2)", 45, Y332)
print("failures:", len(T.fails))
