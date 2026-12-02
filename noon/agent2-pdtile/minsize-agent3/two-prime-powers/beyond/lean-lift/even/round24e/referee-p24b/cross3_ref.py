# Referee, second look: the largest pairs of r11_ref.py recounted by the second road (floating-point values of the sums)
from cross_ref import second_road
from reflib2 import Big
from reflib import count_pairs
pairs = [
 ("Remark 11 (a), j_K <= j_X", 405, [1, 1, 2, 2, 45, 45, 198, 198, 234, 234, 243, 243, 261, 261, 342, 342], [224, 224, 284, 284, 299, 299]),
 ("Remark 11 (a), j_K > j_X", 405, [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18], [22, 22, 157, 157, 292, 292]),
 ("Remark 11 (b), j_K <= j_X", 2835, [500, 500, 870, 870, 937, 937, 1729, 1729, 1846, 1846, 2188, 2188, 2647, 2647], [325, 325, 745, 745, 745, 745, 1480, 1480]),
 ("Remark 11 (b), j_K <= j_X, on Z_405", 405, [1, 1, 2, 2, 18, 81, 135, 162, 180, 189, 198, 279, 297, 351], [6, 6, 126, 126, 336, 336, 336, 336]),
 ("Remark 10 (a)", 2835, [549, 549, 552, 552, 711, 711, 996, 996, 1218, 1218, 1860, 1860, 2100, 2100, 2724, 2724], [0, 0, 35, 35, 70, 70]),
 ("Remark 10 (b)", 2835, [291, 291, 381, 381, 894, 894, 1407, 1407, 1443, 1443, 1500, 1500, 2610, 2610], [0, 0, 0, 0, 35, 35, 70, 70]),
]
for name, n, A, Kk in pairs:
    C, K = Big(A, n), Big(Kk, n)
    t, ta, tb = count_pairs(C, K)
    t2 = second_road(A, Kk, n)
    assert t == t2, (name, t, t2)
    print(f"{name}: Z_{n}: {t} pairs (type A {ta}, type B {tb}); second road: {t2}; C {(C.j, C.split)} |O| {C.n_(C.O)} |N'| {C.n_(C.Np)}; K {(K.j, K.split)} |O| {K.n_(K.O)} |Z_>=| {K.n_(K.Zge)}")
print("no assertion failed")
