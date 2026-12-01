# Referee t23a: does my comparison see a wrong description?  Planted cases: the description WITHOUT what is new at
# twenty-three ((e): X_13; (f): Z_11 at a level that is not standard) must differ from the exact sets, by exactly the
# signings that (e), (f) name; and a description with (e1)'s signings put on the wrong elements must fail.
import sys, random
import numpy as np
from ex23 import MS, EMPTY, const
from pred23 import compare, describe, exact
from gen23 import build, p_spec, ALL, M

def main(seed, reps):
    rng = random.Random(seed); seen = {}; wrong = 0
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
            D, X, fails = compare(B)
            assert not fails
            if name in ('e1', 'e2'):
                old = D['Zo'][13]                      # the description as at twenty-one: the admissible sets only
                diff = np.setdiff1d(X['Z'][13], old)
                ok = len(diff) == 2 and np.array_equal(diff, D['X'][13]) and len(np.setdiff1d(old, X['Z'][13])) == 0
                # (e1)/(e2) with the two signings on wrong elements: constant on S^13 only (e1) / on S^13 and S_3 (e2)
                if name == 'e1': bogus = np.array(sorted([const(S13, 1), const([b for b in ALL if b not in S13], 1)]), dtype=np.int32)
                else: bogus = np.array(sorted([const(S13 + T2, 1), const(T, 1)]), dtype=np.int32)
                ok = ok and not np.array_equal(np.union1d(old, bogus), X['Z'][13])
            else:
                diff = X['Z'][11]                      # the description as at twenty-one has nothing here
                ok = len(diff) == (4 if name == 'f1' else 2050) and np.array_equal(diff, D['Z'][11])
            seen[name] = seen.get(name, 0) + 1
            if not ok: wrong += 1; print('PLANTED CASE NOT SEEN', name, B.integers())
    print('planted: seed', seed, '; multisets by situation', seen, '; in each the exact set differs from the description without (e), (f) by exactly the signings that (e), (f) name, and a description with (e)\'s signings on wrong elements differs; not so in', wrong)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
