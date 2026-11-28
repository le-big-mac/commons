# ulib.py -- exact values of a decoration from the definition (role U, 28 Nov 2026).
# D: list of residues on Z_L (L odd).  For a signing eps, Q_eps(zeta_d) is carried as the remainder of
# sum eps_b x^b modulo Phi_d(x) (integers).  v_d exists iff all non-constant coefficients vanish; v_d = -const.
# All signings with the first sign +  (V_{-eps} = -V_eps keeps both parities), split in a low and a high block.
# A linear hash of the non-constant coefficients finds the candidates; where the hash is not provably injective
# every candidate is verified with the full coefficient vector.  Nothing is imported from other folders.
import sys, itertools
from fractions import Fraction
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def prime_factors(n):
    out = []; p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: out.append(n)
    return out

def poly_div_exact(num, den):
    # integer polynomials, low degree first, den monic; exact division
    num = [int(c) for c in num]; den = [int(c) for c in den]
    dn = len(den) - 1; q = [0] * (len(num) - dn)
    num = np.array(num, dtype=object); den_a = np.array(den, dtype=object)
    for k in range(len(q) - 1, -1, -1):
        c = num[k + dn]
        if c != 0:
            q[k] = c
            num[k:k + dn + 1] -= c * den_a
    assert all(c == 0 for c in num), "division not exact"
    return q

_phi_cache = {}
def cyclo(n):
    # Phi_n for squarefree odd n, by Phi_{np}(x) = Phi_n(x^p)/Phi_n(x)
    if n in _phi_cache: return _phi_cache[n]
    if n == 1:
        r = [-1, 1]
    else:
        p = prime_factors(n)[-1]; m = n // p
        a = cyclo(m)
        up = [0] * ((len(a) - 1) * p + 1)
        for i, c in enumerate(a): up[i * p] = c
        r = poly_div_exact(up, a)
    _phi_cache[n] = r
    return r

_tab_cache = {}
def power_table(n):
    # rows k = 0..n-1: coefficients of x^k mod Phi_n (squarefree n)
    if n in _tab_cache: return _tab_cache[n]
    ph = cyclo(n); deg = len(ph) - 1
    low = np.array(ph[:deg], dtype=np.int64)
    T = np.zeros((n, deg), dtype=np.int64)
    cur = np.zeros(deg, dtype=np.int64); cur[0] = 1
    if deg == 1:  # n = 1: x = 1
        T[:, 0] = 1
    else:
        for k in range(n):
            T[k] = cur
            top = cur[deg - 1]
            nxt = np.empty(deg, dtype=np.int64); nxt[0] = 0; nxt[1:] = cur[:-1]
            nxt -= top * low
            cur = nxt
        assert cur[0] == 1 and not cur[1:].any()  # x^n = 1
    _tab_cache[n] = T
    return T

def coeff_matrix(D, d):
    # r x phi(d) integer matrix: row b = coefficients of x^b mod Phi_d
    n = 1
    for p in prime_factors(d): n *= p
    m = d // n
    T = power_table(n); phi_n = T.shape[1]
    M = np.zeros((len(D), m * phi_n), dtype=np.int64)
    for i, b in enumerate(D):
        bb = b % d; s = bb % m; q = bb // m
        M[i, s::m] = T[q]
    return M

class Scan:
    def __init__(self, L, D, nlo=None, seed=1):
        self.L = L; self.D = list(D); r = self.r = len(D)
        self.divs = [d for d in divisors(L) if d > 1]
        rng = np.random.default_rng(seed)
        self.M = {}; self.h = []; self.c = []; self.inj = []
        for d in self.divs:
            M = coeff_matrix(self.D, d); self.M[d] = M
            nc = M[:, 1:]
            bound = int(np.abs(nc).sum(axis=0).max()) if nc.shape[1] else 0
            B = 2 * bound + 1
            if nc.shape[1] == 0:
                w = np.zeros(0, dtype=np.int64); inj = True
            elif B ** nc.shape[1] < 2 ** 50:
                w = np.array([B ** j for j in range(nc.shape[1])], dtype=np.int64); inj = True
            else:
                w = rng.integers(1, 2 ** 20, size=nc.shape[1], dtype=np.int64); inj = False
                assert int(np.abs(nc).sum(axis=0).astype(object).dot(w.astype(object))) < 2 ** 62
            self.h.append(nc @ w); self.c.append(M[:, 0].copy()); self.inj.append(inj)
        self.h = np.array(self.h).T.copy()   # r x nd
        self.c = np.array(self.c).T.copy()   # r x nd
        nd = len(self.divs)
        # parity of v_d (when it exists) is that of sum_b c_d(b): fixed by D and d
        self.par_other = np.array([(int(self.c[:, j].sum()) - r) % 2 == 1 for j in range(nd)])
        if nlo is None: nlo = min(r - 1, 14)
        self.nlo = nlo; self.nhi = r - 1 - nlo
        self.lo_idx = list(range(1, 1 + nlo)); self.hi_idx = list(range(1 + nlo, r))
        self.false_pos = 0

    @staticmethod
    def _table(vecs):
        # all sign combinations of the rows of vecs: 2^n x cols; bit i set = sign + for row i
        n, cols = vecs.shape
        T = -vecs.sum(axis=0, keepdims=True)
        for i in range(n):
            T = np.concatenate([T, T + 2 * vecs[i]], axis=0)
        return T

    def chunks(self):
        """yields (signs, has, val): signs n x r int8 (only if want_signs), has n x nd bool, val n x nd (v_d), v1 n"""
        r, nd = self.r, len(self.divs)
        HC = np.concatenate([self.h, self.c, np.ones((r, 1), dtype=np.int64)], axis=1)  # last column: sum of signs
        lo = self._table(HC[self.lo_idx]) if self.nlo else np.zeros((1, 2 * nd + 1), dtype=np.int64)
        hi = self._table(HC[self.hi_idx]) if self.nhi else np.zeros((1, 2 * nd + 1), dtype=np.int64)
        nl = lo.shape[0]
        bits_lo = ((np.arange(nl)[:, None] >> np.arange(self.nlo)[None, :]) & 1).astype(np.int8) * 2 - 1
        self.bits_lo = bits_lo
        first = HC[0]
        for k in range(hi.shape[0]):
            row = lo + (hi[k] + first)
            has = row[:, :nd] == 0
            # verification of candidates where the hash is not injective
            for j, d in enumerate(self.divs):
                if self.inj[j]: continue
                cand = np.nonzero(has[:, j])[0]
                if len(cand) == 0: continue
                s = self.signs_for(k, cand)
                full = s.astype(np.int64) @ self.M[d][:, 1:]
                ok = ~full.any(axis=1)
                if not ok.all():
                    self.false_pos += int((~ok).sum())
                    has[cand[~ok], j] = False
            val = -row[:, nd:2 * nd]
            v1 = -row[:, 2 * nd]
            yield k, has, val, v1

    def signs_for(self, k, idx):
        r = self.r
        s = np.empty((len(idx), r), dtype=np.int8)
        s[:, 0] = 1
        if self.nlo: s[:, self.lo_idx] = self.bits_lo[idx]
        for i, pos in enumerate(self.hi_idx):
            s[:, pos] = 1 if (k >> i) & 1 else -1
        return s

def distinct_count(V, mask):
    # number of distinct V[i, j] over j with mask[i, j], for each row i
    if V.shape[0] == 0: return np.zeros(0, dtype=np.int64)
    S = np.int64(1) << 40
    W = np.where(mask, V, S)
    W.sort(axis=1)
    cnt = (W[:, 0] != S).astype(np.int64) + ((W[:, 1:] != W[:, :-1]) & (W[:, 1:] != S)).sum(axis=1)
    return cnt

def K_values(L, D, nlo=None, verbose=False):
    """exact (K_same, K_other, dict d -> P(v_d exists), false positives of the hash) by all signings"""
    sc = Scan(L, D, nlo)
    r = sc.r; nd = len(sc.divs)
    oth = sc.par_other; sam = ~oth
    tot_other = 0; tot_same = 0; ex = np.zeros(nd, dtype=np.int64); n_sign = 0
    for k, has, val, v1 in sc.chunks():
        n = has.shape[0]; n_sign += n
        ex += has.sum(axis=0)
        ho = has & oth[None, :]
        co = ho.sum(axis=1)
        tot_other += int((co == 1).sum())
        rows = np.nonzero(co >= 2)[0]
        if len(rows): tot_other += int(distinct_count(val[rows], ho[rows]).sum())
        hs = has & sam[None, :]
        cs = hs.any(axis=1)
        tot_same += n
        rows = np.nonzero(cs)[0]
        if len(rows):
            Vx = np.concatenate([val[rows], v1[rows, None]], axis=1)
            Mx = np.concatenate([hs[rows], np.ones((len(rows), 1), dtype=bool)], axis=1)
            tot_same += int(distinct_count(Vx, Mx).sum()) - len(rows)
    assert n_sign == 2 ** (r - 1)
    den = 2 ** (r - 1)
    return Fraction(tot_same, den), Fraction(tot_other, den), {d: Fraction(int(ex[j]), den) for j, d in enumerate(sc.divs)}, sc.false_pos

if __name__ == "__main__":
    # self-check against values in the texts
    tests = [
        (3, [1, 2], Fraction(1), Fraction(1, 2)),
        (15, [3, 5, 6, 9, 10, 12], Fraction(17, 16), Fraction(5, 8)),
        (15, [1, 2, 3, 7, 9, 11], None, Fraction(1, 32)),
        (105, [35, 70, 21, 42, 63, 84, 15, 30, 45, 60, 75, 90], Fraction(277, 256), Fraction(337, 512)),
        (105, [70, 35, 78, 57, 36, 54, 69, 30, 39, 51, 15, 93, 84, 24, 72], None, Fraction(8195, 16384)),
        (25, [b for b in range(25) if b % 5], None, Fraction(5313, 262144)),
    ]
    for L, D, ks, ko in tests:
        s, o, ex, fp = K_values(L, D)
        print(L, D if len(D) < 16 else "(%d elements)" % len(D), "K_same", s, "K_other", o, "false positives", fp,
              "OK" if (ks is None or ks == s) and ko == o else "MISMATCH")
    fam = [385 * t for t in (1, 2)] + [231 * t for t in range(1, 5)] + [165 * t for t in range(1, 7)] + [105 * t for t in range(1, 11)]
    s, o, ex, fp = K_values(1155, fam)
    print(1155, "family 22 elements", s, o, "false positives", fp, "OK" if (s, o) == (Fraction(283985, 262144), Fraction(86549, 131072)) else "MISMATCH")
