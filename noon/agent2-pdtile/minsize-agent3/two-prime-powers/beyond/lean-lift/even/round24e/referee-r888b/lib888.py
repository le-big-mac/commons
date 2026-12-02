# Referee's own counter and formulas for the row (8,8,8).  Written from the definitions of the text.
import itertools, time
from math import comb
from functools import lru_cache
from collections import Counter
import numpy as np

# ------------------------------------------------------------------ formulas of the text
def p(k, s):
    if (k + s) % 2 or abs(s) > k:
        return 0
    return comb(k, (k + s) // 2)

LARGE = {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112}

def lst(k):
    return tuple(sorted(k, reverse=True))

def add(*ks):
    return tuple(sum(t) for t in zip(*ks))

@lru_cache(maxsize=None)
def a_num(kX, kXp):
    best = 0
    ranges = [range(-k, k + 1, 2) for k in kX]
    for sig in itertools.product(*ranges):
        tot = 0
        for u in (1, -1):
            pr = 1
            for c in range(len(kX)):
                pr *= p(kXp[c], 2 * u - sig[c])
                if pr == 0:
                    break
            tot += pr
        best = max(best, tot)
    return best

def Q(kj, kl, km):
    tot = 0
    for u in (1, -1):
        for up in (1, -1):
            pr = 1
            for c in range(len(kj)):
                pr *= sum(p(kj[c], s) * p(kl[c], s - 2 * u) * p(km[c], s - 2 * up) for s in range(-kj[c], kj[c] + 1, 2))
                if pr == 0:
                    break
            tot += pr
    return tot

@lru_cache(maxsize=None)
def _cl(a, b, c, d, dp):
    out = []
    for s in range(-a, a + 1, 2):
        v = p(a, s) * p(b, s - d) * p(c, s - dp)
        if v:
            out.append((s, v))
    return tuple(out)

def s5_formula(k1, k2, k3, full=False):
    # signings with sigma_c(X_1) - sigma_c(X_2) = d and sigma_c(X_1) - sigma_c(X_3) = dp on every class,
    # (d, dp) != (0, 0), total sum other than 0.  d and dp run over everything that the sizes allow.
    m12 = min(x + y for x, y in zip(k1, k2))
    m13 = min(x + y for x, y in zip(k1, k3))
    tot = 0
    used = set()
    for d in range(-m12, m12 + 1):
        for dp in range(-m13, m13 + 1):
            if d == 0 and dp == 0:
                continue
            poly = {0: 1}
            for c in range(len(k1)):
                cl = _cl(k1[c], k2[c], k3[c], d, dp)
                if not cl:
                    poly = {}
                    break
                new = {}
                for S, v in poly.items():
                    for s, w in cl:
                        new[S + s] = new.get(S + s, 0) + v * w
                poly = new
            t = sum(v for S, v in poly.items() if 3 * S - 5 * (d + dp) != 0)
            if t:
                used.add((d, dp))
            tot += t
    return (tot, used) if full else tot

# ------------------------------------------------------------------ exact counter
def factorize(n):
    out = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            k = 0
            while n % q == 0:
                n //= q
                k += 1
            out.append((q, k))
        q += 1
    if n > 1:
        out.append((n, 1))
    return out

def divisors(n):
    ds = [1]
    for q, k in factorize(n):
        ds = [d * q ** j for d in ds for j in range(k + 1)]
    return sorted(ds)

def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k

@lru_cache(maxsize=None)
def _ppvec(q, k, r):
    # coordinates of zeta^r, zeta a primitive q^k-th root of unity, in the basis zeta^j, 0 <= j < (q-1) q^(k-1)
    m = q ** (k - 1)
    t = r % m
    h = r // m
    v = np.zeros((q - 1) * m, dtype=np.int8)
    if h < q - 1:
        v[h * m + t] = 1
    else:
        for h2 in range(q - 1):
            v[h2 * m + t] = -1
    return v

def elem_vectors(elems, d):
    fac = factorize(d)
    rows = []
    cache = {}
    for b in elems:
        key = b % d
        if key not in cache:
            v = np.ones(1, dtype=np.int8)
            for q, k in fac:
                v = np.kron(v, _ppvec(q, k, b % q ** k)).astype(np.int8)
            cache[key] = v
        rows.append(cache[key])
    return np.array(rows, dtype=np.int8)

def half_tables(vals):
    # vals (m, w): returns (2^m, w): row 'mask' is the sum over i of (+vals[i] if bit i of mask is set, else -vals[i])
    arr = -vals.sum(axis=0, dtype=vals.dtype)[None, :]
    for i in range(vals.shape[0]):
        arr = np.concatenate([arr, arr + 2 * vals[i][None, :]], axis=0)
    return arr

_rng = np.random.default_rng(20261202)

def bad_at(elems, d):
    # all signings (bit i set: sign +1 on element i) whose sum vanishes at the primitive d-th roots; exact:
    # a linear hash finds the candidates (no bad signing is lost), every candidate is then checked in integer coordinates
    m = len(elems)
    mL = m // 2
    V = elem_vectors(elems, d)
    phi = V.shape[1]
    r = _rng.integers(1, 2 ** 31, size=phi, dtype=np.int64)
    h = V.astype(np.int64) @ r
    hL = half_tables(h[:mL, None])[:, 0]
    hR = half_tables(h[mL:, None])[:, 0]
    order = np.argsort(hR, kind="stable")
    srt = hR[order]
    lo = np.searchsorted(srt, -hL, "left")
    hi = np.searchsorted(srt, -hL, "right")
    cnt = hi - lo
    tot = int(cnt.sum())
    if tot == 0:
        return np.zeros(0, dtype=np.int64)
    a_idx = np.repeat(np.arange(len(hL), dtype=np.int64), cnt)
    start = np.cumsum(cnt) - cnt
    pos = np.arange(tot, dtype=np.int64) - np.repeat(start, cnt) + np.repeat(lo, cnt)
    b_idx = order[pos]
    ok = np.ones(tot, dtype=bool)
    CW = 1024
    for c0 in range(0, phi, CW):
        VL = half_tables(V[:mL, c0:c0 + CW])
        VR = half_tables(V[mL:, c0:c0 + CW])
        w = VL.shape[1]
        RW = max(1, 16_000_000 // w)
        for r0 in range(0, tot, RW):
            sl = slice(r0, r0 + RW)
            if not ok[sl].any():
                continue
            ok[sl] &= ~((VL[a_idx[sl]] + VR[b_idx[sl]]) != 0).any(axis=1)
    return a_idx[ok] + (b_idx[ok] << mL)

def brute_bad_at(elems, d):
    # slow check of the counter: floating roots, all signings
    m = len(elems)
    z = np.exp(2j * np.pi * np.array(elems) / d)
    out = []
    for mask in range(1 << m):
        s = sum(z[i] if mask >> i & 1 else -z[i] for i in range(m))
        if abs(s) < 1e-7:
            out.append(mask)
    return np.array(out, dtype=np.int64)

# ------------------------------------------------------------------ structure at 5
def group5(M, n):
    i = 1
    while n % 5 ** i == 0:
        cl = Counter(b % 5 ** i for b in M)
        if len(cl) > 1:
            return i, cl
        i += 1
    return None

def large_of(M, n):
    g = group5(M, n)
    if g is None or len(g[1]) != 5:
        return None
    L = lst(g[1].values())
    if L in LARGE:
        return g[0], L
    return None

PC8 = np.array([2 * bin(x).count("1") - 8 for x in range(256)], dtype=np.int8)
PC16 = np.array([2 * bin(x).count("1") - 16 for x in range(65536)], dtype=np.int16)

def analyse(X, n, want=None, verbose=True, name=""):
    """X: three lists of eight elements of Z_n (the classes modulo 3^(j_0)).  Counts everything over all 16777216 signings
    and ASSERTS the clauses of Lemma S888 (a) to (f), the cover's clauses used there, and Remark X (X2)."""
    t0 = time.time()
    B = X[0] + X[1] + X[2]
    assert len(B) == 24 and all(len(x) == 8 for x in X)
    # the split level
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1:
        j0 += 1
        assert n % 3 ** j0 == 0
    assert n % 3 ** j0 == 0
    cls = [set(b % 3 ** j0 for b in x) for x in X]
    assert all(len(c) == 1 for c in cls) and len(cls[0] | cls[1] | cls[2]) == 3, "not the classes modulo 3^j0"
    NS = 1 << 24
    flags = np.zeros(NS, dtype=np.uint8)
    least = {}
    gB = group5(B, n)
    iB = gB[0] if gB is not None and len(gB[1]) == 5 else None
    d5 = 3 ** j0 * 5 ** iB if iB else None
    at_split = None
    at_d5 = None
    for d in divisors(n):
        idx = bad_at(B, d)
        least[d] = int((flags[idx] == 0).sum())
        v = v3(d)
        if d == 1:
            bit = 1
        elif v == 0:
            bit = 2
        elif v < j0:
            bit = 16
        elif v == j0:
            bit = 4
        else:
            bit = 8
        flags[idx] |= bit
        if d == 3 ** j0:
            at_split = np.zeros(NS, dtype=bool)
            at_split[idx] = True
        if d == d5:
            at_d5 = np.zeros(NS, dtype=bool)
            at_d5[idx] = True
    ar = np.arange(NS, dtype=np.uint32)
    s1 = PC8[ar & 255]
    s2 = PC8[(ar >> 8) & 255]
    s3 = PC8[ar >> 16]
    del ar
    eq = (s1 == s2) & (s2 == s3)
    tot = s1.astype(np.int16) + s2 + s3
    F0 = tot == 0
    del tot
    assert np.array_equal((flags & 1) != 0, F0), "the counter at d = 1"
    assert int(F0.sum()) == 2704156
    assert np.array_equal(at_split, eq), "bad at 3^j0 is not 'three equal class sums'"
    E = eq & ~F0
    nE = int(E.sum())
    assert nE == 396162
    inII = (flags & 4) != 0
    assert not (E & ~inII).any()
    Sp = inII & ~F0 & ~eq
    IIIo = ((flags & 8) != 0) & ~F0
    Np = ((flags & 2) != 0) & ~F0
    low = ((flags & 16) != 0) & ~F0
    assert not (low & ~Np).any(), "(R0): bad at a d below the split level and not at an e prime to 3"
    bad = flags != 0
    nbad = int(bad.sum())
    assert not (bad & ~F0 & ~(E | Sp | IIIo | Np)).any(), "the cover"
    nS = int(Sp.sum()); nIII = int(IIIo.sum()); nN = int(Np.sum())
    union4 = int((E | Sp | IIIo | Np).sum())
    assert union4 == nbad - 2704156
    disjoint = (nE + nS + nIII + nN == union4)
    sidx = np.nonzero(Sp)[0]
    S1 = s1[sidx]; S2 = s2[sidx]; S3 = s3[sidx]
    part = [sidx & 255, (sidx >> 8) & 255, sidx >> 16]
    sig = [S1, S2, S3]
    T = [int(((sig[j] != sig[(j + 1) % 3]) & (sig[j] != sig[(j + 2) % 3])).sum()) for j in range(3)]
    Tunion = int((((S1 != S2) & (S1 != S3)) | ((S2 != S1) & (S2 != S3)) | ((S3 != S1) & (S3 != S2))).sum())
    assert Tunion == nS
    # ---- the three unions
    pairs = [(0, 1), (0, 2), (1, 2)]
    NpU = {}; N5U = {}; lg = {}; cnt = {}; cnt5 = {}
    for (j, l) in pairs:
        A = X[j] + X[l]
        mem = np.zeros(65536, dtype=bool)
        for e in divisors(n):
            if e > 1 and e % 3 != 0:
                mem[bad_at(A, e)] = True
        mem &= PC16 != 0
        NpU[(j, l)] = mem
        ii = np.nonzero(mem)[0]
        cnt[(j, l, j)] = np.bincount(ii & 255, minlength=256)
        cnt[(j, l, l)] = np.bincount(ii >> 8, minlength=256)
        # closed under negation; at most half with one part
        assert np.array_equal(mem, mem[::-1])
        nA = int(mem.sum())
        assert 2 * cnt[(j, l, j)].max() <= nA and 2 * cnt[(j, l, l)].max() <= nA
        assert nA <= 136
        lg[(j, l)] = large_of(A, n)
        if lg[(j, l)] is not None:
            i, L = lg[(j, l)]
            m5 = np.zeros(65536, dtype=bool)
            m5[bad_at(A, 5 ** i)] = True
            m5 &= PC16 != 0
            # five equal class sums 2u
            res = sorted(set(b % 5 ** i for b in A))
            cs = np.zeros((65536, 5), dtype=np.int16)
            for t, b in enumerate(A):
                cs[:, res.index(b % 5 ** i)] += (2 * ((np.arange(65536) >> t) & 1) - 1).astype(np.int16)
            five = (cs == 2).all(axis=1) | (cs == -2).all(axis=1)
            assert np.array_equal(five, m5), "N_5 of a large union is not 'five equal sums +-2'"
            assert int(m5.sum()) == LARGE[L]
            assert not (m5 & ~mem).any()
            assert int((mem & ~m5).sum()) <= 8
            N5U[(j, l)] = m5
            i5 = np.nonzero(m5)[0]
            cnt5[(j, l, j)] = np.bincount(i5 & 255, minlength=256)
            cnt5[(j, l, l)] = np.bincount(i5 >> 8, minlength=256)
        else:
            assert nA <= 96, "a union that is not large with more than 96"
    def key(j, l):
        return (j, l) if j < l else (l, j)
    # ---- Statement C's clause used in (a)
    for (j, l) in pairs:
        sel = sig[j] != sig[l]
        k = part[j][sel] | ((255 ^ part[l][sel]) << 8)
        assert NpU[(j, l)][k].all(), "(eps|X_j, -eps|X_l) not in N'(A_jl)"
    # ---- (a): the map into the pairs is one-to-one by construction; |T_j| <= P_j
    P = []
    for j in range(3):
        l, m = [x for x in range(3) if x != j]
        P.append(int((cnt[key(j, l) + (j,)].astype(np.int64) * cnt[key(j, m) + (j,)]).sum()))
        rho = int(cnt[key(j, m) + (j,)].max())
        assert T[j] <= P[j] <= int(NpU[key(j, l)].sum()) * rho
    nlarge = sum(1 for v in lg.values() if v is not None)
    nU = {pq: int(NpU[pq].sum()) for pq in pairs}
    # ---- second look: "fives" (one full group (5,5,2,2,2) at the first live level), Statement U (i'), (v), Statement O1, Lemma S888 (g)
    fv = {}
    for pq in pairs:
        g = group5(X[pq[0]] + X[pq[1]], n)
        fv[pq] = g[0] if (g is not None and len(g[1]) == 5 and lst(g[1].values()) == (5, 5, 2, 2, 2)) else None
    nfives = sum(1 for v in fv.values() if v is not None)
    for pq in pairs:
        if lg[pq] is None and fv[pq] is None:
            assert nU[pq] <= 80, ("a union neither large nor fives with more than 80", nU[pq])
        if fv[pq] is not None:
            assert lg[pq] is None and nU[pq] <= 96
    if nfives >= 2:
        levs = set(v for v in fv.values() if v is not None)
        assert len(levs) == 1, "two fives at two levels"
        i5 = levs.pop()
        assert gB is not None and gB[0] == i5 and len(gB[1]) == 5, "two fives and B not in five classes there"
        sizesB = lst(gB[1].values())
        if nfives == 3:
            assert sizesB == (6, 6, 6, 3, 3)
        if nfives == 2 and nlarge == 0 and all(v % 2 == 0 for v in sizesB):
            assert sizesB not in ((6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2)), sizesB
    if nlarge == 0:
        # the pairs by the kinds of the two unions that hold X_j: Lemma S888 (g) (80, 96) and Statement O1 (102, 118)
        for j in range(3):
            l, m = [x for x in range(3) if x != j]
            f = (fv[key(j, l)] is not None) + (fv[key(j, m)] is not None)
            assert P[j] <= (3200, 3840, 4608)[f], ("(g)", P, f)
        assert nS <= (9600, 10880, 12288, 13824)[nfives]
        assert nS <= (15606, 17238, 18998, 20886)[nfives]
    assert nS <= 13824
    info = {"kind": None}
    def way(i):
        res = sorted(set(b % 5 ** i for b in B))
        return [tuple(sum(1 for b in X[j] if b % 5 ** i == r) for r in res) for j in range(3)]
    def wayU(j, l, i):
        res = sorted(set(b % 5 ** i for b in X[j] + X[l]))
        return [tuple(sum(1 for b in X[t] if b % 5 ** i == r) for r in res) for t in (j, l)]
    def atrue(j, l, t):
        return int(cnt5[key(j, l) + (t,)].max())
    bounds = None
    if nlarge == 0:
        assert all(Pj <= 96 * 48 for Pj in P)
        info["kind"] = "none large"
        bounds = [4608] * 3
    elif nlarge == 1:
        (j, l) = [pq for pq in pairs if lg[pq] is not None][0]
        m = 3 - j - l
        i, L = lg[(j, l)]
        kj, kl = wayU(j, l, i)
        a = a_num(kj, kl); b = a_num(kl, kj)
        assert a == atrue(j, l, j) and b == atrue(j, l, l), "the number a is not the largest number with one part"
        n5 = LARGE[L]
        bounds = [None] * 3
        bounds[j] = min(96 * (a + 8), 48 * (n5 + 8))
        bounds[l] = min(96 * (b + 8), 48 * (n5 + 8))
        bounds[m] = 96 * 48
        assert all(P[t] <= bounds[t] for t in range(3)), ("(c)", P, bounds)
        assert bounds[j] + bounds[l] <= 6624 and nS <= 11232
        info["kind"] = "one large %s a=%d b=%d" % (L, a, b)
    else:
        lev = {pq: v[0] for pq, v in lg.items() if v is not None}
        same = [(pq, rs) for pq, rs in itertools.combinations(sorted(lev), 2) if lev[pq] == lev[rs]]
        assert same, "two large unions at two levels, and no two at one level"
        allb = []
        for pq, rs in same:
            i = lev[pq]
            j = (set(pq) & set(rs)).pop()
            assert gB is not None and gB[0] == i and len(gB[1]) == 5, "B does not lie in five classes at the level"
            k = way(i)
            for l in [x for x in range(3) if x != j]:
                m = 3 - j - l
                third = key(l, m)
                s23 = add(k[l], k[m])
                if lg[third] is not None and lev[third] == i:
                    kd = "L"
                    assert lst(s23) in LARGE
                elif 16 in s23:
                    kd = "I"
                    assert lst(add(*k)) == (16, 2, 2, 2, 2) and sorted(k[j]) == [0, 2, 2, 2, 2]
                    assert lg[third] is None or lev[third] > i
                else:
                    kd = "O"
                    assert lg[third] is None, "kind O and large"
                    assert lst(s23) not in LARGE
                assert lst(add(k[j], k[l])) in LARGE and lst(add(k[j], k[m])) in LARGE
                # the numbers a against the sets
                for (x, y) in ((j, l), (l, j), (j, m), (m, j)):
                    assert a_num(k[x], k[y]) == atrue(x, y, x)
                Qj = Q(k[j], k[l], k[m])
                exactQ = int((cnt5[key(j, l) + (j,)].astype(np.int64) * cnt5[key(j, m) + (j,)]).sum())
                assert Qj == exactQ, ("Q", Qj, exactQ)
                bd = [None] * 3
                bd[j] = Qj + 8 * min(a_num(k[j], k[m]) + 8, 68) + 8 * a_num(k[j], k[l])
                for x, y in ((l, m), (m, l)):
                    if kd == "L":
                        Qx = Q(k[x], k[j], k[y])
                        exQ = int((cnt5[key(j, x) + (x,)].astype(np.int64) * cnt5[key(x, y) + (x,)]).sum())
                        assert Qx == exQ, ("Q", Qx, exQ)
                        bd[x] = Qx + 8 * min(a_num(k[x], k[y]) + 8, 68) + 8 * a_num(k[x], k[j])
                    elif kd == "O":
                        bd[x] = min(96 * (a_num(k[x], k[j]) + 8), 48 * (LARGE[lg[key(j, x)][1]] + 8))
                    else:
                        bd[x] = min(136 * (a_num(k[x], k[j]) + 8), 68 * (LARGE[lg[key(j, x)][1]] + 8))
                assert all(P[t] <= bd[t] for t in range(3)), ("(d)", P, bd, kd)
                assert sum(bd) <= 11712 and nS <= sum(bd)
                if kd == "I":
                    assert sum(bd) == 9680 and nS <= 9680
                allb.append((kd, j, tuple(bd)))
                info["kind"] = "two or three large, third of kind %s; way %s" % (kd, k)
        bounds = allb
        assert nS <= 11712
    if nlarge >= 1:
        assert nS <= 11712
    # ---- Remark X (X2)
    s5c = None
    if iB:
        k = way(iB)
        s5c = int((Sp & at_d5).sum())
        f, used = s5_formula(k[0], k[1], k[2], full=True)
        assert s5c == f, ("S5", s5c, f)
        anyl = any(v is not None and v[0] == iB for v in lg.values())
        if not anyl:
            assert s5c == 0
        assert all(abs(d) in (0, 2) and abs(dp) in (0, 2) for d, dp in used)
        info["way"] = k
        info["heavy"] = all(v % 2 == 0 for v in gB[1].values())
        info["list5"] = lst(gB[1].values())
    res = dict(n=n, j0=j0, bad=nbad, out=nbad - 2704156, E=nE, S=nS, T=T, III=nIII, N=nN, disjoint=disjoint, P=P, nU=nU, fives=fv, nfives=nfives,
               large=lg, nlarge=nlarge, bounds=bounds, S5=s5c, least={d: c for d, c in least.items() if c}, info=info,
               secs=round(time.time() - t0, 1))
    if verbose:
        print(name, "Z_%d j0=%d" % (n, j0), "bad", nbad, "outside F_0", nbad - 2704156, "| E", nE, "S'", nS, "T", T, "III\\F_0", nIII,
              "N'", nN, "disjoint" if disjoint else "NOT disjoint", "| unions |N'|", list(nU.values()), "large", [lg[pq] for pq in pairs],
              "| P", P, "bounds", bounds, "| S5", s5c, "|", info, "| least", res["least"], "| %.1f s" % res["secs"], flush=True)
    if want:
        for kk, vv in want.items():
            assert res[kk] == vv, (kk, res[kk], vv)
    return res
