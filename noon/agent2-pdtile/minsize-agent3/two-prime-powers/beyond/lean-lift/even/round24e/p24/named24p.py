"""P24: named pairs of classes and the best multisets known of the rows (16,6,2), (14,8,2), (12,10,2), by exact counts.
usage: named24p.py rows | pairs
rows:  the three multisets of twelve pairs on Z_8505 (twenty-four/recount-ends-1.out): the classes X, Y, Z at the first
       split; the pairs of the lemma for (X, Y) (all common divisors > 1) with the number of their case; the pairs at
       common divisors d with v_3(d) > j_0, twice which is |III \\ F_0| of the multiset (Z is two equal elements: its
       two signings with opposite signs are bad at every d); the whole count by twenty-four/exactmulti.py (exact).
pairs: named classes laid into the top case of each lemma (built by hand, see the list below)."""
import sys
from math import comb
import numpy as np
import libp24 as lib, tlibp24 as tl, lists24p as L, pairs24p as P
import added24p as AD          # ADDED AFTER THE REPORTS
ROWS = {(16, 6, 2): ('p166', [19, 732, 783, 2189, 3169, 3186, 5187, 6240, 6319, 6561, 6810, 8268], 3175892, 44928),
        (14, 8, 2): ('p148', [540, 3178, 3651, 4374, 4401, 5348, 5833, 6807, 7048, 7543, 7779, 7782], 3160508, 41928),
        (12, 10, 2): ('p1210', [5832, 5835, 6, 1243, 1513, 1703, 2679, 3898, 4618, 4620, 5589, 8038], 3152876, 40968)}
def pairs_above(cls, n, j0):
    (divs, T0, s0), (_, T1, s1) = P.tab(cls[0], n), P.tab(cls[1], n)
    hi = np.array([tl.v3(d) > j0 for d in divs])
    M = (T0[hi].astype(np.int32).T @ T1[hi].astype(np.int32)) > 0
    M &= ~((s0 == 0)[:, None] & (s1 == 0)[None, :])
    return int(M.sum())
if sys.argv[1] == 'rows':
    sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
    import exactmulti
    for row, (what, prs, want, wantpairs) in ROWS.items():
        n = 8505; B = sorted(prs + prs); j0, sp, parts = tl.split3(B, n); assert sp == row, (sp, row)
        X, Y, Zc = [[B[i] for i in p] for p in parts]; assert len(set(Zc)) == 1
        cnt = P.count([X, Y], n); cap, word = P.case_cap(what, [X, Y], n); CAP = {'p166': L.P166, 'p148': L.P148, 'p1210': L.P1210}[what]()[0]
        assert cnt <= cap <= CAP
        ab = pairs_above([X, Y], n, j0)
        tot, first = exactmulti.count_multi([(b, 2) for b in prs], n)
        E = sum(comb(row[0], (row[0] + s) // 2) * comb(row[1], (row[1] + s) // 2) for s in (-2, 2))
        rest = tot - comb(24, 12) - E - 2 * ab
        npr = exactmulti.count_multi(sorted(__import__("collections").Counter(b % 35 for b in B).items()), 35)[0] - comb(24, 12)      # N'(B): the bad signings of B reduced modulo 35, less those of sum 0
        SC = {(16, 6, 2): 10880, (14, 8, 2): 16520, (12, 10, 2): 16096}[row]
        print('row %s on Z_%d, pairs at %s: first split at level %d; 3-splits of X and Y: %s, %s' % (row, n, sorted(prs), j0, tl.split3(X, n)[:2], tl.split3(Y, n)[:2]))
        print('   the pairs of the lemma for (X, Y): %d (case "%s", its number %d; the lemma\'s number %d); at common d with v_3(d) > j_0: %d (the map: %d), so |III \\ F_0| = %d' % (cnt, word, cap, CAP, ab, wantpairs, 2 * ab))
        print('   the whole count (exactmulti.py): %d (recount-ends-1.out: %d: %s); outside F_0: %d = E %d + III \\ F_0 %d + the rest %d' % (tot, want, 'EQUAL' if tot == want else 'DIFFERENT', tot - comb(24, 12), E, 2 * ab, rest))
        print('   |N\'(B)| = %d (the count of B modulo 35, less C(24,12)); so at least %d signings of S\' lie outside E, III and N\'(B) (Statement C: |S\'| <= %d; N24: |N\'(B)| <= 30928)' % (npr, rest - npr, SC))
        assert tot == want and ab == wantpairs and npr <= 30928 and rest - npr <= SC
else:
    # named classes in the top cases
    T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]                 # T12's twelve on Z_45: 1078 bad signings, 3-split (8,2,2)
    N10 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]                         # N1's ten on Z_45: 292, 3-split (6,2,2)
    T14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]      # T14's fourteen on Z_945: 4046, 3-split (10,2,2)
    T16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]     # T16's sixteen on Z_945: 15218, (6,6,4)
    def show(what, C, K, n, name):
        cnt = P.count([C, K], n); cap, word = P.case_cap(what, [C, K], n); CAP = {'p166': L.P166, 'p148': L.P148, 'p1210': L.P1210}[what]()[0]
        assert cnt <= cap <= CAP, (name, cnt, cap)
        fC = P.class_facts(C, n); fK = P.class_facts(K, n); lab = AD.extra_checks(what, [C, K], n, P.tab, P.count)
        if lab: name = name + ' [ADDED AFTER THE REPORTS, asserted with its step: ' + lab + ']'
        print('%s: %s, K = %s, on Z_%d: %d pairs; case "%s", its number %d; the lemma\'s number %d; C: level %s, 3-split %s, |O| %d, |N\'| %d, |III| %d; K: level %s, 3-split %s, |O| %d, |N\'| %d, sum 0 from the level on %d' % (what, name, K if len(set(K)) > 1 else "%d equal elements" % len(K), n, cnt, word, cap, CAP, fC[0] if fC[0] < P.INF else None, fC[1], fC[2], fC[3], fC[4], fK[0] if fK[0] < P.INF else None, fK[1], fK[2], fK[3], fK[5]))
    # P166: C = 3*T12 with two pairs in the two other classes modulo 3 (3-split (12,2,2) at level 1); K six elements
    n = 405; C = [3 * x for x in T12] + [1, 1, 2, 2]
    show('p166', C, [0] * 6, n, 'C = 3*(T12\'s twelve) + {1,1,2,2}')
    show('p166', C, [0, 0, 9, 9, 18, 18], n, 'the same C, K = (2,2,2)')
    show('p166', C, [0, 0, 3, 3, 6, 6], n, 'the same C, K = (2,2,2)')
    show('p166', C, [0, 0, 1, 1, 2, 2], n, 'the same C, K = (2,2,2)')
    show('p166', C, [0, 135, 270, 5, 140, 275], n, 'the same C, K = (3,3)')
    show('p166', T16, [0] * 6, 945, 'C = T16\'s sixteen')
    show('p166', T16, [0, 0, 315, 315, 630, 630], 945, 'C = T16\'s sixteen, K = (2,2,2)')
    show('p166', T16, [0, 0, 105, 105, 210, 210], 945, 'C = T16\'s sixteen, K = (2,2,2)')
    show('p166', T16, [0, 0, 35, 35, 70, 70], 945, 'C = T16\'s sixteen, K = (2,2,2)')
    # P148: C = T14's fourteen; K eight
    show('p148', T14, [0] * 8, 945, 'C = T14\'s fourteen')
    show('p148', T14, [0, 0, 0, 0, 315, 315, 630, 630], 945, 'C = T14\'s fourteen, K = (4,2,2)')
    show('p148', T14, [0, 0, 0, 0, 105, 105, 210, 210], 945, 'C = T14\'s fourteen, K = (4,2,2)')
    show('p148', T14, [0, 0, 0, 0, 35, 35, 70, 70], 945, 'C = T14\'s fourteen, K = (4,2,2)')
    show('p148', T14, [0, 0, 0, 0, 0, 0, 35, 35], 945, 'C = T14\'s fourteen, K = (6,2)')
    # P1210: C twelve, K ten
    show('p1210', T12, [0] * 10, 45, 'C = T12\'s twelve')
    show('p1210', [0] * 12, N10, 45, 'C twelve equal elements, K = N1\'s ten')
    show('p1210', [9 * x for x in T12], [9 * x for x in N10], 405, 'C = 9*(T12\'s twelve), K = 9*(N1\'s ten): equal levels')
    show('p1210', [27 * x % 405 for x in T12], [3 * x for x in N10], 405, 'C twelve in one class modulo 27, K = 3*(N1\'s ten): K splits first')
    show('p1210', [3 * x for x in T12], [27 * x % 405 for x in N10], 405, 'C = 3*(T12\'s twelve), K ten in one class modulo 27: C splits first')
    show('p1210', [3 * x for x in T12], [9 * x for x in N10], 405, 'C = 3*(T12\'s twelve), K = 9*(N1\'s ten): C splits first')
    show('p1210', [9 * x for x in T12], [3 * x for x in N10], 405, 'C = 9*(T12\'s twelve), K = 3*(N1\'s ten): K splits first')
    # K in one class modulo the modulus on which C was given, and split at a higher level of 3: every signing of O_C keeps all its partners of sum 0, and the signings of O_K meet the signings of C in which every pair has opposite signs
    show('p166', T16, [0, 0, 945, 945, 1890, 1890], 2835, 'C = T16\'s sixteen read on Z_2835, K (2,2,2) in one class modulo 945')
    show('p148', T14, [0, 0, 0, 0, 945, 945, 1890, 1890], 2835, 'C = T14\'s fourteen read on Z_2835, K (4,2,2) in one class modulo 945')
    show('p1210', T12, [0] * 6 + [45, 45, 90, 90], 405, 'C = T12\'s twelve read on Z_405, K (6,2,2) in one class modulo 45')
    show('p1210', T12, [0] * 6 + [135, 135, 270, 270], 405, 'C = T12\'s twelve read on Z_405, K (6,2,2) in one class modulo 135')
    show('p166', [3 * x for x in T12] + [1, 1, 2, 2], [0, 0, 135, 135, 270, 270], 405, 'C = 3*(T12\'s twelve) + {1,1,2,2} (given on Z_135) read on Z_405, K (2,2,2) in one class modulo 135')
    # ADDED AFTER THE REPORTS: the referees' pairs, recounted (referee p24a: two; referee p24b: three)
    show('p148', [3 * x for x in T14], [0, 0, 0, 0, 35, 35, 70, 70], 2835, 'referee p24a\'s pair: C = three times T14\'s fourteen')
    show('p166', [3 * x for x in T16], [0, 0, 35, 35, 70, 70], 2835, 'referee p24a\'s pair: C = three times T16\'s sixteen')
    show('p1210', [45, 45, 198, 198, 234, 234, 243, 243, 261, 261, 342, 342], [171, 171, 171, 171, 291, 291, 366, 366, 366, 366], 405, 'referee p24b\'s pair, K = (4,4,2) first')
    show('p1210', [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114], [2, 2, 162, 162, 247, 247, 567, 567, 972, 972], 1215, 'referee p24b\'s pair, K = (6,2,2) first')
    show('p1210', [6, 6, 6, 6, 246, 246, 251, 251, 541, 541, 981, 981], [0, 0, 9, 9, 18, 18, 81, 81, 162, 162], 1215, 'referee p24b\'s pair, C = (8,2,2) first')
    # AFTER THE SECOND LOOKS: the referees' two pairs with more, recounted
    show('p1210', [153, 153, 177, 177, 228, 228, 240, 240, 276, 276, 339, 339], [0, 0, 130, 130, 135, 135, 245, 245, 270, 270], 405, 'referee p24a\'s pair of its second look, K = (6,2,2) first')
    show('p148', [500, 500, 870, 870, 937, 937, 1729, 1729, 1846, 1846, 2188, 2188, 2647, 2647], [325, 325, 745, 745, 745, 745, 1480, 1480], 2835, 'referee p24b\'s pair of its second look')
    print('no assertion failed')
