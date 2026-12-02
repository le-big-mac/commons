"""Z20, a planted case for Lemma C: a multiset with 3-split (10,6,4) on Z_22113 = Z_(243*7*13) in which Z_III(C) MEETS N'(C)
(the case in which R1064's set, III minus (F_0 u N'), is smaller than Z_III).  The tree of test_c.py; residues modulo 13
and 7 laid so that one tree signing of sum 6 (bad at 9) is also bad at 91: modulo 13 a class of eight (its seven minus
signs and one plus sign) and twelve single elements (plus signs, all 0 modulo 7); modulo 7 the class of eight is
(3,1,1,1,1,1) on the six other classes.  Exact (zcnt).  ASSERTS: the planted signing is bad at 9 and at 91 and lies in
Z_III(C) and in N'(C); |Z_III(C)| <= 4968."""
import numpy as np
import zcnt
S = zcnt.Signings(20)
# elements: X6 = 0..5, P = 6,7, P' = 8,9, Y = 10..15, Z = 16..19
r243 = [0, 0, 9, 9, 18, 18, 3, 3, 6, 6] + [1, 1, 28, 28, 55, 55] + [2, 2, 2, 2]
minus = [0, 2, 10, 12, 14, 16, 17]; T = minus + [18]
r13 = [0] * 20; r7 = [0] * 20; nxt = 1
for x in range(20):
    if x not in T: r13[x] = nxt; nxt += 1
assert nxt == 13
for x, q in zip([16, 17, 18], [1, 1, 1]): r7[x] = q
for x, q in zip([0, 2, 10, 12, 14], [2, 3, 4, 5, 6]): r7[x] = q
C = [zcnt.crt([a, b, c], [243, 7, 13]) for a, b, c in zip(r243, r7, r13)]; n = 243 * 7 * 13
res = zcnt.analyse(C, n, S, want_sets=True); bad = res['sets']['bad']
ZIII = np.zeros(S.N, dtype=bool); ZII = np.zeros(S.N, dtype=bool)
for d in bad:
    j = zcnt.v3(d)
    if j == 0: continue
    ok = bad[d].copy()
    for g in zcnt.divisors(d // 3 ** j): ok &= ~bad[g]
    if j == 1: ZII |= ok
    else: ZIII |= ok
s = sum(1 << x for x in minus)          # the planted signing: bit set = sign -1
Np = res['sets']['Np']
assert bad[9][s] and bad[91][s] and ZIII[s] and Np[s]
print('planted on Z_%d: %s; 3-split %s' % (n, sorted(C), sorted([sum(1 for x in C if x % 3 == q) for q in range(3)], reverse=True)))
print('   |Z(C)| = %d, |Z_II| = %d, |Z_III| = %d (asserted: at most 4968), |N\'(C)| = %d; signings of Z_III(C) in N\'(C): %d; of Z(C) in N\'(C): %d; the planted signing is bad at 9 and at 91, in Z_III(C) and in N\'(C) (asserted)'
      % (res['Z'], int(ZII.sum()), int(ZIII.sum()), res['Np'], int((ZIII & Np).sum()), int((res['sets']['Z'] & Np).sum())))
assert int(ZIII.sum()) <= 4968
