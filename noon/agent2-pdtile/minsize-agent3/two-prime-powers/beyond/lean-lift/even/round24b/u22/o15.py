"""U22: test of Statement 1 (Fact O15): a signing of fifteen elements that is bad at some m >= 1 all of whose primes are at
least 7 has sum +-7, +-11 or +-13.  Exact sets of bad signings by cnt22.bad_sets (N22's counter).  Multisets of fifteen
elements on moduli made of 7, 11, 13: planned ones (the structures of the proof, with residues changed at random) and
structures at random.  ASSERTED for every multiset and every divisor d > 1 of the modulus: every signing bad at d has
|sum| in {7, 11, 13}; no signing of fifteen elements has sum 0, so nothing else is to assert.
usage: o15.py SEED SECONDS"""
import sys, time
import numpy as np
from collections import Counter
import cnt22
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = np.random.default_rng(seed)
M = 15; h1 = (M - 1) // 2; h2 = M - 1 - h1
def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m_ = n // q; x += r * m_ * pow(m_, -1, q)
    return x % n
SIZ = {7: [(3, 3, 3, 3, 1, 1, 1), (9, 1, 1, 1, 1, 1, 1), (5, 5, 1, 1, 1, 1, 1), (3, 3, 2, 2, 2, 2, 1), (13, 2), (15,), (8, 7), (7, 1, 1, 1, 1, 1, 1, 2), (3, 2, 2, 2, 2, 2, 2),
           (5, 3, 3, 1, 1, 1, 1), (11, 4), (9, 6), (1, 1, 1, 1, 1, 1, 1, 8), (3, 1, 1, 1, 1, 1, 1, 6)],
       11: [(5,) + (1,) * 10, (3, 3) + (1,) * 9, (1,) * 11 + (4,), (3,) + (1,) * 10 + (2,), (15,), (13, 2), (8, 7), (4, 2) + (1,) * 9, (11, 4)],
       13: [(3,) + (1,) * 12, (1,) * 13 + (2,), (15,), (13, 2), (8, 7), (2, 2) + (1,) * 11]}
def col(p, q):
    sizes = SIZ[p][int(rng.integers(0, len(SIZ[p])))]
    lab = list(rng.permutation(p))[:len(sizes)] if len(sizes) <= p else list(range(p)) + [0] * (len(sizes) - p)
    c = []
    for t, x in enumerate(sizes): c += [int(lab[t])] * x
    mode = int(rng.integers(0, 4))
    if mode == 1: c = c[::-1]
    elif mode == 2: c = [c[i] for i in rng.permutation(M)]
    if q > p:   # a second level: keep classes together or part them
        out = []
        for e in range(M):
            r = rng.random(); out.append(c[e] + p * (0 if r < 0.6 else int(rng.integers(0, p))))
        c = out
        if len(sizes) > p:   # part the extra class from the first at the second level
            c = [c[e] + (p if e >= M - sizes[-1] and mode == 0 else 0) for e in range(M)]
            c = [x % q for x in c]
    return c
PLANNED = [([13, 7], [[0, 0, 0] + list(range(1, 13)), [0, 1, 1] + [0] * 12]),                      # (3,1^12) at 13, the four derived elements two pairs modulo 7
           ([11, 7], [[0] * 5 + list(range(1, 11)), [0, 1, 1, 2, 2] + [0] * 10]),                  # (5,1^10) at 11, the six derived elements three pairs modulo 7
           ([11, 7], [[0, 0, 0, 1, 1, 1] + list(range(2, 11)), [0, 1, 1, 0, 2, 2] + [0] * 9]),     # (3,3,1^9) at 11
           ([13, 11], [[0, 0, 0] + list(range(1, 13)), [0, 1, 1] + [0] * 12]),
           ([7], [[0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 5, 6]]),
           ([49], [[7 * e for e in range(7)] + [1, 1, 2, 2, 3, 3, 4, 4]])]
MODS = [[7, 11], [7, 13], [11, 13], [7, 11, 13], [49, 11], [49, 13], [7, 121], [7, 169], [49], [343], [121], [169], [121, 13]]
st = Counter(); sums = Counter(); t0 = time.time()
while time.time() - t0 < secs:
    if rng.random() < 0.4:
        mods, cols = PLANNED[int(rng.integers(0, len(PLANNED)))]; cols = [list(c) for c in cols]
    else:
        mods = MODS[int(rng.integers(0, len(MODS)))]
        cols = [col([p for p in (7, 11, 13) if q % p == 0][0], q) for q in mods]
    n = 1
    for q in mods: n *= q
    A = [crt([cols[j][e] for j in range(len(mods))], mods) for e in range(M)]
    for _ in range(int(rng.integers(0, 3))):
        e = int(rng.integers(0, M)); A[e] = int(rng.integers(0, n)) if rng.random() < 0.3 else A[int(rng.integers(0, M))]
    bs = cnt22.bad_sets(A, n); st['multisets'] += 1; hit = False
    assert not bs[1].any()
    for d in bs:
        if d == 1: continue
        sel = np.nonzero(bs[d].ravel())[0]
        if len(sel) == 0: continue
        hit = True
        I = sel >> h2; J = sel & ((1 << h2) - 1)
        sm = np.abs(cnt22.sign_rows(M, h1, I, J).sum(axis=1))
        assert np.isin(sm, (7, 11, 13)).all(), ('Fact O15', A, n, d, sorted(set(sm.tolist())))
        pr = tuple(p for p, q in cnt22.ppfac(d))
        for s_ in set(sm.tolist()): sums[(pr, int(s_))] += 2 * int((sm == s_).sum())
    st['multisets with a bad signing'] += int(hit)
print('o15 seed %d: %.0f s; multisets: %d; with a bad signing: %d' % (seed, time.time() - t0, st['multisets'], st['multisets with a bad signing']))
print('  (primes of the divisor, |sum|): signings met (a signing is counted once for every divisor at which it is bad)')
for key in sorted(sums, key=str): print('    %s: %d' % (key, sums[key]))
print('no assertion failed')
