# Referee's enumeration over ALL placements of the classes of 17 and 19, on the cores computed by rfcore.py.
# X(chi) >= X0(chi) + 2 e17 + 2 e19 when the sets of 17 and 19 are disjoint from the core (asserted here for every placement):
#   e17 = #{eps in F_17(0) u F_17({3,5}) : chi.eps in the core}, e19 = #{eps in F_19(0) : chi.eps in the core}.
import sys, itertools, time
import numpy as np
import rf23 as r

N, ALL = r.N, r.ALL
S3, S5, S7, Y0, K = r.S3, r.S5, r.S7, r.Y0, r.K
Y = S7 + [Y0]
t0 = time.time()


def load(a):
    A0 = np.unpackbits(np.load('core%d-A.npy' % a))[:N].astype(bool)
    X0 = np.load('core%d-X.npy' % a).astype(np.int64)
    return A0, X0


def cands(X0, below):
    inner = np.ones(N, dtype=bool)
    inner[0] = inner[ALL] = False
    return [int(c) for c in np.flatnonzero(inner & (X0 < below))], int(X0[inner].min())


Zs = [x for x in range(23) if x not in S3 + S5]
all5 = [list(T) for T in itertools.combinations(range(23), 5)]
h = lambda T: len([x for x in T if x in Y])
s3in = lambda T: (0 in T) and (1 in T)
T_x = [T for T in all5 if not s3in(T) and h(T) <= 1]          # allowed by (x)
T_s3 = [T for T in all5 if s3in(T) and h(T) <= 1]              # S_3 in T_19, h <= 1
T_h2 = [T for T in all5 if not s3in(T) and h(T) == 2]          # h = 2, S_3 not in T_19
print('placements: %d seventh elements of T_17; classes T_19: %d allowed by (x), %d with S_3 inside and h <= 1, %d with h = 2 and S_3 not inside' % (len(Zs), len(T_x), len(T_s3), len(T_h2)), flush=True)
N17 = {z: np.array(sum(r.f17_sets(z), []), dtype=np.int64) for z in Zs}


def n19(Ts):
    return np.array([r.f19_set(T) for T in Ts], dtype=np.int64)


def run(a, name, Ts, below, expect_core_hits=0):
    A0, X0 = load(a)
    cand, least0 = cands(X0, below)
    N19 = n19(Ts)
    hits = A0[N19].sum(axis=1)
    assert (hits == expect_core_hits).all(), (name, np.unique(hits))
    if expect_core_hits == 2:
        # the two core signings among the twenty of F_19(0) are a signing and its negative
        for row in N19[:]:
            w = row[A0[row]]
            assert len(w) == 2 and int(w[0]) ^ int(w[1]) == ALL
    for z in Zs:
        assert not A0[N17[z]].any()
    mS3 = r.mask(S3)
    lbmin = None
    n8 = 0
    ntr = 0
    worst = None
    for c in cand:
        # eps in F_19(0), not in the core and not in F_17({3,5}) (no double count), chi.eps in the core and not in F_19(0) itself
        img = N19 ^ c
        inrow = (img[:, :, None] == N19[:, None, :]).any(axis=2)
        e19 = (A0[img] & ~inrow & ~A0[N19] & (N19 != mS3) & (N19 != (ALL ^ mS3))).sum(axis=1)
        for z in Zs:
            e17 = int(A0[N17[z] ^ c].sum())
            lb = int(X0[c]) + 2 * e17 + 2 * e19
            m = int(lb.min())
            ntr += len(Ts)
            if lbmin is None or m < lbmin:
                lbmin = m
                ti = int(lb.argmin())
                worst = (c, z, Ts[ti], int(X0[c]), e17, int(e19[ti]))
    print('core a=%d, %s: least X0 over all patterns that are not constant %d; patterns with X0 < %d: %d; (pattern, z, T_19) triples: %d; the sets of 17 and 19 meet the core in %d signings in every placement (asserted); least of X0 + 2 e17 + 2 e19 over the triples: %s; %.0f s' % (
        a, name, least0, below, len(cand), ntr, expect_core_hits, lbmin, time.time() - t0), flush=True)
    if worst:
        c, z, T, x0, e17, e19 = worst
        print('   a least triple: chi moves %s; z = %d (%s); T_19 = %s; X0 %d, e17 %d, e19 %d' % ([r.role(i, []) + ':%d' % i for i in range(23) if (c >> i) & 1] if bin(c).count('1') <= 11 else ['complement of'] + [r.role(i, []) + ':%d' % i for i in range(23) if not (c >> i) & 1], z, r.role(z, []), T, x0, e17, e19), flush=True)


which = sys.argv[1]
if which == 'x':
    # the multisets with 947100: both cores, all placements allowed by (x)
    for a in (0, 1):
        run(a, 'T_19 allowed by (x) [947100]', T_x, 8)
if which == 'w':
    # the multisets with 947098
    run(2, 'T_19 allowed by (x) [947098 by j = 2]', T_x, 8)
    for a in (0, 1):
        run(a, 'S_3 inside T_19, h <= 1 [947098]', T_s3, 8)
        run(a, 'h = 2, S_3 not inside T_19 [947098]', T_h2, 8, expect_core_hits=2)
if which == 'ab':
    # 19 at ((3,3,1^17); 0) with p' = 0: all pairs of classes of three
    tri = [list(T) for T in itertools.combinations(range(23), 3)]
    pairs = []
    for i in range(len(tri)):
        Ta = tri[i]
        sa = set(Ta)
        for j in range(i + 1, len(tri)):
            Tb = tri[j]
            if sa & set(Tb):
                continue
            split = (len(sa & set(S3)) == 1 and len(set(Tb) & set(S3)) == 1)
            if split or h(Ta) * h(Tb) != 0:
                continue
            pairs.append((Ta, Tb))
    P = np.array([r.f19ab_set(Ta, Tb) for Ta, Tb in pairs], dtype=np.int64)
    print('19 at ((3,3,1^17); 0): pairs of classes of three with p\' = 0: %d; signings of F_19(0) in each: %d' % (len(pairs), P.shape[1]), flush=True)
    for a in (0, 1):
        A0, X0 = load(a)
        cand, least0 = cands(X0, 8)
        hits = A0[P].sum(axis=1)
        for z in Zs:
            assert not A0[N17[z]].any()
        lbmin = None
        for c in cand:
            e19 = A0[P ^ c].sum(axis=1)
            for z in Zs:
                e17 = int(A0[N17[z] ^ c].sum())
                m = int(X0[c]) + 2 * e17 + 2 * int(e19.min())
                lbmin = m if lbmin is None else min(lbmin, m)
        print('core a=%d, 19 at ((3,3,1^17); 0), p\' = 0: least X0 %d; pairs whose eighteen signings meet the core: %d (largest meeting %d); least of X0 + 2 e17 + 2 e19 over the patterns with X0 < 8, all z, all pairs: %d; %.0f s' % (
            a, least0, int((hits > 0).sum()), int(hits.max()), lbmin, time.time() - t0), flush=True)
