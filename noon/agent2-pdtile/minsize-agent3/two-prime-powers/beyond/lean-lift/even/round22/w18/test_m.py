"""W18, Lemma M: twelve elements; ASSERTED for every multiset: a signing of N' (bad at some e > 1 prime to 3, sum not 0) is bad at
5^(i_1) (i_1 the first live level of 5; none bad there if 5 has no live level) exactly if it has eleven equal signs;
a signing of N' that is not bad at 5^(i_1) has sum +-2 or +-12; and the signings of N' of sum +2 (of sum -2) are at most three, any\ntwo of which differ at exactly two elements (Lemma M (c)).
Multisets on Z_M (M prime to 3): residues from small pools, and a built family (one full group (6,1^6) of 7 whose six single
elements are congruent modulo 5, the six others spread modulo 5) to meet signings bad at 35 and not at 5.
usage: test_m.py M SECONDS SEED"""
import sys, time
import numpy as np
from collections import Counter
import w18lib
lib = w18lib.lib18
m, secs, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
pp = [q for p, q in lib.ppfac(m)]
A = lib.signs(12); sm = np.abs(A.sum(axis=1, dtype=np.int64))
divs = [d for d in lib.divisors(m) if d > 1]
def first_live_5(U):
    k = 1
    while m % (5 ** k) == 0:
        groups = {}
        for u in U: groups.setdefault(u % (5 ** (k - 1)), set()).add(u % (5 ** k))
        if any(len(s) == 5 for s in groups.values()): return k
        k += 1
    return None
def crt(rs):
    v = 0; M = 1
    for r, q in zip(rs, pp):
        while v % q != r % q: v += M
        M *= q
    return v % M
t0 = time.time(); cnt = Counter()
while time.time() - t0 < secs:
    res = {}
    built = rng.random() < 0.3 and m % 35 == 0
    for q in pp:
        if built and q % 7 == 0:
            r7 = [0] * 6 + [1, 2, 3, 4, 5, 6]; res[q] = [r + 7 * int(rng.integers(q // 7)) * 0 for r in r7]
        elif built and q % 5 == 0:
            k = int(rng.integers(3))
            first = [[0, 0, 1, 2, 3, 4], [0, 1, 1, 2, 3, 4], [0, 0, 0, 1, 2, 3]][k]
            res[q] = [int(x) for x in rng.permutation(first)] + [0] * 6
        else:
            pool = [int(v) for v in rng.integers(0, q, size=int(rng.integers(2, 8)))]
            res[q] = [pool[int(rng.integers(len(pool)))] for _ in range(12)]
    U = [crt([res[q][i] for q in pp]) for i in range(12)]
    bad = {d: lib.bad_at(U, d, A) for d in divs}
    F0 = lib.bad_at(U, 1, A)
    N = np.zeros(len(A), dtype=bool)
    for d in divs: N |= bad[d]
    Np = N & ~F0
    i1 = first_live_5(U)
    N5 = (bad[5 ** i1] & ~F0) if i1 else np.zeros(len(A), dtype=bool)
    eleven = Np & (sm == 10)
    assert not (eleven & ~N5).any() and not (N5 & (sm != 10)).any(), (U, m)
    cnt['multisets'] += 1
    n5 = 2 * int(N5.sum()); n7 = 2 * int((Np & ~N5).sum())
    if n5: cnt["with a signing of N' bad at 5^(i_1) (all of them with eleven equal signs: asserted)"] += 1
    if n7:
        cnt["with a signing of N' not bad at 5^(i_1) (none of them with eleven equal signs: asserted)"] += 1
        for sv in np.unique(sm[Np & ~N5]): cnt['a sum of such a signing: +-%d' % int(sv)] += 1
        assert all(int(sv) in (2, 12) for sv in np.unique(sm[Np & ~N5])), (U, m)      # Lemma M': sum +-2 or +-12
        cnt['largest number of such signings'] = max(cnt['largest number of such signings'], n7)
    # the shape of the signings of sum +2 (and of sum -2): at most three, any two of them differ at exactly two elements
    for sgn in (1, -1):
        rows = A[Np & (A.sum(axis=1, dtype=np.int64) == 2 * sgn)]
        assert len(rows) <= 3, (U, m)
        for a in range(len(rows)):
            for b in range(a + 1, len(rows)):
                assert int((rows[a] != rows[b]).sum()) == 2, (U, m)
        if len(rows) >= 2: cnt['with two or three signings of one sum +-2 (any two differ at two elements: asserted)'] += 1
    if n5 and n7: cnt['with both kinds'] += 1
print('modulus', m, 'seed', seed, 'seconds %.0f' % (time.time() - t0), '; no assertion failed')
for k, v in cnt.items(): print('  ', k, ':', v)
