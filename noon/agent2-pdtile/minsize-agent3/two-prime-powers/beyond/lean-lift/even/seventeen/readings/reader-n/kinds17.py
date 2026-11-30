# Reader's own list of "kinds" for seventeen elements, made from the conditions of T17's Theorem 2 and Corollary 5,
# the bad set of each kind as sign vectors (from the theorem's last sentence and the "If" part of its proof),
# a realisation of each kind as a multiset on Z_255255 (or Z_15015), and the overlaps of the bad set with its twists.
#
# Labels (my own): elements 0..16;  U = {0,1} the two single elements of 3;  S5 = {2,3,4,5};  S7 = {6,..,11};
# Zs = {12,..,16} the five further elements of T_7 (by (vii) the seventeen are U + S5 + S7 + Zs);
# z = the one element that completes T_11 = U + S5 + {z} (by (viii) z is in S7 or in Zs; S_11 = the ten others);
# T13 = the class of five of 13 (any five, by (ix) not both of U)  [for (gamma): two disjoint triples C1, C2].
# Renaming: the bad set is carried to itself by permutations within U, S5, S7 minus z, Zs minus z; so a kind is
#   (where z lies; how many elements T13 has in each of the five blocks U, S5, S7-z, Zs-z, {z})
# and for (gamma) the unordered pair of such count vectors of the two triples.  Two labelled structures with the same
# invariant differ by a renaming inside the blocks (orbits of disjoint subsets under a product of symmetric groups).
#
# usage: kinds17.py list                       -> the numbers of kinds
#        kinds17.py A lo hi                    -> kinds with 17394, numbers lo..hi-1: description against definition,
#                                                 least overlap (my own Walsh transform, int64), one lift counted from the definition
#        kinds17.py B alpha|beta|gamma lo hi   -> the kinds of Corollary 5
#        kinds17.py direct lo hi               -> kinds with 17394: least overlap by direct counting for every pattern
import sys, time, itertools
import numpy as np
from gramcount import gram, divisors, signings

M = 17
N = 1 << M
U = (0, 1)
S5 = (2, 3, 4, 5)
S7 = (6, 7, 8, 9, 10, 11)
ZS = (12, 13, 14, 15, 16)


def blocks(z):
    return [set(U), set(S5), set(S7) - {z}, set(ZS) - {z}, {z}]


def cvec(z, T):
    return tuple(len(b & set(T)) for b in blocks(z))


def kinds_theorem2(ix=True):
    """all labelled (z, T13) with (ix) [or with (ix) failing], grouped by the invariant; one member each"""
    found = {}
    for z in S7 + ZS:
        for T in itertools.combinations(range(M), 5):
            both = (0 in T) and (1 in T)
            if both == ix:
                continue
            key = ('S7' if z in S7 else 'Zs', cvec(z, T))
            if key not in found:
                found[key] = (z, T)
    return found


def kinds_gamma():
    found = {}
    for z in (6, 12):     # z up to renaming: any element of S7, or any of Zs (checked in 'list' that this loses nothing)
        for C1 in itertools.combinations(range(M), 3):
            rest = [x for x in range(M) if x not in C1]
            for C2 in itertools.combinations(rest, 3):
                if C2 < C1:
                    continue
                one_each = (len(set(U) & set(C1)) == 1) and (len(set(U) & set(C2)) == 1)
                if one_each:
                    continue
                key = ('S7' if z in S7 else 'Zs', tuple(sorted([cvec(z, C1), cvec(z, C2)])))
                if key not in found:
                    found[key] = (z, (C1, C2))
    return found


_S = None


def allsigns():
    global _S
    if _S is None:
        _S = signings(M, 0, N).astype(np.int64)
    return _S


def one_sign_and_sum(S, single, rest):
    """the event: the elements of `single` have one sign v and the signs on `rest` add up to v"""
    s0 = S[:, single[0]]
    ok = np.ones(len(S), dtype=bool)
    for j in single[1:]:
        ok &= S[:, j] == s0
    return ok & (S[:, list(rest)].sum(axis=1) == s0)


def bad_described(z, T13=None, gamma=None, live17=True):
    S = allsigns()
    allel = list(range(M))
    T11 = list(U) + list(S5) + [z]
    S11 = [x for x in allel if x not in T11]
    parts = {}
    parts['X'] = one_sign_and_sum(S, list(U), [x for x in allel if x not in U])               # bad at the level of 3
    parts['N5'] = one_sign_and_sum(S, list(S5), [x for x in allel if x not in S5])
    parts['N7'] = one_sign_and_sum(S, list(S7), [x for x in allel if x not in S7])
    parts['N11'] = one_sign_and_sum(S, S11, T11)
    if gamma is None:
        parts['N13'] = one_sign_and_sum(S, [x for x in allel if x not in T13], list(T13))
    else:
        C1, C2 = gamma
        singles = [x for x in allel if x not in C1 and x not in C2]
        s0 = S[:, singles[0]]
        ok = np.ones(N, dtype=bool)
        for j in singles[1:]:
            ok &= S[:, j] == s0
        parts['N13'] = ok & (S[:, list(C1)].sum(axis=1) == s0) & (S[:, list(C2)].sum(axis=1) == s0)
    if live17:
        parts['N17'] = np.abs(S.sum(axis=1)) == M
    # Y_7: one sign s on S5, one sign w on U, one sign v on S7, and the five of Zs add up to s + w + v
    def const(idx):
        s0 = S[:, idx[0]]
        ok = np.ones(N, dtype=bool)
        for j in idx[1:]:
            ok &= S[:, j] == s0
        return ok, s0
    c5, s = const(list(S5))
    cu, w = const(list(U))
    c7, v7 = const(list(S7))
    parts['Y7'] = c5 & cu & c7 & (S[:, list(ZS)].sum(axis=1) == s + w + v7)
    c11, v11 = const(S11)
    parts['Y11'] = c5 & cu & c11 & (S[:, z] == s + w + v11)
    bad = np.zeros(N, dtype=bool)
    for p in parts.values():
        bad |= p
    return bad, {k: int(p.sum()) for k, p in parts.items()}


def crt(res, mods):
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n, n


def realise(z, T13=None, gamma=None, live17=True, rng=None):
    """a multiset on Z_255255 (Z_15015 if not live17) with the structure; nonzero residues shuffled if rng is given"""
    def spread(single, q):
        vals = list(range(1, q))
        if rng is not None:
            rng.shuffle(vals)
        d = {x: 0 for x in range(M)}
        for x, r in zip(single, vals):
            d[x] = r
        return d
    T11 = list(U) + list(S5) + [z]
    S11 = [x for x in range(M) if x not in T11]
    r3 = spread(list(U), 3)
    r5 = spread(list(S5), 5)
    r7 = spread(list(S7), 7)
    r11 = spread(S11, 11)
    if gamma is None:
        r13 = spread([x for x in range(M) if x not in T13], 13)
    else:
        C1, C2 = gamma
        r13 = {x: 0 for x in range(M)}
        vals = list(range(2, 13))
        if rng is not None:
            rng.shuffle(vals)
        for x in C2:
            r13[x] = 1
        for x, r in zip([x for x in range(M) if x not in C1 and x not in C2], vals):
            r13[x] = r
    mods = [3, 5, 7, 11, 13] + ([17] if live17 else [])
    B = []
    perm17 = list(range(17))
    if rng is not None:
        rng.shuffle(perm17)
    for x in range(M):
        res = [r3[x], r5[x], r7[x], r11[x], r13[x]] + ([perm17[x]] if live17 else [])
        b, n = crt(res, mods)
        B.append(b)
    return B, n


def badmask(B, n):
    S = signings(len(B), 0, 1 << len(B))
    bad = np.zeros(len(S), dtype=bool)
    for d in divisors(n):
        G = gram(B, d).astype(np.float64)
        bad |= ~np.any(S @ G, axis=1)
    return bad


def walsh(a):
    a = a.astype(np.int64).copy()
    h = 1
    n = len(a)
    while h < n:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :] + a[:, 1, :]
        y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(n)
        h *= 2
    return a


def overlaps(bad):
    """overlap[pi] = number of signings eps with eps and eps twisted by pi both bad (index bit j = sign -1 on element j,
    so the twist by the pattern pi is XOR with pi).  Exact: int64 throughout."""
    w = walsh(bad)
    c = walsh(w * w)
    assert not np.any(c % N)
    return c // N


def direct_overlap(bad, pis):
    idx = np.nonzero(bad)[0]
    t = bad.astype(np.uint8)
    return t[np.bitwise_xor.outer(np.asarray(pis, dtype=np.int64), idx)].sum(axis=1, dtype=np.int64)


def lift(B, n, pi):
    """residues modulo 2n with b = pattern bit modulo 2"""
    out = []
    for j, b in enumerate(B):
        bit = (pi >> j) & 1
        out.append(b if b % 2 == bit else b + n)
    return out, 2 * n


def report_kind(tag, z, T13=None, gamma=None, live17=True, expect=17394, define=True, rng=None, dolift=True):
    t0 = time.time()
    bad, parts = bad_described(z, T13, gamma, live17)
    cnt = int(bad.sum())
    line = f"{tag}: described set {cnt} (expected {expect}) parts {parts};"
    B, n = realise(z, T13, gamma, live17, rng)
    same = None
    if define:
        bd = badmask(B, n)
        same = bool(np.array_equal(bd, bad))
        line += f" from the definition on Z_{n}: {int(bd.sum())}, sets {'EQUAL' if same else 'DIFFERENT'};"
    ov = overlaps(bad)
    full = N - 1
    ov2 = ov.copy()
    ov2[0] = 1 << 40
    ov2[full] = 1 << 40
    mn = int(ov2.min())
    where = np.nonzero(ov2 == mn)[0]
    # the Walsh result against direct counting at the least patterns and at 40 random ones
    r = np.random.default_rng(12345)
    probe = np.concatenate([where[:8], r.integers(1, full, size=40)])
    assert np.array_equal(direct_overlap(bad, probe), ov[probe]), "Walsh against direct: DIFFERENT"
    line += f" least overlap {mn} for {len(where)} patterns (direct counting agrees at {len(probe)} patterns);"
    if dolift:
        pi = int(where[0])
        B2, n2 = lift(B, n, pi)
        b2 = badmask(B2, n2)
        c2 = int(b2.sum())
        line += f" lift by pattern {pi:017b} on Z_{n2}: {c2} from the definition (2*{cnt} - {mn} = {2 * cnt - mn}: {'EQUAL' if c2 == 2 * cnt - mn else 'DIFFERENT'});"
    line += f" {time.time() - t0:.1f} s; multiset {B}"
    print(line, flush=True)
    return cnt, same, mn, len(where)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'list':
        A = kinds_theorem2(True)
        print("kinds with (i)-(ix) [17394]:", len(A), " with z in S7:", sum(1 for k in A if k[0] == 'S7'),
              " with z in Zs:", sum(1 for k in A if k[0] == 'Zs'))
        Al = kinds_theorem2(False)
        print("kinds with (ix) failing [(alpha), 17392]:", len(Al))
        print("kinds of (beta) [no live level of 17]: the same list as for 17394:", len(A))
        Ga = kinds_gamma()
        print("kinds of (gamma):", len(Ga))
        # labelled structures counted
        nlab = sum(1 for z in S7 + ZS for T in itertools.combinations(range(M), 5) if not (0 in T and 1 in T))
        print("labelled structures (z, T13) with (ix):", nlab)
    elif mode == 'A':
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        A = sorted(kinds_theorem2(True).items())
        res = []
        for i in range(lo, min(hi, len(A))):
            key, (z, T) = A[i]
            res.append(report_kind(f"A{i} {key}", z, T13=T))
        print("SUMMARY A", lo, hi, "kinds", len(res), "all described sets 17394:", all(r[0] == 17394 for r in res),
              "all equal to the definition's:", all(r[1] for r in res), "least overlaps:",
              sorted(set(r[2] for r in res)), "kinds with the least:", sum(1 for r in res if r[2] == min(x[2] for x in res)))
    elif mode == 'B':
        which = sys.argv[2]
        lo, hi = int(sys.argv[3]), int(sys.argv[4])
        full = which == 'gammafull'
        which = 'gamma' if full else which
        if which == 'alpha':
            K = sorted(kinds_theorem2(False).items())
            args = [dict(z=z, T13=T) for key, (z, T) in K]
        elif which == 'beta':
            K = sorted(kinds_theorem2(True).items())
            args = [dict(z=z, T13=T, live17=False) for key, (z, T) in K]
        else:
            K = sorted(kinds_gamma().items())
            args = [dict(z=z, gamma=g) for key, (z, g) in K]
        res = []
        for i in range(lo, min(hi, len(K))):
            # the definition and the lift for every kind of alpha and beta; for gamma every 10th kind and every kind is described
            # ('gammafull', added in a second run: the definition and the lift for every kind of gamma)
            heavy = which != 'gamma' or i % 10 == 0 or full
            res.append(report_kind(f"B-{which}{i} {K[i][0]}", expect=17392, define=heavy, dolift=heavy, **args[i]))
        print("SUMMARY B", which, lo, hi, "kinds", len(res), "all described sets 17392:", all(r[0] == 17392 for r in res),
              "none different from the definition's:", all(r[1] is not False for r in res), "least overlaps:",
              sorted(set(r[2] for r in res)), "kinds with the least:", sum(1 for r in res if r[2] == min(x[2] for x in res)))
    elif mode in ('direct', 'directalpha', 'directbeta'):
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        A = sorted(kinds_theorem2(mode != 'directalpha').items())
        for i in range(lo, min(hi, len(A))):
            t0 = time.time()
            key, (z, T) = A[i]
            bad, parts = bad_described(z, T, live17=(mode != 'directbeta'))
            assert int(bad.sum()) == (17394 if mode == 'direct' else 17392)
            mn = 1 << 40
            cntmin = 0
            # patterns with element 0 even: the pattern and its complement give the same overlap (the bad set is closed
            # under changing all signs); pattern 0 left out
            for start in range(0, N, 1024):
                pis = np.arange(start, start + 1024, dtype=np.int64)
                pis = pis[(pis & 1) == 0]
                pis = pis[pis != 0]
                o = direct_overlap(bad, pis)
                m_ = int(o.min())
                if m_ < mn:
                    mn, cntmin = m_, int((o == m_).sum())
                elif m_ == mn:
                    cntmin += int((o == m_).sum())
            print(f"{mode} A{i} {key}: least overlap {mn} for {2 * cntmin} patterns (every pattern counted directly); {time.time() - t0:.0f} s", flush=True)
