"""R10104: built multisets of twenty-four elements with first split (10,10,4), each counted exactly over all signings
with the pieces (cnt24.row: all its assertions).
 c1: the pair b1 of t_built10.py (|Pi| = 10868) as 3X, 3Y + 1 on Z_1215, with a class of four equal elements 3z + 2:
     EXPECTED (written before the run): |III°| = 6 * 10868 = 65208.
 c2: as c1 with the class of four made of two pairs.
 c3: the best multiset known of the row (twelve pairs on Z_8505): EXPECTED 3182924 = 2704156 + 381600 + 1112 + 65136 + 30920;
     then its two classes of ten analysed as a pair (a1010.analyse).
 c4: Z_45: X = (4,2,2,2) over four classes modulo 5, Y and Z in the fifth: EXPECTED |S_X| = Wt(X u Z) = 32 * 210 = 6720.
usage: t_built24.py"""
import r10lib as L
import cnt24 as C
import a1010 as A
import t_built10 as T

n = 405; mods = [81, 5]
X0 = T.mk(T.T622, [0] * 10, mods); Y9 = T.mk([(9 * t) % 81 for t in T.T622], T.PAIRS5, mods)
for name, Z in (('c1', [7, 7, 7, 7]), ('c2', [7, 7, 88, 88])):
    B = [3 * x % 1215 for x in X0] + [(3 * y + 1) % 1215 for y in Y9] + [(3 * z + 2) % 1215 for z in Z]
    res = C.row(B, 1215)
    print('%s %s: %s' % (name, sorted(B), C.line(res)), flush=True)
    if name == 'c1': assert res['III0'] == 65208 and res['Pi'] == 10868
PAIRS = [54, 731, 1468, 1540, 3322, 3404, 3429, 4620, 4636, 4861, 6318, 6567]
B = [p for p in PAIRS for _ in (0, 1)]
res = C.row(B, 8505)
print('c3 %s: %s' % (sorted(B), C.line(res)), flush=True)
assert (res['total'], res['E'], res['S'], res['III0'], res['Np']) == (3182924, 381600, 1112, 65136, 30920)
case, P, bound, info = A.analyse(8505, res['X'], res['Y'])
print('c3, its two classes of ten, X = %s, Y = %s: |Pi| = %d (type A %d, B %d, C %d, the class that splits first written first); case %s, its number %d; |O*| = %d, %d; |N\'| = %d, %d' % (
    res['X'], res['Y'], P, info['tA'], info['tB'], info['tC'], case, bound, info['oU'], info['oV'], info['nU'], info['nV']), flush=True)
x5 = [1, 1, 1, 1, 2, 2, 3, 3, 4, 4]
B = [L.crt([0, r], [9, 5]) for r in x5] + [L.crt([1, 0], [9, 5])] * 10 + [L.crt([2, 0], [9, 5])] * 4
res = C.row(B, 45)
print('c4 %s: %s' % (sorted(B), C.line(res)), flush=True)
assert res['S_X'] == 6720 == res['wXZ']
# c5: the pair b10 of t_built10.py (EXPECTED |Pi| = 10916) as 3X, 3Y + 1 on Z_3645 with a class of four equal elements:
#     EXPECTED |III°| = 6 * 10916 = 65496 (printed as MET or NOT MET)
mods = [243, 5]
XU = T.mk(T.U3, [0] * 10, mods); YV = T.mk(T.V3, T.PAIRS5, mods)
B = [3 * x % 3645 for x in XU] + [(3 * y + 1) % 3645 for y in YV] + [(3 * 7 + 2) % 3645] * 4
res = C.row(B, 3645)
print('c5 %s: %s; EXPECTED |III°| = 65496: %s' % (sorted(B), C.line(res), 'MET' if res['III0'] == 65496 else 'NOT MET'), flush=True)
# c6: the best multiset known (c3) on Z_93555 with its twelve pairs in the eleven classes modulo 11 (two pairs in one
#     class: three choices of the two): EXPECTED 3182924 + 8 = 3182932 (N24: the list (4, 2^10) at 11 adds 8 to N')
for name, two in (('c6a', (0, 1)), ('c6b', (0, 6)), ('c6c', (5, 11))):
    r11 = [None] * 12; r11[two[0]] = 0; r11[two[1]] = 0; k = 1
    for i in range(12):
        if r11[i] is None: r11[i] = k; k += 1
    B = [L.crt([p, r], [8505, 11]) for p, r in zip(PAIRS, r11) for _ in (0, 1)]
    res = C.row(B, 93555, pairs=False)
    print('%s %s: %s; EXPECTED 3182932: %s' % (name, sorted(B), C.line(res), 'MET' if res['total'] == 3182932 else 'NOT MET'), flush=True)
# c7: the pair b12 of t_built10.py (the residues modulo 5 of the first class by t_np.best) lifted as c5:
#     EXPECTED |III°| = 6 * |Pi(X, Y)| with |Pi(X, Y)| = 10856 + 2 * (the number of t_np)
import t_np
top, const, cnt = t_np.best((6, 2, 2)); R12 = [x for part in top[1] for x in part]
XU = T.mk(T.U3, R12, mods)
B = [3 * x % 3645 for x in XU] + [(3 * y + 1) % 3645 for y in YV] + [(3 * 7 + 2) % 3645] * 4
res = C.row(B, 3645)
exp = 10856 + 2 * top[0]
print('c7 %s: %s; EXPECTED |Pi(X, Y)| = %d and |III°| = %d: %s' % (sorted(B), C.line(res), exp, 6 * exp, 'MET' if (res['Pi'], res['III0']) == (exp, 6 * exp) else 'NOT MET'), flush=True)
