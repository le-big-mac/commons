"""R1084: my criterion (r1084lib.bad_at) against the counter exactn.py, on random multisets; and Pi(X, Y) of the built
multisets of build2.py against |III minus (F_0 u N')| / 6 as pieces22.py counts it."""
import sys, random
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn, r1084lib as L, build2
rng = random.Random(5)
nchk = 0
for n in (81, 135, 243, 405, 945, 1215, 35, 105, 315, 225, 441):
    for t in range(12):
        m = rng.choice([6, 8, 10])
        sup = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4, 6]))]
        B = [rng.choice(sup) for _ in range(m)]
        S = exactn.Signings(m)
        for d in L.divisors(n):
            a = np.zeros(1 << m, dtype=bool); a[S.bad_at(B, d)] = True
            assert (a == L.bad_at(B, d)).all(), (n, B, d)
            nchk += 1
print('criterion against exactn: %d (multiset, divisor) cases, no difference' % nchk)
for name, kw, want in [('jX=2 < j6=3 < jY=5', dict(jX=2, j6=3, jY=5), 17496), ('jX=2 < jY=3 < j6=4', dict(jX=2, j6=4, jY=3), 17592),
                 ('jY=2 < jX=3 < j6=4', dict(jX=3, j6=4, jY=2), 17568), ('jY=2 = jX=2 < j6=3', dict(jX=2, j6=3, jY=2), 10032),
                 ('jX=2 < jY=3 = j6=3', dict(jX=2, j6=3, jY=3), 15480)]:
    P = build2.build(**kw)
    X = [p for p in P[:5] for _ in (0, 1)]; Y = [p for p in P[5:9] for _ in (0, 1)]
    k = int(L.pairs(X, Y, 8505).sum())
    print('%s: |Pi(X, Y)| = %d, 6 times it = %d, pieces22 has |III minus (F_0 u N\')| = %d: %s' % (name, k, 6 * k, want, 'equal' if 6 * k == want else 'DIFFERENT'))
