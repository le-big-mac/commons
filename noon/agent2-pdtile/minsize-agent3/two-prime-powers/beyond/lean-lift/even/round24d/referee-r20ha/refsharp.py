"""Referee r20ha: is the bound Q(s, a) + rho of Statement 3 (b) met when A has a class of ten or more?
Both pairs inside one class of a heavy B on Z_5775 = Z_(3*25*7*11): the class of ten or more of A two and two on the second digits
of 5 (the rest of that class on one digit, every other class on one digit, P' as P), B (4,4,4,4,4,2,2) modulo 7 with P u P' a class
of four, B (4, 2^10) modulo 11 with P u P' the class of four.  Every clause of refcount.check is asserted on each.
usage: refsharp.py SEED SECONDS"""
import sys, time
import numpy as np
from refcount import check
from reffam import build, line
from refnum import HEAVY24, less

if __name__ == '__main__':
    seed = int(sys.argv[1]); seconds = float(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); k = 0; nf = 0
    plan = []
    for s in HEAVY24:
        for sa in sorted(set(s), reverse=True):
            if sa >= 4 and max(less(s, s.index(sa))) >= 10: plan.append((s, sa))
    best = {}
    while time.time() - t0 < seconds:
        for (s, sa) in plan:
            if time.time() - t0 >= seconds: break
            C, P, Pp, n = build(rng, s, 'in', sa, five='25ten', seven='rec', eleven='pairs')
            r = check(C, P, Pp, n, 'sharp'); k += 1; nf += len(r['fails'])
            a = r['A']; room = a['bound'] - r['S']
            if (s, sa) not in best or room < best[(s, sa)][0]: best[(s, sa)] = (room, r['S'], a['bound'], a['Q'], a['listA'], a['twice'], C, P, Pp)
            print(line('%s sharp %d' % (str(s).replace(' ', ''), sa), r, C, P, Pp), flush=True)
    for (s, sa), v in sorted(best.items()):
        print('BEST %s class of %d, A %s: |S| = %d, Q = %d, Q + rho = %d, room %d; C = %s P = %s P\' = %s' % (str(s).replace(' ', ''), sa, str(v[4]).replace(' ', ''), v[1], v[3], v[2], v[0], v[6], v[7], v[8]))
    print('END sharp seed %d: multisets counted %d (each over all 16777216 signings, every divisor); failed assertions %d; %.0f s' % (seed, k, nf, time.time() - t0))
