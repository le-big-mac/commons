"""W18, Proposition 5 (a): fourteen elements on Z_M, M = 35 or 245 (no prime 11, one level of 5): ASSERTED for every multiset:
a signing of N' (bad at some e > 1, sum not 0) is bad at 5, or has fourteen equal signs, or has a sum = +-2 modulo 5
(on these moduli a signing of N' that is not bad at 5 lies in N_7c, fourteen equal signs, or in N_7x); and no signing of N' has sum +-6.
Multisets: residues from small pools, and a built family (a subclass of eight of 7 beside six single elements congruent modulo 5).
usage: test_n14.py M SECONDS SEED"""
import sys, time
import numpy as np
from collections import Counter
import w18lib
lib = w18lib.lib18
m, secs, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
assert m in (35, 245)
rng = np.random.default_rng(seed)
pp = [q for p, q in lib.ppfac(m)]
A = lib.signs(14); sm = A.sum(axis=1, dtype=np.int64)
divs = [d for d in lib.divisors(m) if d > 1]
def crt(rs):
    v = 0; M = 1
    for r, q in zip(rs, pp):
        while v % q != r % q: v += M
        M *= q
    return v % M
t0 = time.time(); cnt = Counter()
while time.time() - t0 < secs:
    res = {}
    built = rng.random() < 0.4
    for q in pp:
        if built and q % 7 == 0:
            k = int(rng.integers(3))
            res[q] = ([0] * 8 + [1, 2, 3, 4, 5, 6], [0] * 5 + [1] * 3 + [2, 3, 4, 5, 6, 6], [0] * 7 + [1, 2, 3, 4, 5, 6, 0])[k]
        elif built and q % 5 == 0:
            first = [int(x) for x in rng.integers(0, 5, size=8)] if rng.random() < 0.5 else [0, 0, 0, 0, 1, 2, 3, 4]
            res[q] = first + [0] * 6
        else:
            pool = [int(v) for v in rng.integers(0, q, size=int(rng.integers(2, 8)))]
            res[q] = [pool[int(rng.integers(len(pool)))] for _ in range(14)]
    U = [crt([res[q][i] for q in pp]) for i in range(14)]
    bad = {d: lib.bad_at(U, d, A) for d in divs}
    F0 = lib.bad_at(U, 1, A)
    N = np.zeros(len(A), dtype=bool)
    for d in divs: N |= bad[d]
    Np = N & ~F0
    rest = Np & ~bad[5] & (np.abs(sm) != 14)
    r5 = np.abs(sm[rest]) % 5
    assert np.all((r5 == 2) | (r5 == 3)), (U, m)
    assert not (Np & (np.abs(sm) == 6)).any(), (U, m)
    cnt['multisets'] += 1
    if rest.any():
        cnt["with a signing of N' that is not bad at 5 and does not have fourteen equal signs"] += 1
        for v in np.unique(np.abs(sm[rest])): cnt['a sum of such a signing: +-%d' % int(v)] += 1
        cnt['largest number of such signings'] = max(cnt['largest number of such signings'], 2 * int(rest.sum()))
print('modulus', m, 'seed', seed, 'seconds %.0f' % (time.time() - t0), '; no assertion failed')
for k, v in cnt.items(): print('  ', k, ':', v)
