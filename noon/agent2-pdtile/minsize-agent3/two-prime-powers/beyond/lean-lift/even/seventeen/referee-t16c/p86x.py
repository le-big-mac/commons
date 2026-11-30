# Referee: Lemma P86 on one modulus, every multiset of eight and every multiset of six that contains 0
# (the set of divisors at which a signing is bad does not change when the multiset is translated), all pairs of patterns, no time cut.
import sys, time, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16c')
import rflib as L
import numpy as np
from collections import Counter
n = int(sys.argv[1]); t0 = time.time()
def pattern(B):
    A = L.analyse(list(B), n, half=False); S = A['S']; sums = S.sum(axis=1)
    ds = sorted(A['bm']); code = np.zeros(len(S), dtype=np.int64)
    for i, d in enumerate(ds):
        code |= (A['bm'][d].astype(np.int64) << i)
    keep = code != 0
    c = Counter(zip(code[keep].tolist(), (sums[keep] == 0).tolist()))
    return tuple(sorted(c.items())), A['sizes'], A['j0']
def with_zero(m):
    for rest in itertools.combinations_with_replacement(range(n), m - 1):
        yield (0,) + rest
PC = {}; PK = {}; nc = nk = 0
for B in with_zero(8):
    p, sp, j = pattern(B); PC.setdefault(p, (B, sp, j)); nc += 1
for B in with_zero(6):
    p, sp, j = pattern(B); PK.setdefault(p, (B, sp, j)); nk += 1
best = (0, None); npairs = 0; fails = 0; bysplit = {}
for pc, (BC, spc, jc) in PC.items():
    for pk, (BK, spk, jk) in PK.items():
        v = 0
        for (m1, z1), c1 in pc:
            for (m2, z2), c2 in pk:
                if (m1 & m2) and not (z1 and z2):
                    v += c1 * c2
        npairs += 1
        key = (spc, spk)
        if v > bysplit.get(key, 0): bysplit[key] = v
        if v > best[0]: best = (v, BC, BK)
        if v > 224:
            fails += 1; print('FAILURE P86', n, BC, BK, v, flush=True)
print('Z_%d: every multiset that contains 0: %d of eight elements, %d of six; distinct patterns %d and %d; all %d pairs of patterns; largest number of pairs of signings %d at %s; failures %d; %.0f s' % (
    n, nc, nk, len(PC), len(PK), npairs, best[0], best[1:], fails, time.time() - t0))
print('  largest by (split of the eight, split of the six):', sorted(bysplit.items(), key=lambda kv: -kv[1])[:8])
