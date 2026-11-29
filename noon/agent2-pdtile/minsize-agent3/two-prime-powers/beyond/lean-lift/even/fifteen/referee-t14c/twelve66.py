# First copy: a twelve-element multiset with 3-split (6,6) built for the pair count 56 (K' in the class 1 modulo 3,
# split (2,2,2) modulo 9, its pairs congruent modulo 27; K in one class modulo 9, split (2,2,2) modulo 27) with classes
# (4,2,2,2,2) modulo 5; counted from the definition (tests/ex14.py), exact and in floating point.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14c/tests')
from ex14 import analyse, floatcount
r27 = [1, 1, 4, 4, 7, 7, 0, 0, 9, 9, 18, 18]
r5 = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
B = sorted((a * 5 * pow(5, -1, 27) + b * 27 * pow(27, -1, 5)) % 135 for a, b in zip(r27, r5))
assert sorted(x % 27 for x in B) == sorted(r27)
a = analyse(B, 135)
f = floatcount(B, 135)
print('twelve elements on Z_135', B)
print('   split', a['split'], 'at level', a['j0'], '; Bad\\F0', a['beyond'], '; II\\F0', a['II0'], '; III\\F0', a['III0'], "; N'", a['Np'], '; bad', a['total'], '; sum 0:', a['f0'],
      '; floating point', f[0], 'EQUAL' if f[0] == a['total'] else 'DIFFERENT')
