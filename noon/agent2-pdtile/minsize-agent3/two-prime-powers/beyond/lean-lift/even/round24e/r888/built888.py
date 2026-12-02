"""Role R888.  Built multisets of the row (8,8,8), each counted exactly with every clause asserted (pieces888.analyse)."""
import sys
from pieces888 import analyse
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
def build(mods, rows):
    """rows: for each of the three classes a list of eight tuples of residues, one for each modulus"""
    out = []
    for X in rows:
        assert len(X) == 8
        for r in X: out.append(crt(r, mods))
    n = 1
    for m in mods: n *= m
    return n, out
tests = []
# M1: the best multiset of the row in the plan: twelve pairs on Z_8505
P = [729, 1216, 1460, 2673, 2683, 3646, 3647, 4889, 4916, 5352, 5608, 8265]
tests.append(('M1 the plan\'s best of the row (pairs on Z_8505)', 8505, P + P, dict(total=3189390, S=904, III=57248, Np=30920)))
# M2: III at 57248 on Z_81: three classes (4,2,2) at the levels 2 < 3 < 4
tests.append(('M2 three classes (4,2,2) at split levels 2, 3, 4 on Z_81', 81, [0,0,0,0,3,3,6,6, 1,1,1,1,10,10,19,19, 2,2,2,2,29,29,56,56], dict(III=57248)))
# M2b: the same on Z_27 (two levels) and Z_9 (one level)
tests.append(('M2b the same on Z_27 (levels 2, 3; third class eight equal)', 27, [0,0,0,0,3,3,6,6, 1,1,1,1,10,10,19,19] + [2]*8, dict(III=8*70*70 + 8*24*70)))
tests.append(('M2c on Z_9 (one level)', 9, [0,0,0,0,3,3,6,6] + [1]*8 + [2]*8, dict(III=8*70*70)))
# M3: (16,2,2,2,2) at 5, X_3 the four classes of two, X_1 and X_2 in the class of sixteen; on Z_15
tests.append(('M3 (16,2,2,2,2) at 5, X_3 the four classes of two', ) + build((3, 5), [[(0, 0)] * 8, [(1, 0)] * 8, [(2, 1), (2, 1), (2, 2), (2, 2), (2, 3), (2, 3), (2, 4), (2, 4)]]) + (dict(S=6272),))
# M3b: the same with the class of sixteen one full group (4,4,4,2,2) modulo 25 (large at a second level), X_1 and X_2 mixed in it
r25 = [0, 0, 5, 5, 10, 10, 15, 20]
tests.append(('M3b the same, the class of sixteen (4,4,4,2,2) modulo 25', ) + build((3, 25), [[(0, x) for x in r25], [(1, x) for x in r25], [(2, 1), (2, 1), (2, 2), (2, 2), (2, 3), (2, 3), (2, 4), (2, 4)]]) + (None,))
# M4: (8,4,4,4,4) at 5: X_3 the class of eight, X_1 and X_2 two in each class of four; with 7
tests.append(('M4 (8,4,4,4,4) at 5, X_3 the class of eight (the largest W of the tables)', ) + build((3, 5), [[(0, 1), (0, 1), (0, 2), (0, 2), (0, 3), (0, 3), (0, 4), (0, 4)], [(1, 1), (1, 1), (1, 2), (1, 2), (1, 3), (1, 3), (1, 4), (1, 4)], [(2, 0)] * 8]) + (None,))
s7 = [0, 0, 1, 1, 2, 3, 4, 5]
tests.append(('M4b the same with 7: every class of eight (2,2,1,1,1,1) at 7', ) + build((3, 5, 7), [[(0, 1, 0), (0, 1, 1), (0, 2, 2), (0, 2, 3), (0, 3, 4), (0, 3, 5), (0, 4, 6), (0, 4, 0)], [(1, 1, 0), (1, 1, 1), (1, 2, 2), (1, 2, 3), (1, 3, 4), (1, 3, 5), (1, 4, 6), (1, 4, 1)], [(2, 0, x) for x in [0, 1, 2, 3, 4, 5, 6, 2]]]) + (None,))
# M5: (6,6,4,4,4) at 5 with all three unions large (4,4,4,2,2): k = (2,2,2,2,0), (2,2,0,2,2), (2,2,2,0,2); (4,4,4,4,4,2,2) at 7
def row(j, fives, sevens): return [(j, f, s) for f, s in zip(fives, sevens)]
tests.append(('M5 (6,6,4,4,4) at 5, three large unions; (4,4,4,4,4,2,2) at 7', ) + build((3, 5, 7), [row(0, [0,0,1,1,2,2,3,3], [0,0,1,1,2,2,3,3]), row(1, [0,0,1,1,3,3,4,4], [4,4,0,0,1,1,5,5]), row(2, [0,0,1,1,2,2,4,4], [2,2,3,3,4,4,6,6])]) + (None,))
# M6: not heavy, (5,5,6,4,4) at 5, three large unions: k = (1,1,2,2,2), (3,1,2,2,0), (1,3,2,0,2)
tests.append(('M6 not heavy (5,5,6,4,4) at 5, three large unions', ) + build((3, 5), [[(0, x) for x in [0,1,2,2,3,3,4,4]], [(1, x) for x in [0,0,0,1,2,2,3,3]], [(2, x) for x in [0,1,1,1,2,2,4,4]]]) + (None,))
# M7: (6,6,4,4,4) with X_3 = (6,2,0,0,0): no large union (the k of the table's largest W for this list); (4,4,4,4,4,2,2) at 7
tests.append(('M7 (6,6,4,4,4) at 5, k = (0,0,0,4,4), (0,4,4,0,0), (6,2,0,0,0)', ) + build((3, 5, 7), [row(0, [3,3,3,3,4,4,4,4], [0,0,1,1,2,2,3,3]), row(1, [1,1,1,1,2,2,2,2], [4,4,0,0,1,1,5,5]), row(2, [0,0,0,0,0,0,1,1], [2,2,3,3,4,4,6,6])]) + (None,))
# M8: (8,2,2,2,2) union with seven and one (a = 35): (15,2,2,2,2)+... k = (1,2,2,2,1)?? : X_1 = (1; 2,2,2,1), X_2 = (7; 0,0,0,1), X_3 anywhere (eight in the class of X_2's seven): not heavy
tests.append(('M8 A_12 = (8,2,2,2,2) with seven of X_2 and one of X_1 in its class of eight; X_3 in that class', ) + build((3, 5), [[(0, x) for x in [0,1,1,2,2,3,3,4]], [(1, x) for x in [0,0,0,0,0,0,0,4]], [(2, 0)] * 8]) + (None,))
# M9: (10,4,4,4,2) with a second level of 5 in the class of ten; pairs; and 7
tests.append(('M9 (10,4,4,4,2) at 5, the class of ten (2,2,2,2,2) modulo 25', ) + build((3, 25, 7), [row(0, [0,5,1,1,2,2,3,3], [0,0,1,1,2,2,3,3]), row(1, [10,15,20,1,2,3,4,4], [4,4,0,0,1,1,5,5]), row(2, [0,5,10,15,20,1,2,3], [2,2,3,3,4,4,6,6])]) + (None,))
# M10, M11: no large union (no level of 5 at all) and S' > 0, from the prime 7.  M10: every class (2,1,1,1,1,1,1) at 7
tests.append(('M10 no large union: every class of eight (2,1,1,1,1,1,1) at 7, on Z_21', ) + build((3, 7), [[(j, x) for x in [0, 0, 1, 2, 3, 4, 5, 6]] for j in range(3)]) + (None,))
# M11: pairs, (4,4,4,4,4,2,2) at 7, two unions (4,2^6): the 8 signings of S' at 21 of the map's multiset and of D0
tests.append(('M11 no large union: pairs, (4,4,4,4,4,2,2) at 7 with two unions (4,2^6), on Z_21', ) + build((3, 7), [[(0, x) for x in [0, 0, 1, 1, 2, 2, 3, 3]], [(1, x) for x in [4, 4, 5, 5, 6, 6, 0, 0]], [(2, x) for x in [4, 4, 5, 5, 6, 6, 1, 1]]]) + (dict(S=8, Np=2048),))
# ---- ADDED AFTER THE REPORTS: referee r888b's multisets (its extra888.py and its battery), recounted here
E1 = [[0] * 7 + [1], [0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21]]
tests.append(('R1 referee r888b E1: no large union, two unions two full groups (7,1,1,1,1), (1^5) at level 2 of 5, on Z_75', ) + build((3, 25), [[(j, x) for x in E1[j]] for j in range(3)]) + (dict(S=2450),))
tests.append(('R2 referee r888b E1 with every class (2,1^6) at 7, on Z_525', ) + build((3, 25, 7), [[(j, x, y) for x, y in zip(E1[j], [0, 0, 1, 2, 3, 4, 5, 6])] for j in range(3)]) + (dict(S=2486),))
tests.append(('R3 referee r888b: exactly one large union, on Z_525', 525, [375, 0, 75, 225, 150, 300, 201, 51, 55, 130, 460, 310, 190, 490, 220, 145, 275, 125, 425, 200, 50, 500, 350, 425], dict(S=3396)))
F1 = [[0] * 8, [0] * 8, [1, 1, 2, 2, 3, 3, 4, 4]]
tests.append(('R4 referee r888b F1: the kind of (f) with every class (2,1^6) at 7, on Z_105', ) + build((3, 5, 7), [[(j, x, y) for x, y in zip(F1[j], [0, 0, 1, 2, 3, 4, 5, 6])] for j in range(3)]) + (dict(S=6308),))
F2 = [[0, 0, 5, 5, 10, 10, 15, 20], [0, 0, 5, 5, 10, 10, 15, 20], [1, 1, 2, 2, 3, 3, 4, 4]]
tests.append(('R5 referee r888b F2: the kind of (f), the class of sixteen (4,4,4,2,2) modulo 25, every class (2,1^6) at 7, on Z_525', ) + build((3, 25, 7), [[(j, x, y) for x, y in zip(F2[j], [0, 0, 1, 2, 3, 4, 5, 6])] for j in range(3)]) + (dict(S=6308),))
# ---- ADDED AFTER THE REPORTS: Remark L, the clause of referee r888a's O3: every class with signings in O, on two exponents and on one
tests.append(('L1 three classes (4,2,2) at the split levels 2, 3, 3 on Z_27 (every class with signings in O, two exponents)', 27, [0,0,0,0,3,3,6,6, 1,1,1,1,10,10,19,19, 2,2,2,2,11,11,20,20], dict(triples=49952, III=49184)))
tests.append(('L2 three classes (4,2,2) at the split level 2 on Z_9 (every class with signings in O, one exponent)', 9, [0,0,0,0,3,3,6,6, 1,1,1,1,4,4,7,7, 2,2,2,2,5,5,8,8], dict(triples=18944)))
if __name__ == '__main__':
    sel = sys.argv[1:] 
    for name, n, B, exp in tests:
        if sel and not any(name.startswith(s) for s in sel): continue
        r = analyse(n, B, name)
        if exp:
            for key, val in exp.items(): assert r[key] == val, (name, key, r[key], val)
            print('   as expected (asserted):', exp)
    print('built888: done, no assertion failed')
