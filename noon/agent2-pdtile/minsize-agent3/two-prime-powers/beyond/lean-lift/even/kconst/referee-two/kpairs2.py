# Referee: K_same, K_other for decorations with repeated elements on LARGE moduli, by listing the vectors of signed
# sums of the distinct residues with binomial weights.
# Remainder modulo Phi_d: with g = rad(d), d0 = d/g one has Phi_d(X) = Phi_g(X^d0) (checked below against the direct
# quotient for small d), so for b = q*d0 + s (0 <= s < d0, b reduced modulo d):
#     X^b = X^s * (X^d0)^q  ==  sum_i T_g[q][i] * X^(s + d0*i)   modulo Phi_d,   T_g[q] = Y^q mod Phi_g(Y),
# of degree below phi(d): this IS the remainder.  Q(zeta_d) is an integer iff all coordinates but the one of X^0 vanish.
# No slicing lemma and no product statement is used.
import sys, math, itertools, time
from fractions import Fraction as Fr
import numpy as np
from kcore import divisors, redvecs, cyclo, primes_of


def rad(d):
    return math.prod(primes_of(d))


def check_identity(nmax=700):
    for d in range(3, nmax, 2):
        g = rad(d)
        if g == d:
            continue
        d0 = d // g
        a = cyclo(g)
        b = [0] * ((len(a) - 1) * d0 + 1)
        for i, c in enumerate(a):
            b[i * d0] = c
        assert tuple(b) == cyclo(d), d
    return True


def indep_columns(A):
    basis = []
    chosen = []
    seen = set()
    for idx, col in enumerate(A):
        if col in seen or not any(col):
            continue
        seen.add(col)
        v = [Fr(x) for x in col]
        for piv, b in basis:
            if v[piv]:
                c = v[piv] / b[piv]
                v = [x - c * y for x, y in zip(v, b)]
        nz = [i for i, x in enumerate(v) if x]
        if nz:
            basis.append((nz[0], v))
            chosen.append(idx)
    return chosen


_T = {}


def Tg(g):
    if g not in _T:
        _T[g] = redvecs(g, g)
    return _T[g]


_tab = np.array([bin(i).count("1") for i in range(1 << 16)], dtype=np.int64)


def popcount(m):
    if hasattr(np, "bitwise_count"):
        return np.bitwise_count(m).astype(np.int64)
    v = m.view(np.uint16).reshape(-1, 4)
    return _tab[v[:, 0]] + _tab[v[:, 1]] + _tab[v[:, 2]] + _tab[v[:, 3]]


def Kpairs(L, items, verbose=False):
    res = [b % L for b, m in items]
    mult = [m for b, m in items]
    assert len(set(res)) == len(res)
    k = len(res)
    r = sum(mult)
    divs = divisors(L)
    const = {}
    cond = {}
    for d in divs:
        g = rad(d) if d > 1 else 1
        d0 = d // g
        if d == 1:
            const[d] = np.ones(k)
            cond[d] = np.zeros((k, 0))
            continue
        T = Tg(g)
        ph = T.shape[1]
        blocks = sorted({(b % d) % d0 for b in res})
        bi = {s: j for j, s in enumerate(blocks)}
        M = np.zeros((k, len(blocks) * ph), dtype=np.int64)
        for i, b in enumerate(res):
            bd = b % d
            s = bd % d0
            q = bd // d0
            M[i, bi[s] * ph:(bi[s] + 1) * ph] = T[q]
        if 0 in bi:
            c0 = bi[0] * ph
            const[d] = M[:, c0].astype(np.float64)
            keep = [j for j in range(M.shape[1]) if j != c0]
        else:
            const[d] = np.zeros(k)
            keep = list(range(M.shape[1]))
        cols = [tuple(int(x) for x in M[:, j]) for j in keep]
        ch = indep_columns(cols)
        cond[d] = np.array([cols[j] for j in ch], dtype=np.float64).T if ch else np.zeros((k, 0))
    if verbose:
        print("L", L, "distinct residues", k, "elements", r, "; conditions per divisor:", {d: cond[d].shape[1] for d in divs}, flush=True)

    def block(idx):
        opts = [[(s, math.comb(mult[i], (mult[i] + s) // 2)) for s in range(-mult[i], mult[i] + 1, 2)] for i in idx]
        n = math.prod(len(o) for o in opts)
        S = np.zeros((n, len(idx)), dtype=np.float64)
        W = np.ones(n, dtype=np.int64)
        rep = n
        for j, o in enumerate(opts):
            rep //= len(o)
            vals = np.array([s for s, w in o], dtype=np.float64)
            ws = np.array([w for s, w in o], dtype=np.int64)
            pattern = np.repeat(np.arange(len(o)), rep)
            ix = np.tile(pattern, n // len(pattern))
            S[:, j] = vals[ix]
            W *= ws[ix]
        return S, W

    sizes = [m + 1 for m in mult]
    nlo = 0; prod = 1
    while nlo < k and prod * sizes[k - 1 - nlo] <= 70000:
        prod *= sizes[k - 1 - nlo]; nlo += 1
    lo = list(range(k - nlo, k)); hi = list(range(0, k - nlo))
    Slo, Wlo = block(lo)
    Shi, Whi = block(hi) if hi else (np.zeros((1, 0)), np.ones(1, dtype=np.int64))
    Xc_lo = {d: Slo @ const[d][lo] for d in divs}
    Xq_lo = {d: Slo @ cond[d][lo] for d in divs}
    Hc = {d: Shi @ const[d][hi] for d in divs}
    Hq = {d: Shi @ cond[d][hi] for d in divs}
    assert r + 1 <= 63
    tot_same = 0; tot_other = 0
    per_first = {d: 0 for d in divs}
    one = np.uint64(1); zero = np.uint64(0)
    for h in range(Shi.shape[0]):
        mask_s = np.zeros(Slo.shape[0], dtype=np.uint64)
        mask_o = np.zeros(Slo.shape[0], dtype=np.uint64)
        for d in divs:
            if cond[d].shape[1]:
                ex = ~np.any((Xq_lo[d] + Hq[d][h]) != 0, axis=1)
                if not ex.any():
                    continue
            else:
                ex = np.ones(Slo.shape[0], dtype=bool)
            v = -(Xc_lo[d] + Hc[d][h])
            vi = v.astype(np.int64) + r
            par = vi & 1
            bit = np.left_shift(one, ((vi + par) >> 1).astype(np.uint64))
            add_s = np.where(ex & (par == 0), bit, zero)
            add_o = np.where(ex & (par == 1), bit, zero)
            newc = int(np.dot((popcount(mask_s | add_s) - popcount(mask_s)) + (popcount(mask_o | add_o) - popcount(mask_o)), Wlo)) * int(Whi[h])
            per_first[d] += newc
            mask_s |= add_s; mask_o |= add_o
        tot_same += int(np.dot(popcount(mask_s), Wlo)) * int(Whi[h])
        tot_other += int(np.dot(popcount(mask_o), Wlo)) * int(Whi[h])
    den = 2 ** r
    return Fr(tot_same, den), Fr(tot_other, den), {d: Fr(per_first[d], den) for d in divs if per_first[d]}


if __name__ == "__main__":
    t0 = time.time()
    if sys.argv[1] == "identity":
        print("Phi_d(X) = Phi_rad(d)(X^(d/rad(d))) for all odd d < 700 that are not squarefree:", check_identity())
    else:
        L = int(sys.argv[1])
        items = [(int(x.split(":")[0]) % L, int(x.split(":")[1])) for x in sys.argv[2].split(",")]
        ks, ko, per = Kpairs(L, items, verbose=True)
        print("K_same =", ks, "=", float(ks), "  K_other =", ko, " time %.0fs" % (time.time() - t0))
        print("new values credited to the first divisor (in size):", {d: str(v) for d, v in per.items()})
