r"""R1064, after the reports: the referees' multisets counted by my own programs (an.pieces = fast20's sets; lib20.count as the
second counter where a total is quoted).  ASSERTED: the numbers that the text quotes for each."""
import sys
import numpy as np
import lib20, an, t_iii, t_s, t_pairs, t_1244
st = {}
# 1. the first referee's change 1: III \ F_0 = 5184 and III° = 4944 on Z_1215
B = [0, 0, 756, 756, 297, 297, 738, 738, 504, 504, 730, 730, 325, 325, 1135, 1135, 245, 245, 245, 245]
p = an.pieces(B, 1215)
print('1. first referee, change 1, Z_1215 %s: total %d; split %s; tree %s; III \\ F_0 = %d; III° = %d; S\' %d; N\' %d' % (sorted(B), p['total'], p['sizes'], an.tree3(B, 1215), p['IIIo'], p['III0'], p['Sp'], p['Np']), flush=True)
assert p['sizes'] == (10, 6, 4) and p['IIIo'] == 5184 and p['III0'] == 4944
# 2. the first referee's E1: 4704 on Z_27
B = [0, 0, 0, 0, 3, 3, 3, 3, 6, 6, 1, 1, 10, 10, 19, 19, 2, 2, 2, 2]
p = t_iii.check(B, 27, st, '2. first referee, E1, Z_27')
assert p['III0'] == 4704
# 3. the multiset of the referee of the text on (8,8,4): first split (10,6,4), 218728 on Z_14175
B = [b for b in [656, 777, 1061, 7321, 7503, 7779, 8100, 9076, 9327, 9616] for _ in (0, 1)]
p = an.pieces(B, 14175); c2 = lib20.count(B, 14175)
print('3. another referee\'s multiset, Z_14175 %s: total %d (lib20.count %d); split %s; tree %s; outside F_0 %d = E %d + III° %d + S\' %d + N\' %d; classes modulo 5 %s, 25 %s, 7 %s' % (
    sorted(B), p['total'], c2, p['sizes'], an.tree3(B, 14175), p['out'], p['E'], p['III0'], p['Sp'], p['Np'], lib20.classes(B, 5), lib20.classes(B, 25), lib20.classes(B, 7)), flush=True)
assert p['total'] == c2 == 218728 and p['sizes'] == (10, 6, 4) and p['E'] + p['III0'] + p['Sp'] + p['Np'] == p['out'] == 33972
# 4. the second referee's change 3
s4 = {}
p = t_s.check([10, 10, 1, 1, 7, 7, 3, 3, 3, 3, 8, 8, 9, 9, 9, 9, 9, 9, 14, 14], 15, s4, '4a. second referee, kind (b2) = 120, Z_15')
assert s4[('(b2)', (8, 6, 2, 2, 2))][0] == 120 and p['Sp'] == 120
s4 = {}
p = t_s.check([93, 93, 42, 42, 18, 18, 24, 24, 57, 57, 55, 55, 61, 61, 91, 91, 35, 35, 35, 35], 105, s4, '4b. second referee, |N\'(A\')| = 136, Z_105')
A2, N2 = t_s.nprime([b for b in [93, 93, 42, 42, 18, 18, 24, 24, 57, 57, 55, 55, 61, 61, 91, 91, 35, 35, 35, 35] if b % 3 != 2], 105)
print('    |N\'(X u Y)| by brute force on the sixteen elements: %d' % (2 * int(N2.sum()))); assert 2 * int(N2.sum()) == 136
s4 = {}
p = t_s.check([15, 15, 81, 81, 42, 42, 33, 33, 24, 24, 94, 94, 4, 4, 4, 4, 44, 44, 104, 104], 105, s4, '4c. second referee, W+(A) = 536, Z_105')
wp = [v[0] for k, v in s4.items() if k[0] == 'W(A)+|N\'(A)|']; print('    W+(A) = %d' % wp[0]); assert wp[0] == 536
s5 = {}
p = t_1244.check([15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 55, 55, 55, 55, 110, 110, 110, 110], 135, s5, '4d. second referee, the row (12,4,4): 146 and 5256, Z_135')
assert p['III0'] == 5256 and max(v[0] for k, v in s5.items() if k[0] == 'O*(X)') == 146
# 5. the first referee's E3: 820 pairs in the set that the proof of Lemma A counts, on Z_31185
X = [0, 0, 29106, 29106, 27027, 27027, 7623, 7623, 9009, 9009]; Y = [1540, 12475, 6160, 17095, 30625, 1870]; n = 31185
fx = t_iii.class_facts(X, n); fy = t_iii.class_facts(Y, n); case, num = t_pairs.bound(fx, fy); c, cplus = t_pairs.pairs(X, Y, n)
print('5. first referee, E3, Z_31185: X %s (3-split %s, j %d, |O*| %d, |N\'| %d), Y %s (3-split %s, j %d, |O| %d at v %s, |Z>=| %d): case %s; the set of Lemma A\'s proof has %d pairs (its bound there %d); the set P+ of Lemma A+ has %d' % (
    X, fx['sp'], fx['j'], fx['Ostar'], fx['Np'], Y, fy['sp'], fy['j'], fy['O'], sorted(fy['vO']), fy['Zge'], case, c, num, cplus), flush=True)
assert c == 820 and c <= num == 828 and cplus <= 816
B = X + Y + [2, 2, 2, 2]; p = an.pieces(B, n)
print('   with the class of four = one element four times: split %s, III° = %d = 6 * %d (Lemma A: 4968; Lemma A+ for this case: 4896)' % (p['sizes'], p['III0'], p['III0'] // 6), flush=True)
assert p['sizes'] == (10, 6, 4) and p['III0'] == 6 * 812
print('all assertions held')
