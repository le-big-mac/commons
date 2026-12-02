# The referee's own exact counter, written from the definition (not from the author's code).
# A signing eps of a multiset B of Z_n is bad at d (d | n) if sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
# Exact arithmetic: zeta = product of primitive q-th roots over the prime powers q || d; zeta^b is an integer vector in the
# tensor basis of Z[zeta_q1] x ... (the fields are linearly disjoint), basis 1, z, ..., z^(phi(q)-1) for each q, with
# z^((p-1) q/p + s) = - sum_{k=0}^{p-2} z^(k q/p + s).  All signings (first sign +) are met by two halves: a random integer
# functional finds the candidates (a zero vector always passes), and EVERY candidate is then checked on the whole vector.
import numpy as np
from math import comb

def factorize(n):
    f = {}
    m = n
    p = 3
    assert n % 2 == 1
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factorize(n).items():
        ds = [x * p ** k for x in ds for k in range(a + 1)]
    return sorted(ds)

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v

_pp = {}
def ppvec(q, p):
    if q in _pp:
        return _pp[q]
    step = q // p
    phi = q - step
    T = np.zeros((q, phi), dtype=np.int16)
    for r in range(q):
        if r < phi:
            T[r, r] = 1
        else:
            s = r - phi
            for k in range(p - 1):
                T[r, k * step + s] = -1
    _pp[q] = T
    return T

def vecs(B, d):
    V = np.ones((len(B), 1), dtype=np.int16)
    if d > 1:
        for p, a in factorize(d).items():
            q = p ** a
            rows = ppvec(q, p)[[b % q for b in B]]
            V = (V[:, :, None] * rows[:, None, :]).reshape(len(B), -1)
    return V

_st = {}
def sign_table(k, fixed):
    key = (k, fixed)
    if key not in _st:
        if fixed:
            codes = np.arange(0, 1 << k, 2, dtype=np.int64)
        else:
            codes = np.arange(1 << k, dtype=np.int64)
        S = (1 - 2 * ((codes[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int16)
        _st[key] = S
    return _st[key]

_rng = np.random.default_rng(20261202)

def bad_at(B, d):
    """all signings of B with first sign + that are bad at d: (ia, jb), indices into the two half tables"""
    m = len(B)
    hA = m // 2
    hB = m - hA
    SA = sign_table(hA, True)
    SB = sign_table(hB, False)
    V = vecs(B, d)
    phi = V.shape[1]
    w = _rng.integers(1, 1 << 20, size=phi, dtype=np.int64)
    f = V.astype(np.int64) @ w
    a = SA.astype(np.int64) @ f[:hA]
    b = SB.astype(np.int64) @ f[hA:]
    order = np.argsort(b, kind='stable')
    bs = b[order]
    lo = np.searchsorted(bs, -a, 'left')
    hi = np.searchsorted(bs, -a, 'right')
    cnt = hi - lo
    tot = int(cnt.sum())
    if tot == 0:
        return np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64)
    ia = np.repeat(np.arange(len(a), dtype=np.int64), cnt)
    offs = np.arange(tot, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    jb = order[np.repeat(lo, cnt) + offs]
    ok = np.ones(tot, dtype=bool)
    VA = V[:hA]
    VB = V[hA:]
    chunk = max(1, 8_000_000 // phi)
    for s in range(0, tot, chunk):
        full = SA[ia[s:s + chunk]] @ VA + SB[jb[s:s + chunk]] @ VB
        ok[s:s + chunk] = ~(full != 0).any(axis=1)
    return ia[ok], jb[ok]

def badsets(B, n):
    return {d: bad_at(B, d) for d in divisors(n)}

def codes_of(m, ia, jb):
    """bit t of the code is 1 iff element t has the sign -; bit 0 is 0"""
    hA = m // 2
    return 2 * ia + (jb << hA)

def rows_of(m, ia, jb):
    hA = m // 2
    hB = m - hA
    return np.concatenate([sign_table(hA, True)[ia], sign_table(hB, False)[jb]], axis=1)

def norm_codes(P):
    """codes of sign rows P (N x k, entries +-1), each row normalised to first sign +"""
    Q = P * P[:, :1]
    bits = ((1 - Q) // 2).astype(np.int64)
    return bits @ (1 << np.arange(P.shape[1], dtype=np.int64))

def split3(B, n):
    a = v3(n)
    for j in range(1, a + 1):
        res = {}
        for i, b in enumerate(B):
            res.setdefault(b % 3 ** j, []).append(i)
        if len(res) > 1:
            cl = sorted(res.values(), key=lambda c: (-len(c), c))
            return j, cl
    return None, [list(range(len(B)))]

def subset_codes(B, n, pred):
    """set of normalised codes of the signings of B bad at some d | n with pred(d)"""
    m = len(B)
    out = []
    for d in divisors(n):
        if pred(d):
            ia, jb = bad_at(B, d)
            out.append(codes_of(m, ia, jb))
    if not out:
        return np.zeros(0, dtype=np.int64)
    return np.unique(np.concatenate(out))

class Full:
    """the pieces of a multiset B (even number of elements up to 24): masks over the signings with first sign +"""
    def __init__(self, B, n):
        self.B = list(B)
        self.n = n
        m = len(B)
        self.m = m
        hA = m // 2
        hB = m - hA
        self.hA, self.hB = hA, hB
        self.shape = (1 << (hA - 1), 1 << hB)
        self.j0, self.classes = split3(B, n)
        self.sets = badsets(B, n)
        z = lambda: np.zeros(self.shape, dtype=bool)
        self.F0, self.N, self.II, self.III, self.LOW, self.BAD = z(), z(), z(), z(), z(), z()
        for d, (ia, jb) in self.sets.items():
            if len(ia) == 0:
                continue
            self.BAD[ia, jb] = True
            v = v3(d)
            if d == 1:
                self.F0[ia, jb] = True
            if v == 0:
                self.N[ia, jb] = True
            elif self.j0 is not None:
                if v < self.j0:
                    self.LOW[ia, jb] = True
                elif v == self.j0:
                    self.II[ia, jb] = True
                else:
                    self.III[ia, jb] = True
            else:
                self.LOW[ia, jb] = True
        self.Np = self.N & ~self.F0
        SA = sign_table(hA, True)
        SB = sign_table(hB, False)
        self.csum = []
        for c in self.classes:
            ca = [i for i in c if i < hA]
            cb = [i - hA for i in c if i >= hA]
            sa = SA[:, ca].sum(axis=1).astype(np.int8) if ca else np.zeros(SA.shape[0], dtype=np.int8)
            sb = SB[:, cb].sum(axis=1).astype(np.int8) if cb else np.zeros(SB.shape[0], dtype=np.int8)
            self.csum.append(sa[:, None] + sb[None, :])
    def rows(self, mask):
        ia, jb = np.nonzero(mask)
        return rows_of(self.m, ia, jb)

def float_bad(B, n, d):
    """brute force with floating point, for small multisets only (a test of the exact counter)"""
    m = len(B)
    z = np.exp(2j * np.pi * np.array(B) * (n // d) / n)
    codes = np.arange(0, 1 << m, 2)
    S = 1 - 2 * ((codes[:, None] >> np.arange(m)[None, :]) & 1)
    val = S @ z
    return set(codes[np.abs(val) < 1e-9].tolist())

if __name__ == '__main__':
    import random, time
    rnd = random.Random(7)
    bad = 0
    tested = 0
    for n in [45, 105, 225, 315, 135, 1155, 175, 147]:
        for trial in range(12):
            m = rnd.choice([8, 9, 10, 11])
            pal = [rnd.randrange(n) for _ in range(rnd.choice([3, 4, 6]))]
            B = [rnd.choice(pal) if rnd.random() < 0.7 else rnd.randrange(n) for _ in range(m)]
            for d in divisors(n):
                ia, jb = bad_at(B, d)
                mine = set(codes_of(m, ia, jb).tolist())
                ref = float_bad(B, n, d)
                tested += 1
                if mine != ref:
                    bad += 1
                    print('DIFFERENT', n, B, d, len(mine), len(ref))
    print('exact counter against floating point, small multisets: (multiset, divisor) cases', tested, 'different', bad)
    t = time.time()
    n = 105
    B = [3, 9, 21, 27, 57, 75] + [32] * 9 + [67] * 9
    F = Full(B, n)
    by = {d: 2 * len(F.sets[d][0]) for d in F.sets}
    print('Z_105 family: classes', [len(c) for c in F.classes], 'j0', F.j0, 'bad', 2 * int(F.BAD.sum()), 'F0', 2 * int(F.F0.sum()),
          'II', 2 * int(F.II.sum()), 'III', 2 * int(F.III.sum()), "N'", 2 * int(F.Np.sum()), 'by divisor', by, '%.1f s' % (time.time() - t))
    t = time.time()
    n = 467775
    B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579,
         237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
    F = Full(B, n)
    E = (F.csum[0] == F.csum[1]) & (F.csum[1] == F.csum[2]) & (F.csum[0] != 0)
    print('Z_467775 best: classes', [len(c) for c in F.classes], 'j0', F.j0, 'bad', 2 * int(F.BAD.sum()), 'F0', 2 * int(F.F0.sum()),
          'E', 2 * int(E.sum()), 'E in II', bool((E & ~F.II).sum() == 0),
          'II rest outside F0', 2 * int((F.II & ~F.F0 & ~E).sum()), 'III outside F0', 2 * int((F.III & ~F.F0).sum()),
          "N'", 2 * int(F.Np.sum()), 'LOW outside N', 2 * int((F.LOW & ~F.N).sum()), '%.1f s' % (time.time() - t))
