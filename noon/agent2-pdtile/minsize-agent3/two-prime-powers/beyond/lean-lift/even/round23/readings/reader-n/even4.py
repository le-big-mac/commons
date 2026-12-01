# Point 4: lifts of a multiset of twenty-three elements on an odd modulus L to 2L and 4L, for ALL parity patterns.
# Reader of section 38's numbers.  Exact: the sets A_e (signings bad at e) come from rncount.bad_at; the overlaps come from
# Walsh-Hadamard transforms in int64 (sums of squares bounded by 2^23 * |A| < 2^63).
#
# For a pattern chi (bit j set: element j odd):
#   ov(chi)  = |A meet chi.A|                      (A the bad set modulo L)
#   W(chi)   = union over e of (A_e meet chi.A_e)   (the signing and its twist bad at the SAME divisor)
#   X(chi)   = ov(chi) - |W(chi)|                   (the overlap that is not at one divisor)
# On Z_2L the lift by chi has 2|A| - ov(chi).  On Z_4L with a second pattern tau: 2|A| - ov + |tau.W \ (A u chi.A)|.
# On every Z_(2^k L) the count is at most 2|A| - X(chi) (my argument, in the report).
import sys
import time
import numpy as np
import rncount as rc

M = 23
N = 1 << M


def wht(a):
    a = a.astype(np.int64).copy()
    h = 1
    while h < N:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :] + a[:, 1, :]
        y = a[:, 0, :] - a[:, 1, :]
        a[:, 0, :] = x
        a[:, 1, :] = y
        a = a.reshape(N)
        h *= 2
    return a


def autocorr(f):
    F = wht(f)
    G = wht(F * F)
    assert not (G & (N - 1)).any()
    return G >> M


def crosscorr(f, g):
    G = wht(wht(f) * wht(g))
    assert not (G & (N - 1)).any()
    return G >> M


def ind(idx):
    a = np.zeros(N, dtype=bool)
    a[idx] = True
    return a


def pat(c):
    return "".join("-" if (c >> i) & 1 else "+" for i in range(M))


def analyse(B, L, label="", tau_for_below=12, max_chi=40, verbose=True, core_skip=()):
    """returns dict with the least X, the candidates and the best count on Z_4L"""
    t0 = time.time()
    sets = {}
    for d in rc.divisors(L):
        if d in core_skip:
            continue
        s = rc.bad_at([b % L for b in B], d)
        if len(s):
            sets[d] = s
    A = np.zeros(N, dtype=bool)
    multi = np.zeros(N, dtype=np.int8)
    for d, s in sets.items():
        A[s] = True
        multi[s] += 1
    nb = int(A.sum())
    assert int(multi.max()) <= 2
    ov = autocorr(A)
    diag = np.zeros(N, dtype=np.int64)
    for d, s in sets.items():
        diag += autocorr(ind(s))
    # pairs of divisors with common signings
    dbl = np.flatnonzero(multi == 2)
    pairs = {}
    if len(dbl):
        inds = {d: ind(s) for d, s in sets.items() if np.isin(dbl, s).any()}
        ds = sorted(inds)
        for i in range(len(ds)):
            for j in range(i + 1, len(ds)):
                both = inds[ds[i]] & inds[ds[j]]
                if both.any():
                    pairs[(ds[i], ds[j])] = int(both.sum())
                    diag -= autocorr(both)
    X = ov - diag  # exact |A meet chi A| - |W(chi)|
    inner = np.ones(N, dtype=bool)
    inner[0] = inner[N - 1] = False
    assert ov[0] == nb and ov[N - 1] == nb and X[0] == 0
    ovmin = int(ov[inner].min())
    xmin = int(X[inner].min())
    vals, cnts = np.unique(X[inner], return_counts=True)
    res = dict(nb=nb, ovmin=ovmin, xmin=xmin, pairs=pairs, small=[(int(v), int(c)) for v, c in zip(vals[:6], cnts[:6])])
    if verbose:
        print(f"{label}: bad modulo {L}: {nb}; signings bad at two divisors: {pairs}; least overlap (best lift to 2L: {2 * nb - ovmin}, short {ovmin});"
              f" least X: {xmin}; the least values of X (value: patterns): {res['small']}; {time.time() - t0:.0f} s", flush=True)
    # best tau for the patterns with X below the threshold
    cand = np.flatnonzero(inner & (X < tau_for_below))
    cand = cand[cand < (N >> 1)]  # chi and its complement give the same multiset up to a shift by L
    order = cand[np.argsort(X[cand], kind="stable")]
    best = (-1, None, None)
    tried = 0
    for c in order[:max_chi]:
        c = int(c)
        idx = np.arange(N, dtype=np.int64) ^ c
        U2 = A | A[idx]
        Wm = np.zeros(N, dtype=bool)
        for d, s in sets.items():
            f = ind(s)
            Wm |= f & f[idx]
        assert int(Wm.sum()) == int(diag[c]), (int(Wm.sum()), int(diag[c]))
        cc = crosscorr(Wm, U2)
        tot = int(U2.sum()) + int(Wm.sum()) - cc
        t = int(np.argmax(tot))
        v = int(tot[t])
        tried += 1
        if verbose:
            print(f"   chi {pat(c)} ov {int(ov[c])} |W| {int(Wm.sum())} X {int(X[c])}: best tau {pat(t)}: {v} on Z_4L (short of twice by {2 * nb - v}); least |tau.W meet (A u chi.A)| = {int(cc.min())}", flush=True)
        if v > best[0]:
            best = (v, c, t)
    res.update(best=best, tried=tried, ncand=int(len(cand)))
    if verbose:
        print(f"   patterns chi with X < {tau_for_below} (up to complement): {len(cand)}, tried {tried}; best count on Z_4L: {best[0]}; {time.time() - t0:.0f} s", flush=True)
    return res


def lift4(B, L, c, t):
    """the multiset on Z_4L: element j gets residue (bit j of c) + 2*(bit j of t) modulo 4"""
    out = []
    for j, b in enumerate(B):
        r4 = ((c >> j) & 1) + 2 * ((t >> j) & 1)
        x = b % L
        while x % 4 != r4:
            x += L
        out.append(x)
    return out


if __name__ == "__main__":
    import re
    SEC = "/home/agent3/pq2/rule-drafts/round-sec38/section-38.as-built.md.txt"
    txt = open(SEC).read()
    Ls = [[int(x) for x in m.group(1).split(",")] for m in re.finditer(r"\[([0-9, ]+)\]", txt)]
    box = [l for l in Ls if len(l) == 23 and max(l) > 19399380][0]
    L = 4849845
    B = [b % L for b in box]
    # roles
    def classes(p):
        cl = {}
        for j, b in enumerate(B):
            cl.setdefault(b % p, []).append(j)
        big = max(cl.values(), key=len)
        return sorted(big), sorted(j for j in range(M) if j not in big)
    for p in (3, 5, 7, 11, 13, 17, 19):
        big, single = classes(p)
        print(f"prime {p}: class of {len(big)}: {big}; single elements: {single}")
    r = analyse(B, L, "the box's multiset")
    v, c, t = r["best"]
    if c is not None:
        B4 = lift4(B, L, c, t)
        total, by_least, by_d, least, _ = rc.count(B4, 4 * L)
        print("the best lift counted exactly on Z_%d: %d; multiset %s" % (4 * L, total, sorted(B4)))
