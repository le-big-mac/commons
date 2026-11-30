"""R1244, after the reports: exact counts of the multisets that the two reports name (my counters: fast20 / lib20 through
p20.py, and the analysis of t_884.py).  Every expected number below is ASSERTED."""
import sys
import numpy as np
import lib20, fast20, p20
sys.argv = ['t_884.py', '1', '1', 'all']
exec(open('t_884.py').read().split('NAMED = [')[0])            # analyse(B, n) of the second row's test, without its loop
def show(name, r, keys): print('%s: %s' % (name, {k: r[k] for k in keys}), flush=True)
K = ('out', 'E', 'S', 'N', 'III', 'III-N', 'SuN', 'Ostar', 'WY', 'WZ', 'NAY', 'NAZ')
# first report, E4
B = [81, 81, 150, 150, 348, 348, 380, 380, 384, 384, 471, 471, 568, 568, 784, 784, 812, 812, 897, 897]
r = p20.pieces(B, 945); show('first report E4, Z_945', r, K)
assert r['split'] == (12, 4, 4) and r['out'] == 33736 and r['III-N'] == 5216 and r['SuN'] == 2186 and r['Ostar'] == 146 and r['N'] == 2178
assert lib20.count(B, 945) == 184756 + 33736; print('   the same total by lib20.count: %d (asserted)' % (184756 + 33736))
# first report, E1: Y and Z constant
T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
B = [(9 * c) % 405 for c in T12] + [1] * 4 + [2] * 4; r = p20.pieces(B, 405); show('first report E1, 9 x (T12) on Z_405, Y = 1 four times, Z = 2 four times', r, K)
assert r['III'] == 5544 and r['III-N'] == 5256 and r['Ostar'] == 146
B = [(3 * c) % 135 for c in T12] + [1] * 4 + [2] * 4; r = p20.pieces(B, 135); show('first report E1, 3 x (T12) on Z_135, Y = 1 four times, Z = 2 four times', r, K)
assert r['III'] == 5256 and r['III-N'] == 5256 and r['Ostar'] == 146
# first report, E2: seven classes of twelve
CL = [('T12', 45, T12), ('the referee\'s, (3,3,2,2,2) at 5', 45, [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38]),
      ('S4', 225, [65, 95, 110, 121, 155, 161, 166, 171, 176, 200, 206, 216]), ('S5', 225, [45, 65, 110, 116, 121, 131, 155, 161, 171, 176, 200, 220]),
      ('S1', 315, [5, 49, 63, 65, 155, 161, 189, 200, 230, 238, 287, 290]), ('S2', 315, [5, 49, 65, 90, 98, 155, 189, 200, 265, 266, 287, 290]),
      ('S3', 315, [40, 65, 77, 90, 98, 155, 180, 200, 224, 265, 266, 290])]
for name, n, X in CL:
    j, cls = p20.split3(X, n); s = tuple(len(c) for c in cls); o = int(p20.Ostar(X, n).sum()); npr = int(p20.Nprime(X, n).sum()); bad = lib20.count(X, n)
    print('first report E2, class %s on Z_%d: 3-split %s, |O*| = %d, |N\'| = %d, bad signings %d; classes modulo 5 %s' % (name, n, s, o, npr, bad, lib20.classes(X, 5)), flush=True)
    assert o == 146 and s == (8, 2, 2) and bad == (1078 if name == 'T12' else 1070) and npr == (8 if name == 'T12' else 0)
# first report, E5: sixteen elements, 3-split (12,2,2)
B = [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133]; r = p20.pieces(B, 135, check=False)
show('first report E5, sixteen elements on Z_135', r, ('split', 'bad', 'out', 'E', 'S', 'N', 'III', 'III-N', 'S-N', 'SuN'))
assert r['split'] == (12, 2, 2) and r['bad'] == 15174 and r['out'] == 2304 and r['III-N'] == 584 and r['N'] == 120
assert lib20.count(B, 135) == 15174
# second report: N_5 empty with |N'| = 78 (sixteen), and |S'| = 344 with N_5 empty in both unions
A = [2640, 275, 4280, 3280, 2280, 1280, 280, 3570, 1855, 140, 3430, 1715, 1001, 2002, 3003, 4004]; npr = int(p20.Nprime(A, 5005).sum())
n5 = int((p20.bad_sub(A, 5005, [5]) & (p20.full_signs(16).sum(axis=1, dtype=np.int64) != 0)).sum())
print('second report, sixteen elements on Z_5005: |N\'| = %d, signings outside F_0 bad at 5: %d, classes modulo 5: %s' % (npr, n5, lib20.classes(A, 5))); assert npr == 78 and n5 == 0
B = [0, 0, 15, 30, 45, 60, 75, 90, 21, 42, 63, 84, 70, 70, 70, 70, 35, 35, 35, 35]; r = p20.pieces(B, 105); show('second report, (12,4,4) on Z_105 with N_5 empty in both unions', r, K)
assert r['S'] == 344 and r['NAY'] == 70 and r['split'] == (12, 4, 4)
# second row: the other text's multiset with 33456, and the fork's with N_5(A) empty and signings in case 2
K8 = ('out', 'S', 'N', 'III', 'nA', 'n5', 'TX', 'TXp', 'n1', 'n2', 'n3')
B = [135, 135, 650, 650, 1351, 1351, 1627, 1627, 1678, 1678, 1729, 1729, 2655, 2655, 3350, 3350, 3690, 3690, 4320, 4320]; r = analyse(B, 4725)
show('second report change 9, (8,8,4) on Z_4725 (the multiset of the other text on that row)', r, K8)
assert r['out'] == 33456 and r['S'] == 448 and r['III'] == 4512 and r['N'] == 1840 and lib20.count(B, 4725) == 218212
B = [5, 15, 20, 20, 20, 21, 30, 40, 42, 45, 55, 60, 63, 70, 70, 70, 70, 70, 70, 84]; r = analyse(B, 105)
show('second report F3 and change 5, (8,8,4) on Z_105 with N_5(A) empty', r, K8); assert r['n5'] == 0 and r['S'] == 120 and r['n2'] + r['n3'] == 120 and r['nA'] == 70
print('all asserted numbers hold')
