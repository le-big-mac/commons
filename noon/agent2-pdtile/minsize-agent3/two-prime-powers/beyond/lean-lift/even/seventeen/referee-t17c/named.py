"""Referee's named multisets, counted from the definition with refcount.py; every one goes through rowtest.check too."""
from rowtest import check, cols, crt, BRIEF, FAIL, DER
from refcount import analyse, divisors
from target import build
def show(name, B, n):
    res = check(B, n, name, derived=True)
    s = res['split']; row = 17394 if s == (15, 1, 1) else sum(cols(s)[:3])
    print(name); print('  ', B, 'on Z_%d' % n)
    print('   3-split', s, ' bad signings', res['total'], ' N', res['N'], ' II', res['II'], ' II outside N', res['IIoutN'], ' III', res['III'], ' row', row,
          ' columns', cols(s)[:3] if s != (15, 1, 1) else '-', ' pairs verified exactly', res['exact_pairs'], ' rejected by the exact step', res['false_pos'])
show("the brief's multiset", BRIEF, 255255)
show("the author's: the brief's multiset reduced modulo 85085", [71435, 2926, 24585, 68565, 78290, 27625, 65065, 74365, 53592, 48510, 43428, 6760, 79079, 21875, 19445, 53480, 26740], 85085)
show("the author's: 3-split (16,1)", [241605, 88011, 24585, 68565, 248460, 112710, 150150, 159450, 53592, 48510, 43428, 91845, 249249, 192045, 189615, 223650, 26740], 255255)
show("the author's: 3-split (14,2,1)", [241605, 88011, 24585, 68565, 248460, 112710, 150150, 159450, 53592, 48510, 43428, 91845, 249249, 192045, 104530, 138565, 196910], 255255)
show("the author's: (i) to (viii) without (ix)", [64890, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 55055, 43428, 91845, 249249, 192045, 189615, 223650, 111825], 255255)
# mine: the brief's residues modulo 85085, residues modulo 3 laid anew
big = [e for e in range(17) if e not in (0, 3, 6, 9)]
B, n = build([big, [0, 3, 6], [9]]); show("referee: (13,3,1), the three and the single element inside T_5 and T_7 of the brief's multiset", B, n)
big = [15, 7, 10, 1, 8, 4, 14, 11, 5, 2, 12]
B, n = build([big, [13, 6, 16, 9, 0], [3]]); show("referee: (11,5,1), the five and the single element inside T_5 and T_7", B, n)
# column II of (13,3,1): T14's fourteen elements with N' = 34 on Z_455, the single element u one of them, three more congruent to u modulo 455
A = [17, 91, 121, 263, 357, 366, 379, 383, 405, 409, 421, 424, 425, 454]
for ui in (0, 5, 13):
    B = [crt([(0, 3), (a, 455)])[0] for i, a in enumerate(A) if i != ui] + [crt([(1, 3), (A[ui], 455)])[0]] * 3 + [crt([(2, 3), (A[ui], 455)])[0]]
    show("referee: (13,3,1), column II: T14's fourteen elements with N' = 34, u = its element %d, three more elements congruent to u modulo 455" % A[ui], B, 1365)
# column III of (15,2): T15's multiset with 4654, its 3-split moved to level 3, and two equal elements in another class modulo 3
C15 = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
B = [crt([(9 * (c % 3), 27), (c % 5005, 5005)])[0] for c in C15] + [crt([(1, 27), (C15[0] % 5005, 5005)])[0]] * 2
show("referee: (15,2), column III: T15's multiset with 4654 at level 3 of 3 and two equal elements", B, 27 * 5005)
B = [crt([(9 * (c % 3), 27), (c % 5005, 5005)])[0] for c in C15] + [crt([(1, 27), (1, 5005)])[0], crt([(1, 27), (2, 5005)])[0]]
show("referee: (15,2), the same with two different elements", B, 27 * 5005)
print('failures:', len(FAIL))
