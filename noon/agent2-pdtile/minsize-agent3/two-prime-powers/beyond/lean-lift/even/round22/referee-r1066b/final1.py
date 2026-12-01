# Referee: named multisets counted whole; FF from the definition; the levels of Remark B.
import sys, time
import numpy as np
from rowlib import *
def crt(mods, res):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        mm = n // q
        x = (x + r * mm * pow(mm, -1, q)) % n
    return x
def show(name, B, n):
    t = time.time()
    o = pieces(B, n)
    print("%s on Z_%d: bad %d = F0 %d + E %d + S' %d + III° %d + N' %d (sum %d); S_X %d, S_Y %d, S_Z %d, D %d; n_XY %d, n_XZ %d, n_YZ %d; large: %s, %s; level of 5: %s; overlaps %s; FF %s  (%.0f s)" % (
        name, n, o['bad'], o['F0'], o['E'], o['Sp'], o['IIIo'], o['Np'], o['F0'] + o['E'] + o['Sp'] + o['IIIo'] + o['Np'], o['SX'], o['SY'], o['SZ'], o['D'],
        o['nXY'], o['nXZ'], o['nYZ'], o['lXY'], o['lXZ'], o['five'], o['overlaps'], o.get('FF'), time.time() - t), flush=True)
    return o
# 1. the planner's multiset
pl = [543, 1140, 1577, 3836, 5029, 5447, 5677, 5784, 5913, 7540, 7836]
show("the planner's eleven pairs", [b for b in pl for _ in range(2)], 8505)
# 2. Remark B
pos = [33129, 106602, 165678, 226776, 291305, 308225, 312910, 398770, 410515, 423425, 463704]
B0 = [b for b in pos for _ in range(2)]; n = 467775
o = show("Remark B's eleven pairs", B0, n)
j0, cls = split3(B0, n)
def splitlevel(A):
    j = 1
    while n % 3 ** j == 0:
        c = {}
        for b in A: c[b % 3 ** j] = c.get(b % 3 ** j, 0) + 1
        if len(c) > 1: return j, tuple(sorted(c.values(), reverse=True)), c
        j += 1
    return None, None, None
X, Y, Z = [[B0[i] for i in c] for c in cls]
jx, sx, cx = splitlevel(X)
six = [b for b in X if cx[b % 3 ** jx] == 6]
print("Remark B: j_0 = %d; X splits %s at level %d; its class of six splits %s at level %d; Y splits %s at level %d; Z splits %s at level %d" % (
    j0, sx, jx, splitlevel(six)[1], splitlevel(six)[0], splitlevel(Y)[1], splitlevel(Y)[0], splitlevel(Z)[1], splitlevel(Z)[0]))
# FF of Remark B from the definition: signings with five equal class sums +-2 of (eps|X, -eps|Y) and of (eps|X, -eps|Z)
m = 22
cl5 = sorted(set(b % 5 for b in B0))
okY = {u: np.ones(1 << m, dtype=bool) for u in (2, -2)}; okZ = {u: np.ones(1 << m, dtype=bool) for u in (2, -2)}
for c in cl5:
    sX = class_sums(m, [i for i in cls[0] if B0[i] % 5 == c]).astype(np.int16)
    sY = class_sums(m, [i for i in cls[1] if B0[i] % 5 == c]) if any(B0[i] % 5 == c for i in cls[1]) else np.zeros(1 << m, dtype=np.int8)
    sZ = class_sums(m, [i for i in cls[2] if B0[i] % 5 == c]) if any(B0[i] % 5 == c for i in cls[2]) else np.zeros(1 << m, dtype=np.int8)
    for u in (2, -2):
        okY[u] &= (sX - sY == u); okZ[u] &= (sX - sZ == u)
ffdef = int(((okY[2] | okY[-2]) & (okZ[2] | okZ[-2])).sum())
print("FF of Remark B's multiset counted from the definition over all 4194304 signings: %d (by the product formula: %d)" % (ffdef, o['FF']))
assert ffdef == o['FF'] == 1800
# 3. my multiset with S' = 1250 and no large union, lifted to Z_467775 with Remark B's residues modulo 243
R243 = [b % 243 for b in B0]
order = cls[0] + cls[1] + cls[2]          # ten of X, six of Y, six of Z
r25 = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21] + [0] * 12
for name, r7, r11 in (("two odd groups at 25, Z congruent to Y; 7 and 11 trivial", [0] * 22, [0] * 22),):
    Bl = [crt([243, 25, 7, 11], [R243[order[t]], r25[t], r7[t], r11[t]]) for t in range(22)]
    show("referee's: " + name, Bl, n)
# 4. multisets built to have S_Y u D not empty: one full group (6,4,4,4,4) at 5 with k_X = (2,2,2,2,2), k_Y = (2,2,2,0,0), k_Z = (2,0,0,2,2)
#    (X u Y, X u Z large, Y u Z = (4,2,2,2,2)); then with (4,4,4,4,2,2,2) at 7
r25b = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0, 0, 1, 1, 2, 2] + [0, 0, 3, 3, 4, 4]
for name, r25x, r7, r11 in (("one full group (6,4,4,4,4), Y u Z = (4,2,2,2,2); 7 and 11 trivial", r25b, [0] * 22, [0] * 22),
                            ("the same with 7 = classes of X (0,0,1,1,2,2,3,3,4,4), Y (5,5,6,6,0,1), Z (2,3,4,4,5,6)", r25b, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 0, 1, 2, 3, 4, 4, 5, 6], [0] * 22),
                            ("k_X = (0,0,2,4,4), k_Y = (2,2,2,0,0), k_Z = (4,2,0,0,0): X u Z not large", [2, 2, 3, 3, 3, 3, 4, 4, 4, 4] + [0, 0, 1, 1, 2, 2] + [0, 0, 0, 0, 1, 1], [0] * 22, [0] * 22)):
    Bl = [crt([243, 25, 7, 11], [R243[order[t]], r25x[t], r7[t], r11[t]]) for t in range(22)]
    show("referee's: " + name, Bl, n)
