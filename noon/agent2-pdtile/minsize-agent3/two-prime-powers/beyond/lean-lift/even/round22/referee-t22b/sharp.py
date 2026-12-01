# Referee's part E: for a class C of r = 15, 17, 19 elements that is not of the main 3-split, col(s) + omax(s), where
# col(s) is the column II of the five rules (proofs of T15's Lemma S, T17's S17, T19's S19) and omax(s) bounds, by the
# same rules, the signings of II(C) whose sum is not +-3.  (The same function as in caselist2.py.)
from math import comb

nu = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932, 13: 330, 14: 3466, 15: 1204, 16: 13006, 17: 4448}
nup = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}
NUODD = {15: 1202, 17: 4448, 19: 16668}


def col_omax(s, r):
    if len(s) == 1: return 0, 0
    if len(s) == 2:
        if s[1] == 1: return 0, 0
        return NUODD[r], NUODD[r]
    a, b, c = s
    if c == 1:
        col = 2 * (nu[a + 1] // 2) * (nu[b + 1] // 2)
        if a % 2 == 1:
            z = 2 * (comb(a + 1, (a + 1) // 2) // 2) * (comb(b + 1, (b + 1) // 2) // 2)
            return col, col - z
        return col, col
    odd = [x for x in s if x % 2 == 1]
    if len(odd) == 1:
        o = odd[0]; ev = [x for x in s if x % 2 == 0]
        col = min(nu[ev[0] + o] * 2 ** ev[1], nu[ev[1] + o] * 2 ** ev[0])
        return col, col
    M = 0; M1 = 0
    for sm in range(-min(s), min(s) + 1, 2):
        pr = 1
        for x in s: pr *= comb(x, (x + sm) // 2)
        M += pr
        if abs(sm) == 1: M1 += pr
    Np = nup[a + b] * 2 ** c + nup[a + c] * 2 ** b + nup[b + c] * 2 ** a
    return M + Np, M - M1 + Np


def eq_sum(s, r):
    c, o = col_omax(s, r)
    return c + o
