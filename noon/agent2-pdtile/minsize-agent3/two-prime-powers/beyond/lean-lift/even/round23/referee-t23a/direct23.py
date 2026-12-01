# Referee t23a: the new signings of (e1), (e2), (f1), (f2) held against the BARE definition at twenty-three elements:
# sum_b eps_b X^(b mod d) reduced modulo the cyclotomic polynomial Phi_d, in integers, at the divisor that the statement
# names (13^a 11^b 3^i, or 11^a 3^i); and for random signings, membership in my slice-computed set against the same.
import sys, random
import numpy as np
from ex23 import MS, bad_at
from pred23 import compare2
from gen23 import build, p_spec, ALL, M
from validate import powers_mod

def main(seed, reps):
    rng = random.Random(seed); n_new = 0; n_rand = 0; n_rand_bad = 0; fail = 0
    for rep in range(reps):
        for name in ('e1', 'e2', 'f1', 'f2'):
            perm = rng.sample(ALL, M); sp = {}
            if name == 'e1':
                T = perm[:11]; S13 = perm[11:]; S3 = T[:2]
                sp[13] = ('s', [T] + [[b] for b in S13]); sp[11] = ('s', [S13, T[:2]] + [[b] for b in T[2:]])
            elif name == 'e2':
                T = perm[:10]; T2 = perm[10:12]; S13 = perm[12:]; S3 = T2
                sp[13] = ('s', [T, T2] + [[b] for b in S13]); sp[11] = ('s', [S13 + T2] + [[b] for b in T])
            elif name == 'f1':
                S3 = perm[:2]
                sp[11] = ('s', [('s', [perm[:2]] + [[b] for b in perm[2:12]]), ('s', [[b] for b in perm[12:]])])
            else:
                S3 = perm[:2]
                sp[11] = ('s', [perm[:3]] + [perm[3+2*i:5+2*i] for i in range(10)])
            rem = [b for b in ALL if b not in S3]
            S = {3: sorted(S3), 5: sorted(rng.sample(rem, 4)), 7: sorted(rng.sample(rem, 6))}
            for p in (3, 5, 7): sp[p] = p_spec(p, S[p], rng)
            B = build(sp, rng)
            Dd, X, fails, other, ex = compare2(B)
            assert not fails and name in Dd['notes']
            n, els = B.integers()
            if name in ('e1', 'e2'):
                new = Dd['X'][13]; dexp = ((3, Dd['lev'][3]), (11, B.live_levels(11)[0]), (13, B.live_levels(13)[0]))
            else:
                new = Dd['Z'][11]; dexp = ((3, Dd['lev'][3]), (11, B.live_levels(11)[0]))
            d = 1
            for p, i in dexp: d *= p**i
            V = powers_mod(d)[[b % d for b in els]]
            mine = set(X['per'].get(dexp, np.zeros(0, dtype=np.int32)).tolist())
            def direct(code):
                s = np.array([((code >> j) & 1)*2 - 1 for j in range(M)], dtype=np.int64)
                return bool(((s @ V) == 0).all())
            for code in new.tolist():
                n_new += 1
                if not direct(code) or code not in mine: fail += 1; print('FAIL new', name, n, els, code)
            pool = [rng.randrange(1 << M) for _ in range(150)] + rng.sample(sorted(mine), min(50, len(mine)))
            for code in pool:
                n_rand += 1
                dd = direct(code)
                n_rand_bad += dd
                if dd != (code in mine): fail += 1; print('FAIL membership', name, n, els, code)
    print('direct23: seed', seed, '; new signings held against the bare definition at their divisor:', n_new,
          '; other signings (random, and drawn from my set) compared for membership:', n_rand, 'of them bad:', n_rand_bad, '; failures', fail)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
