"""Reader's exact counter of bad signings (30 November 2026).  Written from the definition, not copied.

A signing eps of a multiset B of Z_n is bad at d (d | n) if sum_b eps_b zeta^b = 0 for a primitive d-th root of unity zeta.
EXACT criterion used (integer arithmetic only).  Write d = prod p_j^(k_j), Z_d = prod Z_(p_j^(k_j)) (CRT), and
Z[zeta_d] = tensor_j Z[x_j]/Phi_(p_j^(k_j))(x_j).  The kernel of Z[Z_(p^k)] -> Z[zeta_(p^k)] is the set of the functions
that are constant on the cosets of the subgroup of order p (Phi_(p^k)(x) = 1 + x^(p^(k-1)) + ... ; rank p^k - p^(k-1)).
So the kernel of Z[Z_d] -> Z[zeta_d] is the sum over j of the functions constant along direction j, and f lies in it iff
D_1 D_2 ... D_r f = 0, where D_j f(c) = f(c) - f(c with coordinate j replaced by the BASE point of its coset)
(D_j is a projection with kernel 'constant along j'; the D_j commute).  With f(c) = sum of eps_b over b = c (mod d):
  (D_1...D_r f)(c) = sum over b with b_j in {c_j, base(c_j)} for every j of (-1)^(number of j with b_j != c_j) eps_b,
for c with every coordinate off its base (zero otherwise).  eps is bad at d iff all these integer forms vanish.
The base point of a coset is chosen as an unoccupied class if there is one, else a class with few elements.
Signings are numbers 0 .. 2^m - 1; bit i set means sign -1 on element i.
"""
import itertools
import numpy as np


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** e for d in ds for e in range(k + 1)]
    return sorted(ds)


def forms_at(B, d):
    """the integer forms (tuples of m coefficients in {0, 1, -1}) whose common zeros are the signings bad at d"""
    m = len(B)
    fd = sorted(factor(d).items(), reverse=True)
    coords, bases, gmods = [], [], []
    used = set()
    for p, k in fd:
        q, g = p ** k, p ** (k - 1)
        r = [b % q for b in B]
        groups = {}
        for i, ri in enumerate(r):
            groups.setdefault(ri % g, {}).setdefault(ri, []).append(i)
        bs = {}
        for gid, subs in groups.items():
            allsub = [gid + t * g for t in range(p)]
            empty = [s for s in allsub if s not in subs]
            if empty:
                bs[gid] = empty[0]
            else:
                best = min(allsub, key=lambda s: (len(subs[s]), len(used.intersection(subs[s])), s))
                bs[gid] = best
                used.update(subs[best])
        coords.append(r); bases.append(bs); gmods.append((p, g))
    r_ = len(fd)
    cs = set()
    for i in range(m):
        opts = []
        for j in range(r_):
            p, g = gmods[j]
            ri = coords[j][i]; gid = ri % g
            if ri != bases[j][gid]:
                opts.append([ri])
            else:
                opts.append([gid + t * g for t in range(p) if gid + t * g != ri])
        for c in itertools.product(*opts):
            cs.add(c)
    forms = set()
    for c in cs:
        w = [0] * m
        for i in range(m):
            sgn = 1
            for j in range(r_):
                ri = coords[j][i]
                if ri == c[j]:
                    continue
                if ri == bases[j][c[j] % gmods[j][1]]:
                    sgn = -sgn
                else:
                    sgn = 0
                    break
            w[i] = sgn
        if any(w):
            forms.add(tuple(w))
    # most restrictive first: forms with many terms
    return sorted(forms, key=lambda w: -sum(abs(x) for x in w))


class Signings:
    def __init__(self, m):
        self.m = m
        self.N = 1 << m
        self.LO = (m + 1) // 2
        self.mask = (1 << self.LO) - 1

    def _tables(self, w):
        lo = np.zeros(1, dtype=np.int16)
        for x in w[:self.LO]:
            lo = np.concatenate([lo, lo + x])
        hi = np.zeros(1, dtype=np.int16)
        for x in w[self.LO:]:
            hi = np.concatenate([hi, hi + x])
        return lo, hi

    def zeros_all(self, w):
        """indices of all signings eps with sum w_i eps_i = 0"""
        W = sum(w)
        if W % 2:
            return np.zeros(0, dtype=np.int64)
        lo, hi = self._tables(w)      # sum over set bits of w_i ; form = W - 2 * that
        hit = (hi[:, None] + lo[None, :]) == W // 2
        return np.flatnonzero(hit.reshape(-1))

    def zeros_among(self, w, cand):
        W = sum(w)
        if W % 2:
            return cand[:0]
        lo, hi = self._tables(w)
        v = hi[cand >> self.LO] + lo[cand & self.mask]
        return cand[v == W // 2]

    def bad_at(self, B, d):
        """sorted array of the signings of B bad at d (exact)"""
        if d == 1:
            return self.zeros_all([1] * self.m)
        forms = forms_at(B, d)
        cand = self.zeros_all(list(forms[0]))
        for w in forms[1:]:
            if len(cand) == 0:
                break
            cand = self.zeros_among(list(w), cand)
        return cand


def count(B, n, want_sets=False, ds=None):
    """exact: (number of bad signings, {d: number first bad at d}, bad as bool array[, {d: indices bad at d}])"""
    S = Signings(len(B))
    bad = np.zeros(S.N, dtype=bool)
    first = {}
    sets = {}
    for d in (divisors(n) if ds is None else ds):
        idx = S.bad_at(B, d)
        if len(idx) == 0:
            continue
        new = int((~bad[idx]).sum())
        if new:
            first[d] = new
        bad[idx] = True
        if want_sets:
            sets[d] = idx
    if want_sets:
        return int(bad.sum()), first, bad, sets
    return int(bad.sum()), first, bad
