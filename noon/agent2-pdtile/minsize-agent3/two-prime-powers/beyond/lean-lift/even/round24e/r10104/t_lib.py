"""R10104: the two routines for "bad at d" (the dense one of R1084's library, the sparse one of mine) held against each
other and against a third count from the definition with complex numbers (tolerance 1e-9) on random multisets.
usage: t_lib.py seed number"""
import sys, random, cmath
import numpy as np
import r10lib as L
seed, num = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); cnt = 0; tot = 0
for _ in range(num):
    n = rng.choice([45, 81, 105, 135, 225, 315, 405, 525, 675, 735, 945, 1215, 1575, 2205])
    m = rng.choice([4, 6, 8, 10])
    vals = [rng.randrange(n) for _ in range(rng.choice([2, 3, 5, 8, 12]))]
    B = [rng.choice(vals) for _ in range(m)]
    sg = L.signs(m)
    for d in L.divisors(n):
        a = L.bad_at(B, d, sg); b = L.bad_at_sparse(B, d, sg)
        assert (a == b).all(), (n, B, d)
        z = cmath.exp(2j * cmath.pi / d)
        roots = np.array([z ** (x % d) for x in B])
        c = np.abs(sg @ roots) < 1e-9
        assert (a == c).all(), ('complex', n, B, d)
        tot += int(a.sum())
    cnt += 1
print('seed %d: %d multisets (4 to 10 elements, moduli 45 to 2205), every divisor: dense = sparse = the definition with complex numbers (ASSERTED); %d bad (signing, divisor) pairs in all' % (seed, cnt, tot))
