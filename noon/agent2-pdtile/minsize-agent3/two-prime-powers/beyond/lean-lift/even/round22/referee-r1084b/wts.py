# For named multisets of the row: the sets S_X, S_Y, S_ZD beside the numbers that the PROOFS of Lemma S1084 and
# Lemma S1084+ bound (the weights over N' of the unions X u Z and Y u Z), and N'(B).  From the definitions (rf_lib).
import numpy as np
from math import comb
import rf_lib as L

def show(name, n, B):
    B = sorted(B)
    P = L.pieces22(B, n)
    assert P['sizes'] == (10, 8, 4)
    X, Y, Z = P['X'], P['Y'], P['Z']
    N14 = L.nprime([B[i] for i in X + Z], n)
    N12 = L.nprime([B[i] for i in Y + Z], n)
    rows14 = L.signs(14)[N14]
    rows12 = L.signs(12)[N12]
    Wt = sum(comb(8, (8 - int(r[10:].sum())) // 2) for r in rows14)
    WY = sum(comb(10, (10 - int(r[8:].sum())) // 2) for r in rows12)
    pb = sum(int((rows12[:, 8:] == r[10:][None, :]).all(axis=1).sum()) for r in rows14) if len(rows12) else 0
    cl5 = {}
    for nm, C in (('X', X), ('Y', Y), ('Z', Z)):
        for i in C:
            cl5.setdefault(B[i] % 5, {'X': 0, 'Y': 0, 'Z': 0})[nm] += 1
    print(f'{name}: Z_{n} {B}')
    print(f'   classes modulo 5 as (x, y, z): {[tuple(v.values()) for k, v in sorted(cl5.items())]}')
    print(f'   |S_X| = {int(P["SX"].sum())} against the weight of N\'(X u Z) = {Wt} (|N\'(X u Z)| = {len(rows14)}; bound 1848); '
          f'|S_Y| = {int(P["SY"].sum())} against the weight of N\'(Y u Z) = {WY} (|N\'(Y u Z)| = {len(rows12)}; bound 1680); '
          f'|S_ZD| = {int(P["SZD"].sum())} against {pb} matching pairs (bound 136); |N\'(B)| = {int(P["Np"].sum())}; '
          f'the three weights and N\' together: {Wt + WY + pb + int(P["Np"].sum())}; |S\' u N\'| = {int((P["Sp"] | P["Np"]).sum())}', flush=True)

def el15(c3, c5):
    return (10 * c3 + 6 * c5) % 15

def el105(c3, c5, c7):
    for x in range(105):
        if x % 3 == c3 and x % 5 == c5 and x % 7 == c7:
            return x

show('planner modulo 105', 105, [12, 12, 13, 13, 15, 15, 16, 16, 18, 18, 20, 20, 21, 21, 44, 44, 45, 45, 64, 64, 82, 82])
# Z_15: X = (2,2,2,2,2), Y = (0,2,2,2,2), Z = (4,0,0,0,0)
B = [el15(0, c) for c in range(5) for _ in range(2)] + [el15(1, c) for c in range(1, 5) for _ in range(2)] + [el15(2, 0)] * 4
show('Z_15, x = (2,2,2,2,2), y = (0,2,2,2,2), z = (4,0,0,0,0)', 15, B)
# the same structure of 5 with a structure (4,4,4,4,2,2,2) of 7 chosen so that X u Z is seven pairs modulo 7
# X pairs in the classes 0..4 of 7, Z pairs in the classes 5, 6 of 7; Y pairs in the classes 0, 1, 2, 3 of 7
B = []
for c in range(5):
    B += [el105(0, c, c)] * 2
for t, c in enumerate(range(1, 5)):
    B += [el105(1, c, t)] * 2
B += [el105(2, 0, 5)] * 2 + [el105(2, 0, 6)] * 2
show('Z_105, the same structure of 5, with 7: X u Z seven pairs, Y on four of the classes of X', 105, B)
show('Remark L (1) modulo 105', 105, sorted(b % 105 for b in [2214, 2440, 2675, 3651, 3890, 5103, 5106, 6580, 6805, 7587, 8020] for _ in range(2)))
