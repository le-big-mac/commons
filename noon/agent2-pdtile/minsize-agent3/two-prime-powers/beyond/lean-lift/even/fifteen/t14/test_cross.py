"""T14.  Lemma N14, structure by structure, on Z_1225 = 25 * 49: every structure of 5 that the lemma lists for N_5 (and three
others) is laid at level 2 of 5, every structure of 7 of the cases (A), (B), (C) at level 2 of 7 (the first digits tell the
groups apart, so level 1 is not live), with a random matching of the two, half of the time biased so that the single elements
of the group of 7 fall into one class of 5.  Counted by the hash of the remainders (srch.py's method; any failure is
recounted exactly).  Asserted: N' <= 34; |N_5| is the number of the lemma for the structure; if N_5 is not empty,
N' <= |N_5| + 2 and N' > |N_5| only if fourteen equal signs are bad at 49; if N_5 is empty, N' <= 30.
usage: test_cross.py SEED SECONDS"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from t14lib import analyse
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); nrng = np.random.default_rng(seed)
m = 14; n = 1225
idx = np.arange(1 << (m - 1), dtype=np.int64)
A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
for k, d in enumerate(divs):
    R = eng.redmat(d); vv = nrng.integers(1, 1 << 36, size=R.shape[1], dtype=np.int64); w[:, k] = (R @ vv)[np.arange(n) % d]
c25 = divs.index(25); c49 = divs.index(49); c7 = divs.index(7)
# structures: (name, list of full groups (sizes), list of outside subclasses (sizes), value of |N_5| by the lemma or None)
S5 = [('(2,2,2,2,2)+4', [(2,2,2,2,2)], [(4,)], 12), ('(2,2,2,2,2)+2+2', [(2,2,2,2,2)], [(2,), (2,)], 8), ('(4,2,2,2,2)+2', [(4,2,2,2,2)], [(2,)], 16),
      ('(6,2,2,2,2)', [(6,2,2,2,2)], [], 30), ('(4,4,2,2,2)', [(4,4,2,2,2)], [], 32), ('(1^5)(1^5)+4', [(1,)*5, (1,)*5], [(4,)], 12),
      ('(3,1^4)(1^5)+2', [(3,1,1,1,1), (1,)*5], [(2,)], 12), ('(3,1^4)(3,1^4)', [(3,1,1,1,1), (3,1,1,1,1)], [], 18), ('(5,1^4)(1^5)', [(5,1,1,1,1), (1,)*5], [], 20),
      ('(3,3,1,1,1)(1^5)', [(3,3,1,1,1), (1,)*5], [], 18), ('(10,1,1,1,1)', [(10,1,1,1,1)], [], 0), ('(6,5,1,1,1)', [(6,5,1,1,1)], [], 0), ('(8,2,2,1,1)', [(8,2,2,1,1)], [], 0)]
S7 = [('(1^7)+7', [(1,)*7], [(7,)]), ('(1^7)+5+2', [(1,)*7], [(5,), (2,)]), ('(3,1^6)+5', [(3,) + (1,)*6], [(5,)]), ('(4,1^6)+4', [(4,) + (1,)*6], [(4,)]),
      ('(4,1^6)+2+2', [(4,) + (1,)*6], [(2,), (2,)]), ('(6,1^6)+2', [(6,) + (1,)*6], [(2,)]), ('(8,1^6)', [(8,) + (1,)*6], []), ('(4,3,1^5)+2', [(4,3) + (1,)*5], [(2,)]),
      ('(6,3,1^5)', [(6,3) + (1,)*5], []), ('(5,4,1^5)', [(5,4) + (1,)*5], []), ('(4,3,3,1^4)', [(4,3,3) + (1,)*4], []), ('(1^7)(1^7)', [(1,)*7, (1,)*7], []), ('(2^7)', [(2,)*7], [])]
def cells(p, groups, outside):
    """list of (group, class, is_single_of_a_full_group) for the fourteen elements"""
    out = []
    for g, sizes in enumerate(groups):
        cls = list(range(p)); rng.shuffle(cls)
        for t, size in enumerate(sizes): out += [(g, cls[t], size == 1)] * size
    for t, sub in enumerate(outside): out += [(len(groups), t, False)] * sub[0]     # one group that is not full, one class each
    assert len(out) == m, (groups, outside); return out
t0 = time.time(); done = 0; fails = 0; seen = {}; mxN5 = {}
while time.time() - t0 < secs:
    n5, g5, o5, want = rng.choice(S5); n7, g7, o7 = rng.choice(S7)
    L5 = cells(5, g5, o5); L7 = cells(7, g7, o7)
    if rng.random() < 0.5:
        c0 = rng.choice(L5)[:2]; L5.sort(key=lambda c: (c[:2] != c0, rng.random())); L7.sort(key=lambda c: (not c[2], rng.random()))
        if rng.random() < 0.5:                       # also put a whole larger subclass of 7 next
            pass
    else: rng.shuffle(L5)
    B = []
    for (a, b, _), (c, d, _) in zip(L5, L7):
        r25 = a + 5 * b; r49 = c + 7 * d
        B.append(next(x for x in range(r25, n, 25) if x % 49 == r49))
    h = A @ w[np.array(B)]; z = h == 0; s0 = h[:, 0] != 0
    Np = 2 * int((z[:, 1:].any(axis=1) & s0).sum()); N5 = 2 * int((z[:, c25] & s0).sum()); const7 = bool(z[0, c49] or z[0, c7]); done += 1
    bad = []
    if Np > 34: bad.append("N' %d > 34" % Np)
    if N5 != want: bad.append('N_5 = %d, the lemma says %d' % (N5, want))
    if N5 > 0 and Np > N5 + 2: bad.append("N' %d > N_5 %d + 2" % (Np, N5))
    if N5 > 0 and Np > N5 and not const7: bad.append("N' > N_5 without equal signs bad at 49")
    if N5 == 0 and Np > 30: bad.append("N_5 empty, N' %d > 30" % Np)
    if bad:
        a = analyse(B, n); fails += 1; print('FAILURE', n5, n7, sorted(B), bad, 'exact N prime', a['Np'], flush=True)
    key = (n5, n7); seen[key] = max(seen.get(key, 0), Np - N5)
    mxN5[n5] = max(mxN5.get(n5, 0), N5)
print('seed %d: multisets on Z_1225 %d, failures %d, seconds %.0f; pairs (structure of 5, structure of 7) met: %d of %d' % (seed, done, fails, time.time() - t0, len(seen), len(S5) * len(S7)))
print('   |N_5| met by structure of 5: ' + '; '.join('%s: %d' % (k, mxN5[k]) for k in [s[0] for s in S5] if k in mxN5))
print("   largest N' - |N_5| met, by structure of 7, over the structures of 5 with N_5 not empty: " + '; '.join('%s: %d' % (s7[0], max(seen.get((s5[0], s7[0]), 0) for s5 in S5 if s5[3])) for s7 in S7))
print("   largest N' met, by structure of 7, over the three structures of 5 with N_5 empty: " + '; '.join('%s: %d' % (s7[0], max(seen.get((s5[0], s7[0]), 0) for s5 in S5 if not s5[3])) for s7 in S7))
