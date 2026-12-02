# Referee: for each list of seven positive even sizes with sum 24 at 7: the number of signings with seven equal class
# sums other than 0 (the pure part of N' at 7) and the largest value of the formula of s7max.py over the placements of
# the pairs; then the exact count of the multisets built with the best placement of each list whose sum is at least 2064.
import sys, time, random
import numpy as np
import refcore as rc
import placeref as pr
from s7max import s7, evecs, crt
p = pr.p
LISTS7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
def pure7(L):
    t = 0
    for s in range(-12, 13, 2):
        if s == 0: continue
        q = 1
        for a in L: q *= p(a, s)
        t += q
    return t
if __name__ == '__main__':
    t0 = time.time(); n = 467775
    B11 = [21303, 96552, 176915, 199505, 282125, 299376, 306200, 336610, 343630, 390745, 426954, 441051]
    cl = {}
    for b in B11: cl.setdefault(b % 3, []).append(b)
    X, Y, Z = sorted(cl.values(), key=len, reverse=True)
    def total(B):
        bad = np.zeros((4096, 4096), dtype=bool); first = {}
        for d in rc.divisors(n):
            bd = rc.badat(B, d, 12); c = int((bd & ~bad).sum())
            if c: first[d] = c
            bad |= bd
        return int(bad.sum()), first
    rnd = random.Random(11); cand = []
    for L in LISTS7:
        best = (-1, None)
        for kZ in evecs(6, L):
            rest = tuple(u - v for u, v in zip(L, kZ))
            for kY in evecs(8, rest):
                kX = tuple(u - v for u, v in zip(rest, kY))
                v = s7(kX, kY, kZ)
                if v > best[0]: best = (v, (kX, kY, kZ))
        print(L, 'pure part of N\' at 7:', pure7(L), ' largest formula value for S\' at 3^(j_0) 7:', best[0], 'at', best[1], ' sum', pure7(L) + best[0]); sys.stdout.flush()
        cand.append((pure7(L) + best[0], L, best[1]))
    for tot, L, (kX, kY, kZ) in sorted(cand, reverse=True)[:3]:
        if time.time() - t0 > 200: break
        for rep in range(2):
            xs = X[:]; ys = Y[:]; zs = Z[:]; rnd.shuffle(xs); rnd.shuffle(ys); rnd.shuffle(zs); B = []
            for c in range(7):
                for _ in range(kX[c] // 2): b = xs.pop(); B += [crt((b % (n // 7), c), (n // 7, 7))] * 2
                for _ in range(kY[c] // 2): b = ys.pop(); B += [crt((b % (n // 7), c), (n // 7, 7))] * 2
                for _ in range(kZ[c] // 2): b = zs.pop(); B += [crt((b % (n // 7), c), (n // 7, 7))] * 2
            t, first = total(B)
            print('  built', L, kX, kY, kZ, 'total', t, '(%+d against 3192508)' % (t - 3192508), {d: c for d, c in first.items() if d % 7 == 0}, sorted(B)); sys.stdout.flush()
    print('%.0f s' % (time.time() - t0))
