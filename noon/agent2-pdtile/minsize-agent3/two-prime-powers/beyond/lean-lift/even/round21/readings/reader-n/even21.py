"""Reader's recomputation for the even moduli (30 November 2026).  Own program; the sets come from words21.predicted
(the ten sets as section 37 lists them).  For each of the 21 types: the core (the eight sets that do not belong to 17 or
19), its overlap with its twist for every parity pattern (autocorrelation over the group of sign changes, by an exact
integer Walsh-Hadamard transform), the least over the patterns that are not constant; checked directly (by looking the
twisted signings up in the set) for every pattern that moves at most three elements and for 300 random patterns.
usage: even21.py core | full SEED TRIES"""
import random, sys, time
import numpy as np
from words21 import M, N, predicted, build, bigs_of, conditions
from exactn import count


def fwht(a):
    a = a.astype(np.int64).copy()
    h = 1
    while h < a.size:
        v = a.reshape(-1, 2 * h)
        x = v[:, :h].copy(); y = v[:, h:].copy()
        v[:, :h] = x + y
        v[:, h:] = x - y
        h *= 2
    return a


def autocorr(ind):
    F = fwht(ind)
    A = fwht(F * F)
    assert not (A % N).any()
    return A // N


def sets_of(a, b):
    S3 = [0, 1]; S5 = [2, 3, 4, 5]; S7 = list(range(6, 12)); K = list(range(12, 21))
    Y = S7[:a] + K[:5 - a]
    restS7 = S7[a:]; restK = K[5 - a:]
    Z = restS7[:b] + restK[:3 - b]
    assert len(Y) == 5 and len(Z) == 3 and not set(Y) & set(Z)
    return dict(S3=set(S3), S5=set(S5), S7=set(S7), Y=set(Y), Z=set(Z))


def role(L, t):
    r = []
    for k in ('S3', 'S5', 'S7', 'Y', 'Z'):
        if t in L[k]:
            r.append(k)
    return '+'.join(r) if r else 'other'


def describe(L, p):
    moved = [t for t in range(M) if p >> t & 1]
    if len(moved) > M // 2:
        moved = [t for t in range(M) if not p >> t & 1]
    d = {}
    for t in moved:
        d[role(L, t)] = d.get(role(L, t), 0) + 1
    return ', '.join('%d of %s' % (v, k) for k, v in sorted(d.items()))


def core_and_full(L, T17=None, T19=None):
    s = dict(L); s['T11'] = L['S3'] | L['S5'] | L['Y']; s['T13'] = L['S3'] | L['S5'] | L['Z']
    s['T17'] = T17 if T17 is not None else set(range(5)); s['T19'] = T19 if T19 is not None else set(range(3))
    P = predicted(s)
    core = np.zeros(N, dtype=bool); full = np.zeros(N, dtype=bool)
    for name, a in P:
        full |= a
        if name not in ('17', '19'):
            core |= a
    return core, full


idxN = np.arange(N, dtype=np.int64)
mode = sys.argv[1]; t0 = time.time()
if mode == 'core':
    rng = random.Random(7)
    small = [p for p in range(1, N) if bin(p).count('1') <= 3]
    least_all = None; types = 0; direct = 0
    for a in range(6):
        for b in range(4):
            if a + b > 6:
                continue
            types += 1
            L = sets_of(a, b)
            core, full = core_and_full(L)
            n = int(core.sum()); assert n == 248436, n
            ov = autocorr(core)
            assert int(ov[0]) == n and int(ov[N - 1]) == n
            assert (ov == ov[::-1]).all()                       # a pattern and its opposite: the core is closed under -
            inner = ov[1:N - 1]
            m = int(inner.min()); where = np.flatnonzero(inner == m) + 1
            cidx = np.flatnonzero(core)
            for p in small + [rng.randrange(1, N - 1) for _ in range(300)] + [int(where[0])]:
                d = int(np.count_nonzero(core[cidx ^ p])); direct += 1
                assert d == int(ov[p]), (a, b, p, d, int(ov[p]))
            kinds = sorted(set(describe(L, int(p)) for p in where))
            print('type (%d of Y, %d of Z in S7): core %d; least overlap over the patterns that are not constant: %d, at %d patterns (they move, or leave: %s); second least: %d; %.0f s'
                  % (a, b, n, m, len(where), ' | '.join(kinds), int(inner[inner > m].min()), time.time() - t0), flush=True)
            if least_all is None or m < least_all:
                least_all = m
    print('types: %d; the least over all types: %d; direct lookups that agreed with the transform: %d; %.0f s' % (types, least_all, direct, time.time() - t0))
elif mode == 'full':
    rng = random.Random(int(sys.argv[2])); tries = int(sys.argv[3])
    best = None
    for (a, b) in ((3, 3), (4, 2)):
        L = sets_of(a, b)
        for t in range(tries):
            outY = [x for x in range(M) if x not in L['Y']]
            T19 = set(rng.sample(outY, 3)); T17 = set(rng.sample(range(M), 5))
            core, full = core_and_full(L, T17, T19)
            assert int(full.sum()) == 248462
            ov = autocorr(full)
            inner = ov[1:N - 1]; m = int(inner.min()); p = int(np.flatnonzero(inner == m)[0]) + 1
            if best is None or m < best[0]:
                best = (m, a, b, sorted(T17), sorted(T19), p, L)
                print('type (%d, %d), T17 = %s, T19 = %s: the whole bad set (248462) has least overlap %d with its twist (pattern moves %s); a lift would have %d; %.0f s'
                      % (a, b, sorted(T17), sorted(T19), m, describe(L, p), 2 * 248462 - m, time.time() - t0), flush=True)
    m, a, b, T17, T19, p, L = best
    L2 = dict(L); L2['T17'] = set(T17); L2['T19'] = set(T19)
    B, n = build(rng, bigs_of(L2))
    c, s, j, h = conditions(B, n)
    cnt, first, bad = count(B, n)
    print('a multiset of that type on Z_%d: %s; the ten conditions as worded: %s; exact count %d' % (n, B, all(c.values()), cnt))
    lift = []
    for t, x in enumerate(B):
        want = p >> t & 1
        lift.append(x if x % 2 == want else x + n)
    cnt2, first2, bad2 = count(lift, 2 * n)
    tw = bad[idxN ^ p]
    print('its lift to Z_%d by that pattern: %s' % (2 * n, lift))
    print('   exact count on Z_%d: %d of %d (twice 248462 less %d); equal as a set to Bad or twist(Bad): %s; first bad at: %s; %.0f s'
          % (2 * n, cnt2, N, 2 * 248462 - cnt2, bool(((bad | tw) == bad2).all()), ', '.join('%d: %d' % kv for kv in sorted(first2.items())), time.time() - t0))
