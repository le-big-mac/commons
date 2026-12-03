# mycount.py -- referee's exact counter: every signing, every divisor, from the definitions.
# A signing is bad at d iff the signed sum of zeta_d^b is 0.  Z[zeta_d] is the tensor product of the Z[zeta_q], q the prime
# powers of d, with the basis of the products of 1, X, ..., X^(phi(q)-1); the coordinates are whole numbers, so "sum = 0" is exact.
# Equal elements are counted together: a residue of multiplicity mu has the signed coefficient c in {-mu, -mu+2, ..., mu},
# taken by C(mu, (mu+c)/2) signings.
import json
from fractions import Fraction as Fr
from math import comb
import numpy as np

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(a + 1)]
    return sorted(ds)

def vec_q(b, p, a):
    q = p ** a; pa = p ** (a - 1); b %= q
    v = np.zeros((p - 1) * pa, dtype=np.int64)
    i, r = divmod(b, pa)
    if i <= p - 2: v[i * pa + r] = 1
    else:
        for i2 in range(p - 1): v[i2 * pa + r] = -1
    return v

def zvec(b, d):
    v = np.ones(1, dtype=np.int64)
    for p, a in sorted(factor(d).items()):
        v = np.kron(v, vec_q(b, p, a))
    return v

def pivot_columns(M):
    """columns J with rank(M[:,J]) = rank(M), exactly (fractions)."""
    nz = [j for j in range(M.shape[1]) if M[:, j].any()]
    seen = {}; cols = []
    for j in nz:
        key = tuple(int(x) for x in M[:, j])
        if key not in seen: seen[key] = j; cols.append(j)
    rows = [[Fr(int(M[i, j])) for j in cols] for i in range(M.shape[0])]
    piv = []; r = 0
    for cj in range(len(cols)):
        pr = None
        for i in range(r, len(rows)):
            if rows[i][cj] != 0: pr = i; break
        if pr is None: continue
        rows[r], rows[pr] = rows[pr], rows[r]
        pv = rows[r][cj]
        for i in range(len(rows)):
            if i != r and rows[i][cj] != 0:
                f = rows[i][cj] / pv
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        piv.append(cols[cj]); r += 1
        if r == len(rows): break
    return piv

def bad_masks(n, residues, mults):
    """dict d -> boolean mask over the states (coefficient vectors), and the weights of the states."""
    R = len(residues)
    W = np.ones(1, dtype=np.int64)
    for mu in mults:
        W = np.concatenate([W * comb(mu, (mu + c) // 2) for c in range(-mu, mu + 1, 2)])
    masks = {}
    for d in divisors(n):
        if d == 1:
            M = np.ones((R, 1), dtype=np.int64)
        else:
            M = np.array([zvec(b, d) for b in residues], dtype=np.int64)
        J = pivot_columns(M)
        Mr = M[:, J].astype(np.int16)
        S = np.zeros((1, len(J)), dtype=np.int16)
        for i, mu in enumerate(mults):
            S = np.concatenate([S + np.int16(c) * Mr[i] for c in range(-mu, mu + 1, 2)], axis=0)
        masks[d] = ~S.any(axis=1)
        del S
    return masks, W

def counts(n, residues, mults):
    """N' and, for each d > 1 dividing n: (#bad at d, n_d)."""
    masks, W = bad_masks(n, residues, mults)
    L = n
    while L % 3 == 0: L //= 3
    notone = ~masks[1]
    anyL = np.zeros_like(notone)
    for d in divisors(L):
        if d > 1: anyL |= masks[d]
    Nprime = int(W[notone & anyL].sum())
    out = {}
    for d in divisors(n):
        if d == 1: continue
        least = masks[d].copy()
        for e in divisors(d):
            if e < d: least &= ~masks[e]
        out[d] = (int(W[masks[d]].sum()), int(W[least].sum()))
    union_least = np.zeros_like(notone)
    for d in divisors(L):
        if d == 1: continue
        least = masks[d].copy()
        for e in divisors(d):
            if e < d: least &= ~masks[e]
        union_least |= least
    assert int(W[union_least].sum()) == Nprime, "Lemma A1 as an equality of sets fails"
    return Nprime, out

# ------------------------------------------------------------ the structure of B at d, from the definitions of part 1
def structure(n, residues, mults, d):
    f = factor(d); g = 1
    for p in f: g *= p
    d0 = d // g
    cells = {}
    for b, mu in zip(residues, mults):
        cells.setdefault(b % d0, []).append((b, mu))
    k = len(cells)
    live = True
    for p in f:
        full = False
        for c, els in cells.items():
            if len({(b % (d0 * p)) for b, mu in els}) == p: full = True
        if not full: live = False
    info = {"k": k, "fully_live": live, "cell_sizes": sorted(sum(mu for b, mu in els) for els in cells.values())}
    if not live: return info
    ranks = {}; nsb = {}
    for p, a in f.items():
        # live levels of p
        amax = factor(n)[p]
        lv = []
        for i in range(1, amax + 1):
            cl = {}
            for b in residues: cl.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
            if any(len(s) == p for s in cl.values()): lv.append(i)
        assert a in lv
        ranks[p] = lv.index(a) + 1
        ok = True
        cl = {}
        for b, mu in zip(residues, mults):
            cl.setdefault(b % p ** (a - 1), {}).setdefault(b % p ** a, 0)
            cl[b % p ** (a - 1)][b % p ** a] += mu
        for c, sub in cl.items():
            nums = [sub.get((c + t * p ** (a - 1)) % p ** a, 0) for t in range(p)]
            if len({x % 2 for x in nums}) > 1: ok = False
        nsb[p] = ok
    G = max(1 + (j - 1) * (p - 1) for p, j in ranks.items()); P = max(ranks)
    info.update({"ranks": ranks, "NSB": nsb, "G": G, "P": P, "N": G + P - 1})
    return info

class Terms:
    def __init__(self, path):
        d = json.load(open(path)); self.K = d["K"]; self.rows = d["rows"]
    def np_star(self, m): return self.rows[str(m)]["NP_E"]
    def term(self, m, info):
        """(name, numerator, denominator) of the bound that Theorem A has for a fully live d with this pattern: n_d <= num/den."""
        ranks = info["ranks"]; ps = sorted(ranks)
        row = self.rows[str(m)]; D = 1 << self.K
        if len(ps) == 1:
            p = ps[0]
            for gI in row["groups"]:
                if gI["p"] == p and gI["j"] == ranks[p]:
                    return ("Direct(%d,%d)" % (p, ranks[p]), int(gI["directE"]) << m, D)
            return None
        if len(ps) == 2:
            p, q = ps
            for gI in row["groups"]:
                if gI["p"] == p and gI["j"] == ranks[p]:
                    for a in gI["att"]:
                        if a[0] == q and a[1] == ranks[q]:
                            if info["NSB"][p]:
                                return ("T_J{(%d,%d),(%d,%d)}" % (p, ranks[p], q, ranks[q]), int(a[4]) << m, D)
                            return ("T_C{(%d,%d),(%d,%d)}" % (p, ranks[p], q, ranks[q]), int(a[3]) << m, D)
            return None
        Emin = (info["G"] - 1) + sum(p - 2 for p in ps)
        return ("three+ " + str(sorted(ranks.items())), 2 ** (m - 1), 2 ** Emin)
