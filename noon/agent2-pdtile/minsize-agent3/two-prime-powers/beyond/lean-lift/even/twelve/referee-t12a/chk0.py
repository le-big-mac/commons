# first checks of the library: the brief's multisets, and a cross-check against floating point on random multisets
import sys, random, cmath, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t12a')
import numpy as np
from rlib import *

B = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
r = analyse(B, 45)
print('Z_45 example: bad', int(r['bad'].sum()), 'F0', int(r['F0'].sum()), "N'", int(r['Np'].sum()), 'split', r['sizes'], r['j0'],
      'II\\F0', int((r['II'] & ~r['F0']).sum()), 'III\\F0', int((r['III'] & ~r['F0']).sum()))
for d, mk in r['masks'].items():
    print('  d', d, 'bad outside F0:', int((mk & ~r['F0']).sum()))
B2 = [48, 132, 172, 180, 180, 186, 219, 225, 230, 234, 266, 298]
r = analyse(B2, 315)
print('Z_315 example: bad', int(r['bad'].sum()), "N'", int(r['Np'].sum()), 'split', r['sizes'], r['j0'],
      'II\\F0', int((r['II'] & ~r['F0']).sum()), 'III\\F0', int((r['III'] & ~r['F0']).sum()))
A10 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
print('ten-element example on Z_45: bad', count_bad(A10, 45))
print('eight {0,0,0,0,1,1,2,2} on Z_3:', count_bad([0, 0, 0, 0, 1, 1, 2, 2], 3), 'of 256')

# cross-check with floating point from the definition (sum at a primitive d-th root), small sizes
rng = random.Random(5)
bad_fp = 0
for trial in range(300):
    n = rng.choice([15, 21, 35, 45, 63, 75, 105, 25, 49, 27])
    m = rng.choice([4, 5, 6, 7, 8])
    B = [rng.randrange(n) for _ in range(m)]
    S = signs(m)
    for d in divisors(n):
        z = cmath.exp(2j * cmath.pi / d)
        vals = np.array([z ** (b % d) for b in B])
        fp = np.abs(S @ vals) < 1e-9
        ex = bad_at(B, d)
        if not (fp == ex).all():
            bad_fp += 1
print('floating-point cross-check: disagreements', bad_fp, 'of 300 multisets (all divisors)')
