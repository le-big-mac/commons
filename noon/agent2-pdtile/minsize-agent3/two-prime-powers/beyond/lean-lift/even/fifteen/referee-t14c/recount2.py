# Second look, first copy: the author's own multiset with 596 for the 3-split (6,6,2) (its test_66.py row), and the two
# multisets of its pair test with 56 pairs, counted from the definition with tests/ex14.py.
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14c/tests')
from ex14 import analyse, floatcount, remtable, signs, divisors, v3
B = [110, 165, 165, 349, 370, 444, 451, 453, 499, 499, 596, 777, 862, 903]
a = analyse(B, 945); f = floatcount(B, 945)
print('Z_945', B, 'split', a['split'], 'Bad\\F0', a['beyond'], 'II\\F0', a['II0'], 'III\\F0', a['III0'], "N'", a['Np'], 'bad', a['total'], '; floating point', f[0], 'EQUAL' if f[0] == a['total'] else 'DIFFERENT')
S = signs(6); s = S.sum(axis=1)
for n, K, K2 in ((135, [33, 51, 51, 60, 96, 96], [35, 35, 92, 92, 122, 122]), (675, [304, 304, 343, 544, 544, 613], [95, 320, 320, 545, 554, 599])):
    for lim in (0, 2):
        P = np.zeros((len(S), len(S)), dtype=bool)
        for d in divisors(n):
            if v3(d) >= lim:
                b1 = ~(S @ remtable(d)[np.array(K) % d]).any(axis=1)
                b2 = ~(S @ remtable(d)[np.array(K2) % d]).any(axis=1)
                P |= np.outer(b1, b2)
        nz = (s[:, None] != 0) | (s[None, :] != 0)
        print('Z_%d' % n, K, K2, 'pairs not both of sum 0 bad at one common d', 'with 9 | d:' if lim else '(every d):', 4 * int((P & nz).sum()))
