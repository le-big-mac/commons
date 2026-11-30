"""R1244, after the second looks: the first referee's multiset under (4,4,4,4,4) with 33832, counted by my programs
(p20.pieces: fast20 over all 2^20 signings, with the assertions of Lemmas III12 and W16 (1); and lib20.count, the second counter)."""
import lib20, p20
B = [114, 114, 217, 217, 312, 312, 465, 465, 568, 568, 621, 621, 695, 695, 699, 699, 876, 876, 938, 938]; n = 945
r = p20.pieces(B, n); tot = lib20.count(B, n)
print('Z_%d %s: first split %s; bad outside F_0 %d = %d (E) + %d (III outside F_0 and N\') + %d (S\' u N\'); |S\'| = %d, |N\'| = %d, |S\' u N\'| = %d; |O*(C)| = %d; classes modulo 5 %s, modulo 7 %s'
      % (n, B, r['split'], r['out'], r['E'], r['III-N'], r['SuN'], r['S'], r['N'], r['SuN'], r['Ostar'], p20.cl(B, 5), p20.cl(B, 7)))
print('by lib20.count: %d bad signings = 184756 + %d' % (tot, tot - 184756))
assert r['split'] == (12, 4, 4) and r['out'] == 33832 and tot == 184756 + 33832 and r['E'] == 26334 and r['III-N'] == 5184 and r['SuN'] == 2314 and r['S'] == 136 and r['N'] == 2178 and r['Ostar'] == 144 and p20.cl(B, 5) == (4, 4, 4, 4, 4)
assert r['out'] <= 33856 and r['S'] <= 160 and r['S'] + r['N'] <= 2338
print('asserted: 33832 = 26334 + 5184 + 2314, |S\'| = 136 and |N\'| = 2178 disjoint, a class of 144, (4,4,4,4,4) at 5; within Lemma S44+ and Theorem R44')
