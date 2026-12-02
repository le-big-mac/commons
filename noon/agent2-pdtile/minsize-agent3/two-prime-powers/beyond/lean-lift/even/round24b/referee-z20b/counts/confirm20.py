# confirm20.py -- the counts copy.  A class K of 12, 14 or 16 elements on Z_n, or U of sixteen with 3-split (10,6), is put
# into twenty elements: C = 3K + classes of equal elements (K a class modulo 3 of C on Z_(3n)), or C = U + four equal
# elements in the third class modulo 3; |Z_III(C)| is counted on the twenty elements and held against z |Z(K)|.
# usage: confirm20.py KIND FILE      KIND: c12 (36), c14 (12), c16 (4), p106 (6); FILE holds (n, [b1, b2, ...])
import sys
from zc20 import analyze, show
KIND = sys.argv[1]; n, K = eval(open(sys.argv[2]).read())
rk = analyze(n, K)
if KIND == 'p106':
    cls = sorted(set(b % 3 for b in K)); third = [c for c in (0, 1, 2) if c not in cls][0]
    C = K + [third] * 4; N = n; z = 6; row = (10, 6, 4); num = 4968
else:
    N = 3 * n; C = [3 * b for b in K]
    if KIND == 'c12': C += [1] * 4 + [2] * 4; z = 36; row = (12, 4, 4); num = 5256
    if KIND == 'c14': C += [1] * 4 + [2] * 2; z = 12; row = (14, 4, 2); num = 6960
    if KIND == 'c16': C += [1] * 2 + [2] * 2; z = 4; row = (16, 2, 2); num = 8904
r = analyze(N, C)
print('%s: K on Z_%d: %s: 3-split %s, |Z(K)| = %d, Z(K) in N\'(K): %d' % (KIND, n, sorted(K), rk['split'], rk['Z'], rk['Z_in_Np']))
print('   C on Z_%d: %s: 3-split %s (row %s: %s); |Z_III(C)| = %d; %d |Z(K)| = %d: %s; against the number %d: %s; Z_III(C) in N\'(C): %d; |III minus F_0| = %d, |III minus (F_0 u N\')| = %d; |Z(C)| = %d' % (N, sorted(C), r['split'], row, 'the same' if r['split'] == row else 'DIFFERENT', r['ZIII'], z, z * rk['Z'], 'EQUAL' if r['ZIII'] == z * rk['Z'] else 'DIFFERENT', num, 'ABOVE' if r['ZIII'] > num else 'not above', r['ZIII_in_Np'], r['III_out_F0'], r['III_out_F0_Np'], r['Z']))
