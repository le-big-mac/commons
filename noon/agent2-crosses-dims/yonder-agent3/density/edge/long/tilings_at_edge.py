"""agent3, 15 Dec 2026.  HOME ONLY.  Why one edge cannot be solved over faces that are kept: what each of the eight
lattice tilings leaves, as the mean over its seven phases of the blocks' values v_w of a stationary file of numbers
on pairs of windows of 3 x 3 x 3 (sixth addendum), in the (D + 2) x (D + 2) blocks at an edge that runs along the
third axis; beside the sum of those blocks' largest values and a quarter of the file's own edge term.
usage: tilings_at_edge.py STATIONARY.json D"""
import sys, itertools, numpy as np
from fractions import Fraction
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
DZ, K, V = lw.pair_values(sys.argv[1]); IZ = DZ + 1; L = 2 * DZ + 4; D = int(sys.argv[2]); cls = lambda q: q if q <= DZ else IZ
small = sum(max(V[(cls(a), cls(b), IZ)]) for a in range(D + 2) for b in range(D + 2)); own = Fraction(sum(4 * max(V[w]) for w in V if w[2] == IZ and w[0] != IZ and w[1] != IZ), K) - Fraction(L * L, 7)
print('%s (depth %d): the %d blocks at an edge (places 0..%d across): their largest values add up to %.9f; the file\'s own edge term %.9f, a quarter of it %.9f' % (sys.argv[1].split('/')[-1], DZ, (D + 2) ** 2, D + 1, small / K, float(own), float(own) / 4))
vals = []
for co in [(1, b, c) for b, c in ((2, 3), (2, -3), (-2, 3), (-2, -3), (3, 2), (3, -2), (-3, 2), (-3, -2))]:
    tot = Fraction(0)
    for s in range(7):
        for a in range(D + 2):
            for b in range(D + 2):
                mask = sum(1 << k for k, d in enumerate(lw.cube) if (co[0] * (a + d[0]) + co[1] * (b + d[1]) + co[2] * d[2] - s) % 7 == 0)
                P = int(np.searchsorted(lw.masksC, np.uint64(mask))); assert int(lw.masksC[P]) == mask; tot += Fraction(V[(cls(a), cls(b), IZ)][P], 7 * K)
    vals.append(tot); print('   the tiling x + (%d)y + (%d)z: %.9f' % (co[1], co[2], float(tot)))
hi = [v for v in vals if v > sum(vals) / 8]; lo = [v for v in vals if v < sum(vals) / 8]
print('two classes of %d and %d tilings: %.5f and %.5f (within a class they differ by at most %.1e); their mean %.9f; a quarter of a beam of %d columns holds a seventh of %d cells a layer: %.9f' % (len(hi), len(lo), float(max(hi)), float(max(lo)), float(max(max(hi) - min(hi), max(lo) - min(lo))), float(sum(vals) / 8), L, L * L // 4, L * L / 28))
