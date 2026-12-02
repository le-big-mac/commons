"""T24, AFTER THE SECOND LOOKS: the checks that the last message asks for.  (1) Referee t24a's identification: the rows
(7,4,3) of T14's proof of Theorem A14 and (9,4,3), (7,5,4) of T16's proof of Theorem A16 are read at their sources (the
line numbers that the report names), each sum is held against NU(x+y) M(z) + NP(y+z) 2^x with the numbers of tables24.py
(ASSERTED), and T14's words are cut out of its line by program (written to t14-quote.txt).  (2) The words of T12's
statement of (8.11), with the line breaks of that file taken out (written to t12-quote.txt; ASSERTED present).
(3) Referee t24b's multiset of twenty-one elements on Z_105, recounted from the definition (ASSERTED: 186806, N empty,
2050).  (4) Referee t24a's arithmetic with the numbers of T22's Remark B as they were returned there (9772, 35558)."""
import re
import numpy as np
import tables24 as T, fast24
E = '/home/agent3/lean/lift-check/even/'
def line(f, k): return open(E + f).read().split('\n')[k - 1]
NU = lambda r: T.NUo[r]
def rule_one_order(x, y, z): return NU(x + y) * T.M(z), T.NP[y + z] * 2 ** x
R = T.Rules(T.NP, T.OS24)
# (1)
l14 = line('fifteen/t14/result.final.md', 134); a = l14.index('(ε|C_4, −ε|C_3) ∈ N(seven)'); b = l14.index('in at most 16 ways: 32.') + len('in at most 16 ways: 32.')
q14 = l14[a:b]; open('t14-quote.txt', 'w').write(q14 + '\n')
assert l14.startswith('- (7,4,3): II: ') and ': 280;' in q14 and q14.endswith(': 32.')
t1, t2 = rule_one_order(4, 3, 7); assert (t1, t2) == (280, 32) and (NU(7), T.M(7), T.NP[10]) == (8, 35, 2)
print('(1) T14, proof of Theorem A14, line 134, row (7,4,3) (x = 4, y = 3, z = 7): the line has 280 and 32; NU(7) M(7) + NP(10) 2^4 = %d*%d + %d*%d = %d + %d = %d; the rule (R6\'\') with the minimum over the two orders: %d; (R6): %d' % (NU(7), T.M(7), T.NP[10], 16, t1, t2, t1 + t2, R.R6pp(4, 3, 7), R.R6(4, 3, 7)))
print('    its words, cut out by program (t14-quote.txt): ' + q14)
l180 = line('seventeen/t16/result.final.md', 180); l187 = line('seventeen/t16/result.final.md', 187)
assert l180.startswith('- (9,4,3): II: ') and ': 1008;' in l180 and ': 128. Together 1136.' in l180 and l187.startswith('- (7,5,4): II: ') and ': 910;' in l187 and ': 128. Together 1038.' in l187
u1, u2 = rule_one_order(4, 3, 9); v1, v2 = rule_one_order(4, 5, 7); assert (u1, u2, v1, v2) == (1008, 128, 910, 128)
print('    T16, proof of Theorem A16, line 180, row (9,4,3) (x = 4, y = 3, z = 9): the line has 1008, 128, "Together 1136"; NU(7) M(9) + NP(12) 2^4 = %d + %d = %d; (R6\'\') with the minimum: %d; (R6): %d' % (u1, u2, u1 + u2, R.R6pp(4, 3, 9), R.R6(4, 3, 9)))
print('    T16, line 187, row (7,5,4) (x = 4, y = 5, z = 7): the line has 910, 128, "Together 1038"; NU(9) M(7) + NP(12) 2^4 = %d + %d = %d; (R6\'\') with the minimum: %d; (R6): %d' % (v1, v2, v1 + v2, R.R6pp(4, 5, 7), R.R6(4, 5, 7)))
assert (t1 + t2, u1 + u2, v1 + v2) == (312, 1136, 1038)
# (2)
t12 = ' '.join(open(E + 'twelve/t12/result.final.md').read().split('\n')[105:109])
p1 = 'Changed after the second referee\'s report: the text as returned had 94'; p2 = 'The 92 and its proof are the referee\'s (its change 4, offered)'
assert p1 in t12 and p2 in t12 and t12.startswith('**(8.11) (eleven elements; divisors prime to 3).**')
open('t12-quote.txt', 'w').write(t12 + '\n')
print('(2) T12, lines 106 to 109 (the statement of (8.11)), the line breaks taken out, has: "%s" and "%s"' % (p1, p2))
# (3)
B = [0, 3, 3, 7, 9, 15, 21, 24, 30, 42, 45, 48, 51, 66, 66, 69, 77, 87, 87, 93, 99]
p = fast24.pieces(B, 105, want_sets=True); tot = fast24.class_sums([range(21)], 21)[0]; s = p['sets']; other = s['bad'] & (np.abs(tot) != 3)
parts = p['parts']; C = [B[i] for i in parts[0]]; u = [B[parts[1][0]], B[parts[2][0]]]; pD = fast24.pieces(C + u[:1], 105)
print('(3) referee t24b\'s multiset of twenty-one elements on Z_105, %s: 3-split %s; bad %d; N %d; bad with a sum other than +-3: %d, of them outside N: %d; |N\'(D)| = %d; classes of the nineteen modulo 5: %s, the single elements modulo 5: %s' % (B, p['split'], p['bad'], p['Np'], 2 * int(other.sum()), 2 * int((other & ~s['Np']).sum()), pD['Np'], sorted(np.bincount([c % 5 for c in C], minlength=5).tolist(), reverse=True), [x % 5 for x in u]))
assert p['split'] == (19, 1, 1) and p['bad'] == 186806 and p['Np'] == 0 and 2 * int((other & ~s['Np']).sum()) == 2050 == pD['Np']
# (4)
base = {r[0]: r[8] for r in T.rows24()}
def alt(r, o):
    old = (T.b[r], T.O[r]); T.b[r] = T.Z(r) + o; T.O[r] = o; out = {q[0]: q[8] for q in T.rows24()}; T.b[r], T.O[r] = old; return out
a18 = alt(18, 9772); a20 = alt(20, 35558)
print('(4) referee t24a\'s arithmetic: with O(18) = 9772 and O(20) = 35558 (the numbers of T22\'s Remark B as they were returned there): (18,6) reads %d, (18,3,3) %d, (20,4) %d; all at most %d: %s' % (a18[(18, 6)], a18[(18, 3, 3)], a20[(20, 4)], T.TARGET, max(a18[(18, 6)], a18[(18, 3, 3)], a20[(20, 4)]) <= T.TARGET))
assert (a18[(18, 6)], a18[(18, 3, 3)], a20[(20, 4)]) == (343152, 355770, 244276) and base == {r[0]: r[8] for r in T.rows24()}
