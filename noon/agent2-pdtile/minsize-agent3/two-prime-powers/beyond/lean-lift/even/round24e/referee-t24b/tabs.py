# Referee's recomputation of the constants of Statements 2 to 8 (from the text's definitions; nothing of the author's code).
from math import comb
b = [None, 0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526, 219190, 248462, 836930, 947100]
Zr = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
M = lambda r: comb(r, r // 2)
O = lambda r: b[r] - Zr(r)
NP = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
NU = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
os_ = dict(zip(range(3, 20, 2), [0, 2, 8, 30, 124, 626, 4384, 15344, 57346]))
GOAL = 501954
print('501954 = 3206110 - C(24,12):', 3206110 - comb(24, 12) == GOAL)

print('--- L213')
i = NU[21] + NP[20]
print('(i)', i)
c1 = b[21] + i
c2 = 2 * 215998
print('(ii) cases', c1, c2, 'max', max(c1, c2), 'row', max(c1, c2) + NP[24], 'to spare', GOAL - max(c1, c2) - NP[24])
PP213 = O(21) * O(3) - (O(21) - 215998) * (O(3) - 0) // 2
print('PP(21,3) with os(21) <= 215998:', PP213, 'row', PP213 + NP[24], 'closed', PP213 + NP[24] <= GOAL)
print('PP(21,3) with the trivial os(21) = b(21):', O(21) * O(3), 'row', O(21) * O(3) + NP[24])
print('with 245886 for 215998:', max(c1, 2 * 245886), 'row', max(c1, 2 * 245886) + NP[24], 'above by', max(c1, 2 * 245886) + NP[24] - GOAL)
print('with 210194 for 215998:', max(c1, 2 * 210194), 'row', max(c1, 2 * 210194) + NP[24])
print('the largest number for the other 3-splits with which (21,3) stays closed:', (GOAL - NP[24]) // 2)

print('--- L195')
def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        c = m - a
        if a >= c:
            out.append((a, c))
    for a in range(m - 2, 0, -1):
        for c in range(min(a, m - a - 1), 0, -1):
            d = m - a - c
            if c >= d >= 1:
                out.append((a, c, d))
    return out
S19 = splits(19)
def mprod(s):
    if len(s) == 1:
        return 0
    p = 1
    for c in s:
        p *= b[c]
    return p
best = max((mprod(s), s) for s in S19 if s != (17, 1, 1))
print('3-splits of nineteen:', len(S19), '; largest product of b over those other than (17,1,1):', best)
print('  the five largest:', sorted(((mprod(s), s) for s in S19 if s != (17, 1, 1)), reverse=True)[:5])
mC = best[0]
N19, T19, S19n = NU[19], b[19], 57346
II1711_3 = 2 * comb(17, 9)
others = NP[18]
cases = {
    'K (3,1,1), j_K < j_C': 8 * N19,
    'K (3,1,1), j_K = j_C, C (17,1,1)': 2 * N19 + 3 * II1711_3 + 6 * others,
    'K (3,1,1), j_K = j_C, C other': 2 * N19 + 6 * S19n,
    'K (3,1,1), j_K > j_C': 2 * T19 + 6 * mC,
    'K (3,2), j_K >= j_C': 2 * T19 + 4 * mC,
    'K (3,2), j_K < j_C': 2 * N19 + 4 * T19,
    'K another': 2 * T19,
}
for k, v in cases.items():
    print('  ', k, v)
top = max(cases.values())
print('largest', top, 'row', top + NP[24], 'to spare', GOAL - top - NP[24], '; 2 C(17,9) =', II1711_3)
print('the largest number for S19 with which (19,5) stays closed:', (GOAL - NP[24] - 2 * N19) // 6)
# a sharper reading of the sub-case C (17,1,1), j_K > j_C, kind (II): III(C) is empty
print('  (j_K > j_C with C (17,1,1): III(C) empty, so 2*65526 =', 2 * T19, ')')
cases2 = {
    'K (3,1,1), j_K < j_C': 6 * N19,
    'K (3,1,1), j_K = j_C, C (17,1,1)': 3 * II1711_3 + 6 * others,
    'K (3,1,1), j_K = j_C, C other': 6 * S19n,
    'K (3,1,1), j_K > j_C': 2 * T19 + 6 * mC,
    'K (3,2), j_K >= j_C': 2 * T19 + 4 * mC,
    'K (3,2), j_K < j_C': 4 * T19,
    'K another': 2 * T19,
}
print("--- L195'")
for k, v in cases2.items():
    print('  ', k, v)
top2 = max(cases2.values())
print('largest', top2, 'row', top2 + NP[24])

print('--- L996')
def R6(x, y, z):
    f = lambda y, z: NU[x + y] * min(NU[x + z] // 2, M(z) + NP[y + z] // 2, 2 ** z)
    return min(f(y, z), f(z, y))
def R6pp(x, y, z):
    return min(NU[x + y] * M(z), NU[x + z] * M(y)) + NP[y + z] * 2 ** x
print('(9,9,6): (R6)', R6(6, 9, 9), '= 1202*398:', 1202 * 398, "; (R6'')", R6pp(6, 9, 9), '=', 1202 * 126, '+', 544 * 64)
PP99 = O(9) * O(9) - (O(9) - os_[9]) ** 2 // 2
III996 = Zr(6) * PP99 + O(6) * O(9) * O(9)
print('PP(9,9)', PP99, 'III', III996, 'row', R6pp(6, 9, 9) + III996 + NP[24], 'to spare', GOAL - R6pp(6, 9, 9) - III996 - NP[24],
      'needed for II:', GOAL - NP[24] - III996, 'row by (R6):', R6(6, 9, 9) + III996 + NP[24], 'open by', R6(6, 9, 9) + III996 + NP[24] - GOAL)
print('with 1204:', 1204 * 126 + 544 * 64, 'row', 1204 * 126 + 544 * 64 + III996 + NP[24])
rows = [(x, y, z) for x in range(2, 23, 2) for y in range(3, 23, 2) for z in range(3, y + 1, 2) if x + y + z == 24]
smaller = [(y, z, x) if True else None for (x, y, z) in rows if R6pp(x, y, z) < R6(x, y, z)]
print('rows of one even and two odd classes (each odd class at least three):', len(rows), "; (R6'') smaller in", len(smaller), ':',
      sorted(tuple(sorted(r, reverse=True)) for r in smaller))
for (x, y, z) in rows:
    if R6pp(x, y, z) < R6(x, y, z):
        print('   ', tuple(sorted((x, y, z), reverse=True)), '(R6)', R6(x, y, z), "(R6'')", R6pp(x, y, z))
print('1202*272 =', 1202 * 272, '; 3*126*126 + 84*84 =', 3 * 126 * 126 + 84 * 84, '; 2*126*126 =', 2 * 126 * 126)
print('the planner\'s way: 311834 / 1202 =', 311834 / 1202)

print('--- R1842')
E = 2 * comb(18, 10) * comb(4, 3) * comb(2, 2)
S = NP[20] * M(4)
III = O(18) * 6 * 2
print('E', E, "S'", S, 'III', III, "N'", NP[24], 'sum', E + S + III + NP[24], 'to spare', GOAL - (E + S + III + NP[24]), '; O(18) =', O(18))
print('(R2):', (Zr(18) + O(18)) * 6 * 2 - Zr(18) * 6 * 2)
print("R1842' (ii): 8712 + 2*1088 =", 4 * NP[20] + 2 * 2 * NP[18], '; row under (ii):', E + 4 * NP[20] + 4 * NP[18] + III + NP[24])
for z in (8468, 8488, 8526, 8558):
    print('(iii) with |Z(X)| <=', z, ':', 12 * z, 'row', E + S + 12 * z + NP[24], 'to spare', GOAL - (E + S + 12 * z + NP[24]),
          '; under (ii):', E + 4 * NP[20] + 4 * NP[18] + 12 * z + NP[24])
print('the best multiset: 2704156 + 350064 + 8192 + 101184 + 30792 =', 2704156 + 350064 + 8192 + 101184 + 30792, '; outside F_0:', 350064 + 8192 + 101184 + 30792,
      '; 101184/12 =', 101184 / 12)
print('room of b(18) for the row at 501868:', (GOAL - (E + S + III + NP[24])) // 12, '; of NP(20):', (GOAL - (E + S + III + NP[24])) // 6)
print('a class of eighteen: bad outside F_0 lies in N\' u Z: 544 + 8468 =', 544 + 8468, 'against O(18) =', O(18))
