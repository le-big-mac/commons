# Referee's own exact count for a multiset of twelve PAIRS (24 elements) on Z_n, from the definition:
# a signing gives each pair the coefficient c in {-1, 0, 1} (weight 2 for c = 0), and it is bad at d iff
# sum_b 2 c_b zeta_d^b = 0. The 3^12 coefficient rows are met in two halves of 3^6, exactly (integer vectors
# in the tensor basis of Z[zeta_d]). Pieces: E, S', III outside F_0 and N', N'(B).
# usage: mm24.py N b1 ... b12
import sys, itertools
import numpy as np
from reflib import factor, divisors, v3, elem_vec

def colmat(B, d):
    fd = sorted(factor(d).items())
    m = len(B)
    cols = {}
    for i, b in enumerate(B):
        for ix, c in elem_vec(b, d, fd):
            v = cols.get(ix)
            if v is None:
                v = [0] * m
                cols[ix] = v
            v[i] += c
    uniq = set(tuple(v) for v in cols.values())
    uniq.discard(tuple([0] * m))
    return np.array(sorted(uniq), dtype=np.int64).T.reshape(m, len(uniq))

def analyse(n, P, quiet=False):
    pass
    P = [int(x) % n for x in P]
    assert len(P) == 12
    C6 = np.array(list(itertools.product((-1, 0, 1), repeat=6)), dtype=np.int64)   # 729 x 6
    w6 = 2 ** (C6 == 0).sum(axis=1)
    W = w6[:, None] * w6[None, :]
    assert int(W.sum()) == 2 ** 24
    s6 = C6.sum(axis=1)
    tot = 2 * (s6[:, None] + s6[None, :])          # the sum of the signing of 24 elements
    nz = tot != 0
    K = v3(n)
    # the first split
    j0 = None
    for j in range(1, K + 1):
        if len(set(b % 3 ** j for b in P)) > 1:
            j0 = j
            break
    cl = {}
    for i, b in enumerate(P):
        cl.setdefault(b % 3 ** j0, []).append(i)
    classes = sorted(cl.values(), key=lambda c: -len(c))
    print("Z_%d, pairs at %s" % (n, P))
    print("   first split at level %d: sizes %s (elements)" % (j0, [2 * len(c) for c in classes]))
    def csum(c):
        a = np.zeros(729, dtype=np.int64); b = np.zeros(729, dtype=np.int64)
        for i in c:
            if i < 6: a += C6[:, i]
            else: b += C6[:, i - 6]
        return 2 * (a[:, None] + b[None, :])
    cs = [csum(c) for c in classes]
    lev = {}
    import collections
    clause = collections.Counter()
    Nab = {k: np.zeros((729, 729), dtype=bool) for k in ((0, 1), (0, 2), (1, 2))}
    def badmat(Mx):
        if Mx.shape[1] == 0:
            return np.ones((729, 729), dtype=bool)
        V1 = C6 @ Mx[:6]
        V2 = -(C6 @ Mx[6:])
        _, inv = np.unique(np.concatenate([V1, V2]), axis=0, return_inverse=True)
        inv = np.asarray(inv).reshape(-1)
        return inv[:729, None] == inv[None, 729:]
    Nset = np.zeros((729, 729), dtype=bool)   # bad at some e > 1 prime to 3
    anybad = np.zeros((729, 729), dtype=bool)
    first = {}
    seenbad = ~nz.copy()                      # bad at 1
    for d in divisors(n):
        if d == 1:
            continue
        M = colmat(P, d)
        bd = badmat(M)
        v = v3(d)
        if v > j0:
            for c in classes:
                Mc = np.zeros_like(M); Mc[c] = M[c]
                if (bd & ~badmat(Mc)).any(): clause["III: every class bad at d"] += 1
        if v == 0:
            for (a_, b_) in ((0, 1), (0, 2), (1, 2)):
                Mab = np.zeros_like(M); Mab[classes[a_]] = M[classes[a_]]; Mab[classes[b_]] = -M[classes[b_]]
                Nab[(a_, b_)] |= badmat(Mab)
        lev.setdefault(v, np.zeros((729, 729), dtype=bool))
        lev[v] |= bd
        anybad |= bd
        newly = bd & ~seenbad
        if newly.any():
            first[d] = int(W[newly].sum())
        seenbad |= bd
    N = lev.get(0, np.zeros((729, 729), dtype=bool))
    IIall = lev.get(j0, np.zeros((729, 729), dtype=bool))
    for (a_, b_) in ((0, 1), (0, 2), (1, 2)):
        Nab[(a_, b_)] |= (cs[a_] == cs[b_])
        if (IIall & ~Nab[(a_, b_)]).any(): clause["II: (eps|K_a, -eps|K_b) in N(K_a u K_b)"] += 1
    low = np.zeros((729, 729), dtype=bool)
    for v in lev:
        if 0 < v < j0: low |= lev[v]
    if (low & ~(N | ~nz)).any(): clause["bad below the split level: bad at e"] += 1
    lowcount = int(W[low & nz].sum())
    Npr = N & nz
    II = lev.get(j0, np.zeros((729, 729), dtype=bool))
    III = np.zeros((729, 729), dtype=bool)
    for v in lev:
        if v > j0:
            III |= lev[v]
    eqs = np.ones((729, 729), dtype=bool)
    for c in cs[1:]:
        eqs &= (c == cs[0])
    E = eqs & nz
    Sp = II & nz & ~eqs
    IIIo = III & nz & ~Npr
    cnt = lambda A: int(W[A].sum())
    print("   bad signings in all: %d (sum 0: %d); outside F_0: %d" % (cnt(anybad | ~nz), cnt(~nz), cnt(anybad & nz)))
    print("   first bad at (d: signings): %s" % ", ".join("%d: %d" % kv for kv in sorted(first.items())))
    print("   |E| = %d (E inside II: %s); |S'| = %d; |III outside F_0| = %d; |III deg| = |III outside F_0 and N'(B)| = %d; |N'(B)| = %d" % (
        cnt(E), bool((II | ~E).all()), cnt(Sp), cnt(III & nz), cnt(IIIo), cnt(Npr)))
    union = E | Sp | IIIo | Npr
    print("   the cover: Bad minus F_0 inside the union of the four: %s; equal to it: %s; sum of the four: %d" % (
        bool((union | ~(anybad & nz)).all()), bool((union == (anybad & nz)).all()), cnt(E) + cnt(Sp) + cnt(IIIo) + cnt(Npr)))
    print("   overlaps: E and III deg: %d; E and N': %d; S' and III deg: %d; S' and N': %d" % (cnt(E & IIIo), cnt(E & Npr), cnt(Sp & IIIo), cnt(Sp & Npr)))
    print("   clauses of Statement C that failed (name: times): %s; signings outside F_0 bad at a level below the split level: %d" % (dict(clause), lowcount))
    return dict(clausefail=sum(clause.values()), j0=j0, split=tuple(2 * len(c) for c in classes), E=cnt(E), EinII=bool((II | ~E).all()), S=cnt(Sp), IIIo=cnt(IIIo), Np=cnt(Npr),
                cover=bool((union | ~(anybad & nz)).all()), covereq=bool((union == (anybad & nz)).all()), EandIII=cnt(E & IIIo), EandN=cnt(E & Npr),
                out=cnt(anybad & nz))

def crt(r3, q3, rm, m):
    if m == 1:
        return r3
    inv = pow(q3, -1, m)
    return (r3 + q3 * (((rm - r3) * inv) % m)) % (q3 * m)

def rtree(k, K, rng):
    # residues modulo 3^K of k pairs (each residue stands for a pair), a random tree
    if k == 1 or K == 0:
        return [0] * k
    if rng.random() < 0.25:
        return [3 * r for r in rtree(k, K - 1, rng)]
    a = rng.randint(0, k); b = rng.randint(0, k - a); c = k - a - b
    sizes = [a, b, c]; rng.shuffle(sizes)
    res = []
    for d, s in enumerate(sizes):
        if s:
            res.extend(d + 3 * r for r in rtree(s, K - 1, rng))
    return res

def main():
    if sys.argv[1] == "rand":
        import random
        n, count, seed = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        rng = random.Random(seed)
        K = v3(n); q3 = 3 ** K; m = n // q3
        bad = 0; overl = 0; maxE3 = 0; maxEN = 0; mx3 = 0; done = 0; lowlev = 0
        for it in range(count):
            # the first split (12,6,6) at level 1: six pairs in class 0, three in class 1, three in class 2
            # (in two of five multisets at level 2: every residue times 3, so that a level below the split level exists)
            if K >= 3 and rng.random() < 0.4:
                r3 = [3 * (3 * r) for r in rtree(6, K - 2, rng)] + [3 * (1 + 3 * r) for r in rtree(3, K - 2, rng)] + [3 * (2 + 3 * r) for r in rtree(3, K - 2, rng)]
                lowlev += 1
            else:
                r3 = [3 * r for r in rtree(6, K - 1, rng)] + [1 + 3 * r for r in rtree(3, K - 1, rng)] + [2 + 3 * r for r in rtree(3, K - 1, rng)]
            pool = [rng.randrange(m) for _ in range(rng.choice([1, 2, 3, 5]))] if m > 1 else [0]
            P = [crt(a, q3, rng.choice(pool), m) for a in r3]
            r = analyse(n, P)
            done += 1
            ok = (r["split"] == (12, 6, 6) and r["E"] == 392480 and r["EinII"] and r["cover"] and r["covereq"] and r["IIIo"] <= 64096 and r["clausefail"] == 0)
            if not ok:
                bad += 1
                print("   FAIL", P, r)
            if r["EandIII"] > 0: overl += 1
            maxE3 = max(maxE3, r["EandIII"]); maxEN = max(maxEN, r["EandN"]); mx3 = max(mx3, r["IIIo"])
        print("SUMMARY: mode rand, Z_%d, seed %d: %d multisets of twelve pairs with first split (12,6,6), %d of them parted at level 2; failures of (cover as inclusion and as equality, |E| = 392480, E inside II, the three further clauses of Statement C, |III deg| <= 64096): %d" % (n, seed, done, lowlev, bad))
        print("SUMMARY: multisets with a signing of E in III deg: %d; most such signings: %d; most signings of E in N'(B): %d; largest |III deg|: %d" % (overl, maxE3, maxEN, mx3))
    else:
        analyse(int(sys.argv[1]), sys.argv[2:])

main()
