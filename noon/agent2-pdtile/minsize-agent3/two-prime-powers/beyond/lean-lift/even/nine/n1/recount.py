"""Recounts asked for after the referees' reports (all signings, "bad at d" from the definition, eng.redmat).
(1) the first referee's nine-element example for its change 1; (2) the second referee's two ten-element multisets."""
import sys
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/signspicture')
from eng import redmat, divisors, values
from test9 import signs, facs, info, split3
def classes(B, q): return tuple(sorted(Counter(b % q for b in B).values(), reverse=True))
# (1)
B = [3, 168, 15, 117, 123, 51, 213, 213, 69]; n = 315; A = signs(9); Bm = np.array(B)
bad = {d: ~np.any(A @ R[Bm % d], axis=1) for d, R, f in info(n)}
allbad = np.zeros(512, dtype=bool)
for d in bad: allbad |= bad[d]
pat, j0 = split3(B, n)
print('nine elements', B, 'on Z_%d' % n)
print('  3-split', pat, 'at level', j0, '; classes modulo 3:', classes(B, 3), '; modulo 9:', classes(B, 9), '; modulo 5:', classes(B, 5), '; modulo 7:', classes(B, 7))
print('  bad signings by divisor:', {d: int(bad[d].sum()) for d in sorted(bad)})
print('  bad in all:', int(allbad.sum()), 'of 512 ; eng.values:', values(B, n)[0].get(0, 0))
print('  bad at 15 is the same set as bad at 5:', bool(np.array_equal(bad[15], bad[5])), '; bad at 21 the same set as bad at 7:', bool(np.array_equal(bad[21], bad[7])))
print('  the three sets bad at 9, 5, 7 are disjoint and are all the bad signings:', int((bad[9] & bad[5]).sum() + (bad[9] & bad[7]).sum() + (bad[5] & bad[7]).sum()) == 0 and bool(np.array_equal(bad[9] | bad[5] | bad[7], allbad)))
print('  bad at a divisor with 3^1 || d or 3^2 || d and 5 | d (15, 45, 105, 315):', {d: int(bad[d].sum()) for d in (15, 45, 105, 315)})
# (2)
A10 = signs(10); F0 = A10.sum(1) == 0
for B, n in (([15, 30, 66, 102, 33, 69, 35, 35, 35, 70], 105), ([36, 27, 18, 9, 10, 40, 25, 20, 5, 35], 45)):
    Bm = np.array(B); pat, j0 = split3(B, n)
    allbad = np.zeros(1024, dtype=bool); Np = allbad.copy(); II = allbad.copy(); III = allbad.copy()
    for d, R, f in info(n):
        bd = ~np.any(A10 @ R[Bm % d], axis=1); allbad |= bd; v3 = f.get(3, 0)
        if d == 1: assert np.array_equal(bd, F0)
        elif v3 == 0: Np |= bd
        elif v3 == j0: II |= bd
        elif v3 > j0: III |= bd
    print('ten elements', B, 'on Z_%d' % n, ': 3-split', pat, 'at level', j0)
    print('  signings of 1024: N\' =', int((Np & ~F0).sum()), '; II \\ F0 =', int((II & ~F0).sum()), '; III \\ F0 =', int((III & ~F0).sum()),
          '; (II u III) \\ F0 =', int(((II | III) & ~F0).sum()), '; Bad \\ F0 =', int((allbad & ~F0).sum()), '; bad in all =', int(allbad.sum()), '; eng.values:', values(B, n)[0].get(0, 0))
