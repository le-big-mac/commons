# referee, second look: (1) the sums of the statements 11 to 19 recomputed; (2) the sentences of N1 and T14 that the statements 11 and 15 quote,
# looked up in the sources (white space normalised); (3) the eighteen elements of Remark E4 counted from the definition.
import re, sys, numpy as np
import rf
E = 26640; out = []
forms = {}
for III in (4968, 4944):
    for s in (738, 724, 672):
        for c in (2076, 2048):
            forms[(III, s, c)] = E + III + max(518 + 2178, s + c)
            assert s + c > 2696
TEXT = {(4968,738,2076):34422,(4968,738,2048):34394,(4968,724,2076):34408,(4968,724,2048):34380,(4968,672,2076):34356,(4968,672,2048):34328,
        (4944,738,2076):34398,(4944,738,2048):34370,(4944,724,2076):34384,(4944,724,2048):34356,(4944,672,2076):34332,(4944,672,2048):34304}
print('Theorem R1064\': the twelve forms recomputed equal the table:', forms == TEXT, '; margins to 34434:', sorted(34434 - v for v in forms.values()))
print('by structure: 738+2048 =', 738 + 2048, '; 518+2178 =', 518 + 2178, '; 738 + max(1928,1920,1808,1904,1842,1906) =', 738 + max(1928, 1920, 1808, 1904, 1842, 1906), '; with 618 under (6,4,4,4,2):', E + 4968 + max(2696, 618 + 2048, 2666))
print('Theorem R1244\': (i)', 26334 + 5256 + max(708 + 2048, 560 + 2178), '; (ii) W(A) <=', max(96 * 6, 552 + 48, 512 + 48, 520 + 48, 70 * 6 + 48), ', row', 26334 + 5256 + max(600 + 2076, 560 + 2178), ', with both', 26334 + 5256 + max(600 + 2048, 560 + 2178))
print('Lemma B+: N_5 empty and N_7x empty:', 2 * 7 + 2 * 21, '; N_7c empty:', 28 * 21, '; N_5 not empty:', max(14 + 512, 14 + 522, 14 + 420), '; |S\'| <=', 588 + 136, '; first road', E + 4968 + max(2696, 724 + 2076))
print('Remark C8:', 8 + 480, 8 + 480 + 26, 8 + 64, 8 + 64 + 26, E + 4968 + 98 + 2178)
print('Remark E1:', E + 6 * 784 + 2814, 184756 + E + 6 * 784 + 2814, '; E4:', 2 * 828, 2 * 824, 6300 + 160 + 2 * 828 + 544, '; Remark L (3):', 5856 - 4968, 5856 - 4944, 5856 - 5184, 5184 - 4944, 5184 - 4968, 884 - 738)
def norm(s): return re.sub(r'\s+', ' ', s)
n1 = norm(open('/home/agent3/lean/lift-check/even/nine/n1/result.final.md', encoding='utf-8').read())
t14 = norm(open('/home/agent3/lean/lift-check/even/fifteen/t14/result.final.md', encoding='utf-8').read())
t20 = norm(open('/home/agent3/lean/lift-check/even/round20/t20/result.final.md', encoding='utf-8').read())
Q1 = ['a signing bad at e, 3 ∤ e, is by (F2) bad at 1 or at some e′ | e, e′ > 1, all of whose levels are live; 3 ∤ e′',
      'e′ = 5^i, i the first live level (Remark 6.1)', 'e′ = 7^l·5^k', 'level k of 5 has structure ((6,1,1,1,1); 0)',
      'a level with structure ((6,1,1,1,1); 0) is the first live level of 5 and is neither ((2,2,2,2,2); 0) nor a level with two full groups',
      'its primes are 5 and 7 (F3)', '((4,1,…,1); 0)']
for q in Q1: print('N1 has %d time(s): %s' % (n1.count(q), q))
Q14 = ['By Lemma R14 (ii), for d = e′, l is the first live level of 7. So every e′ with largest prime 7 has the same l, one structure of level l decides between (A), (B), (C), and these exclude each other',
       '(A) and (B) give N_7c', '(this is N_7x)', '(ii) The same for 7: if 7^l ∥ d, l ≥ 1, and level l of 7 is live, no level below l of 7 is live.']
for q in Q14: print('T14 has %d time(s): %s' % (t14.count(q), q))
Q20 = ['|N′(B)| ≤ 2048 for every B that is not one full group (4,4,4,4,4) at a level of 5', '|N′(B)| > 1928 only under (4,4,4,4,4) or (6,4,4,4,2)', 'Remark R1: holds as written.']
for q in Q20: print('the final table text has %d time(s): %s' % (t20.count(q), q))
# (3) eighteen elements
def pieces_even(B, n):
    h = len(B) // 2; ds = rf.divisors(n); sA = rf.sums(h); sB = rf.sums(len(B) - h)
    s = (sA[None, :] + sB[:, None]).reshape(-1); j0, parts, sp = rf.split3(B, n)
    z = np.zeros(1 << len(B), dtype=bool); allbad = z.copy(); N = z.copy(); III = z.copy()
    for d in ds:
        A = rf.values(B[:h], d); Bv = rf.values(B[h:], d); idx = {}
        for jx in range(len(Bv)): idx.setdefault((-Bv[jx]).tobytes(), []).append(jx)
        bad = z.copy()
        for i in range(len(A)):
            for jx in idx.get(A[i].tobytes(), ()): bad[i + len(A) * jx] = True
        allbad |= bad; v = rf.v3(d)
        if v == 0: N |= bad
        if v > j0: III |= bad
    F0 = s == 0
    return sp, j0, int(allbad.sum()), int((allbad & ~F0).sum()), int((III & ~F0).sum()), int((III & ~F0 & ~N).sum()), int((N & ~F0).sum())
B18 = [571, 571, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]
print('eighteen elements on Z_2835 %s: 3-split %s at level %d; bad %d; outside F_0 %d; III outside F_0 %d; III outside F_0 and N\' %d; N\' %d' % ((B18,) + pieces_even(B18, 2835)))
B20 = [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]
print('check of this counter on the twenty elements of the brief: %s' % (pieces_even(B20, 2835),))
