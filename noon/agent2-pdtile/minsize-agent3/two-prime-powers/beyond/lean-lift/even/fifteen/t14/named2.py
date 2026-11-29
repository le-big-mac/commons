"""T14, after the referees' reports.  The named multisets again (labels corrected: the second referee's change 3), the
multisets that the three reports name, counted by count14.count, eng.values and t14lib.analyse; the pieces by Lemma T; E2
reduced modulo 135 set against E1 (all maps x -> ux + t of Z_135); where the class of four modulo 5 inside the ten lies."""
import sys
from collections import Counter
from math import gcd
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from count14 import count
from t14lib import analyse, live_levels
E1 = [19, 19, 28, 28, 51, 51, 56, 56, 112, 112, 115, 115, 118, 118]
E2 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
NAMED = [('the multiset of the brief', 135, [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110]),
         ('E1, found by the first search (seven pairs)', 135, E1),
         ('E1b, found by the first search (not all pairs)', 135, [10, 10, 25, 40, 73, 73, 82, 82, 99, 99, 104, 104, 106, 121]),
         ('E2, the record of the second search, which started from E1 spread to Z_945', 945, E2),
         ('E2 reduced modulo 135', 135, sorted(b % 135 for b in E2)),
         ('E1 spread literally to Z_945, its pairs in seven classes modulo 7 (the second referee\'s example)', 945, [51, 51, 118, 118, 154, 154, 250, 250, 382, 382, 568, 568, 731, 731]),
         ('3-split (6,4,4): the best met by me', 315, [1, 28, 35, 93, 123, 129, 144, 152, 188, 199, 222, 225, 226, 314]),
         ('3-split (6,6,2): the best met by me', 135, [5, 33, 42, 46, 46, 59, 61, 78, 96, 103, 103, 114, 115, 132]),
         ('3-split (6,6,2): the third referee\'s multiset', 945, [103, 132, 140, 168, 213, 316, 464, 501, 508, 582, 789, 790, 856, 871]),
         ('3-split (8,4,2): the third referee\'s multiset on Z_135', 135, [18, 18, 20, 20, 41, 41, 58, 58, 62, 62, 89, 89, 103, 103]),
         ('3-split (8,4,2): the third referee\'s multiset on Z_945', 945, [89, 89, 155, 155, 598, 598, 643, 643, 693, 693, 716, 716, 872, 872]),
         ('3-split (7,4,3): the third referee\'s multiset', 135, [12, 17, 17, 17, 19, 52, 59, 66, 92, 93, 112, 120, 125, 125]),
         ('N_5 empty: the first referee\'s multiset', 385, [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]),
         ('twelve elements, 3-split (6,6): the third referee\'s multiset', 135, [27, 27, 55, 55, 61, 61, 63, 63, 85, 85, 99, 99])]
for name, n, B in NAMED:
    c = count(B, n); vals, r = eng.values(B, n); a = analyse(B, n)
    print('%s: %s on Z_%d: count14.count %d, eng.values %d, t14lib %d: %s' % (name, B, n, c, vals.get(0, 0), a['total'], 'EQUAL' if c == vals.get(0, 0) == a['total'] else 'DIFFERENT'))
    print('   %d elements, 3-split %s at level %s; beyond F_0: %d; N\' %d; II outside F_0 and N\': %d; III outside F_0 and N\': %d; II outside F_0: %d; III outside F_0: %d' % (len(B), a['split'], a['j0'], a['beyond'], a['Np'], a['IIx'], a['IIIx'], a['II'], a['III']))
    A, s, bm, N, II, III = a['masks']
    bys = Counter(abs(int(x)) for x in s[N & (s != 0)])
    print('   live levels of 5: %s; of 7: %s; of 11: %s; signings of N\' by the absolute sum of the signs: %s' % (live_levels(B, n, 5), live_levels(B, n, 7), live_levels(B, n, 11), ', '.join('%d: %d' % (k, 2 * bys[k]) for k in sorted(bys)) or 'none'))
# E2 modulo 135 against E1
R = sorted(b % 135 for b in E2); maps = [(u, t) for u in range(135) if gcd(u, 135) == 1 for t in range(135) if sorted((u * x + t) % 135 for x in E1) == R]
print('maps x -> ux + t of Z_135 (u a unit) that carry E1 onto E2 reduced modulo 135: %d of %d' % (len(maps), sum(1 for u in range(135) if gcd(u, 135) == 1) * 135))
for name, B in (('E1', E1), ('E2 reduced modulo 135', R)):
    c3 = Counter(b % 3 for b in B); big = max(c3, key=c3.get); C = [b for b in B if b % 3 == big]
    c9 = Counter(b % 9 for b in C); six = max(c9, key=c9.get); c5 = Counter(b % 5 for b in C)
    four = [k for k in c5 if c5[k] == 4]
    for k in four:
        Q = [b for b in C if b % 5 == k]
        print('%s: the class of four modulo 5 inside the class of ten: %s; of these in the class of six modulo 9: %d' % (name, Q, sum(1 for b in Q if b % 9 == six)))
# the first referee's example for Lemma R14 (i): the hypothesis that 3 does not divide d
from t14lib import badmasks
B75 = [1, 1, 2, 2, 3, 3, 4, 4, 15, 25, 30, 45, 50, 60]; Ah, bm = badmasks(B75, 75); s = Ah.sum(axis=1)
print('Z_75 example of the first referee, %s: live levels of 5: %s (structures %s); signings bad at 75: %d, of these with sum 0: %d; bad at 25: %d' % (B75, sorted(live_levels(B75, 75, 5)), live_levels(B75, 75, 5), 2 * int(bm[75].sum()), 2 * int((bm[75] & (s == 0)).sum()), 2 * int(bm[25].sum())))
