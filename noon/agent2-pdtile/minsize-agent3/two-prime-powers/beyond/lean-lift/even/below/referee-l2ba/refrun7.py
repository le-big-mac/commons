# refrun7.py -- the pairs of odd classes (y, z) of a row that is not heavy whose constant for III is above 0.69,
# and above the plan's formula value with Ubar = 1/4 (0.683125); 'L' = a class above 200 (W = 3/4, V = 11/20).
from fractions import Fraction as Fr
from reflib import Num, up6
T = Num(210)
M = T.M
def wv(r):
    return (T.W, T.V) if r == 'L' else (Fr(T.b[r], M[r]), Fr(T.os[r], M[r]))
cands = list(range(3, 200, 2)) + ['L']
out = []; n68 = 0; n = 0
for y in cands:
    for z in cands:
        if y != 'L' and (z == 'L' or z > y or y + z < 201):
            continue
        n += 1
        (wy, vy), (wz, vz) = wv(y), wv(z)
        k = wy * wz - (wy - vy) * (wz - vz) / 2 + Fr(1, 4) * wy * wz
        if k > Fr(683125, 10**6):
            n68 += 1
        if k > Fr(69, 100):
            out.append((up6(k), y, z))
print('pairs', n, '; above 0.683125:', n68, '; above 0.69:', sorted(out, reverse=True))
