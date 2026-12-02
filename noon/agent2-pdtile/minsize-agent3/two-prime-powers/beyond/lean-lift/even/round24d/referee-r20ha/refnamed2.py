"""Referee r20ha: the variations of refnamed.py's mode var17 with P' CROSSWISE modulo 17, modulo 7 or modulo 119 (and straight
modulo the rest), pair by pair, each also with P' moved by one class modulo 5 (Statement 2).
usage: refnamed2.py SECONDS SEED"""
import sys, time, itertools
import numpy as np
from refcount import crt
from refnamed import REF_C, REF_P, run

if __name__ == '__main__':
    seconds = float(sys.argv[1]); seed = int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); stat = [0, 0]
    A = [x % 595 for x in REF_C + REF_P]; m = 595; n = 3 * m
    pairs = list(itertools.combinations(range(22), 2)); rng.shuffle(pairs)
    for (ix, iy) in pairs:
        if time.time() - t0 > seconds: break
        x, y = A[ix], A[iy]; same5 = (x - y) % 5 == 0
        rest = [A[k] for k in range(22) if k not in (ix, iy)]
        C = [crt([0, a], [3, m]) for a in rest]; P = [crt([1, x], [3, m]), crt([1, y], [3, m])]
        for (straight, cross) in ((35, 17), (85, 7), (5, 119)):
            q1 = crt([x % straight, y % cross], [straight, cross]); q2 = crt([y % straight, x % cross], [straight, cross])
            Pp = [crt([2, q1], [3, m]), crt([2, q2], [3, m])]
            run('pair %d,%d straight %d cross %d %s' % (ix, iy, straight, cross, 'P in one class' if same5 else 'P in two classes'), C, P, Pp, n, stat)
            m5 = m // 5; sh = m5 * pow(m5, -1, 5)
            Pp2 = [crt([2, (q1 + sh) % m], [3, m]), crt([2, (q2 + sh) % m], [3, m])]
            run('pair %d,%d straight %d cross %d shifted modulo 5' % (ix, iy, straight, cross), C, P, Pp2, n, stat)
    print('END var17x: multisets counted %d (each over all 16777216 signings, every divisor); failed assertions %d; %.0f s' % (stat[0], stat[1], time.time() - t0))
