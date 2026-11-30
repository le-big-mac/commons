# Referee's own exact counter, written from the definition (not from the author's code).
#
# A signing eps of the multiset B on Z_n is bad at d (d | n) iff sum_b eps_b zeta^b = 0 for the primitive d-th roots zeta.
# Criterion used (exact, integers only): with f(r) = sum over b = r (mod d) of eps_b on Z_d and, for each prime p | d,
# N_p f(r) = sum of f over r + (d/p)Z_d, the operator T = prod_p (p - N_p) multiplies the Fourier coefficient of f at j
# by prod p if gcd(j, d) = 1 and by 0 otherwise.  So f vanishes at the primitive d-th roots iff T f = 0, and
#   (T delta_b)(r) = prod over p^a || d of ( p*[r = b mod p^a] - [r = b mod p^(a-1)] ).
# So "bad at d" is  M eps = 0  for the integer matrix M with one row for each r in Z_d; its rows are the products
# (entry by entry) of one row of W_p for each prime p of d, W_p[r, b] = p*[r = b mod p^a] - [r = b mod p^(a-1)].
#
# The solutions eps in {+1, -1}^m (first sign +) of M eps = 0 are found in two steps:
#   1. a set R of rows of M that are independent (chosen by elimination modulo a prime); the signings with R eps = 0 are
#      found by splitting the elements in two halves and matching the two partial sums (exact comparison of integers);
#      this set CONTAINS all signings bad at d, whatever the elimination did;
#   2. every signing found is put through ALL rows of M (exact integers); a signing that fails stops the program
#      (it would mean that the elimination modulo the prime lost rank; it never happened).
# So the returned set is exactly the set of signings bad at d.
import numpy as np

PR = 2147483629


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisor_facs(fac):
    out = [{}]
    for p, a in fac.items():
        new = []
        for d in out:
            for k in range(a + 1):
                e = dict(d)
                if k:
                    e[p] = k
                new.append(e)
        out = new
    return out


def val(dfac):
    v = 1
    for p, a in dfac.items():
        v *= p ** a
    return v


def pick_rows(A):
    """indices of rows of the integer matrix A that are independent modulo PR (hence over Q)"""
    k, m = A.shape
    X = A % PR
    used = np.zeros(k, dtype=bool)
    piv = []
    for c in range(m):
        col = X[:, c]
        cand = np.flatnonzero((col != 0) & (~used))
        if len(cand) == 0:
            continue
        r = int(cand[0])
        inv = pow(int(col[r]), PR - 2, PR)
        fac = (col * inv) % PR
        fac[r] = 0
        fac[used] = 0
        X = (X - (fac[:, None] * X[r][None, :]) % PR) % PR
        used[r] = True
        piv.append(r)
        X[r, :] = 0
        if len(piv) == m:
            break
    return piv


class MS:
    def __init__(self, B, n):
        self.B = [int(b) % n for b in B]
        self.n = n
        self.m = m = len(self.B)
        self.fac = factor(n)
        self.arr = np.array(self.B, dtype=np.int64)
        hl = m // 2
        self.hl = hl
        nl = 1 << (hl - 1)
        nr = 1 << (m - hl)
        self.nl, self.nr = nl, nr
        il = np.arange(nl)
        EL = np.ones((nl, hl), dtype=np.int64)
        for j in range(1, hl):
            EL[:, j] = 1 - 2 * ((il >> (j - 1)) & 1)
        ir = np.arange(nr)
        ER = np.ones((nr, m - hl), dtype=np.int64)
        for j in range(m - hl):
            ER[:, j] = 1 - 2 * ((ir >> j) & 1)
        self.EL, self.ER = EL, ER
        self._W = {}
        self._bad = {}
        rng = np.random.default_rng(12345)
        self.hw = rng.integers(1, 1 << 40, size=64, dtype=np.int64) | 1

    def signs(self, idx):
        """the signings (rows) with the given indices; index = i*nr + j"""
        idx = np.asarray(idx, dtype=np.int64)
        return np.concatenate([self.EL[idx // self.nr], self.ER[idx % self.nr]], axis=1)

    def W(self, p, a):
        key = (p, a)
        if key in self._W:
            return self._W[key]
        res = self.arr % (p ** a)
        grp = self.arr % (p ** (a - 1))
        rows = []
        for g in np.unique(grp):
            ing = (grp == g)
            cls = np.unique(res[ing])
            for c in cls:
                rows.append(p * (res == c).astype(np.int64) - ing.astype(np.int64))
            if len(cls) < p:
                rows.append(-ing.astype(np.int64))
        Wm = np.array(rows, dtype=np.int64)
        self._W[key] = Wm
        return Wm

    def rows_reduced(self, dfac):
        m = self.m
        R = np.ones((1, m), dtype=np.int64)
        for p, a in sorted(dfac.items()):
            Wm = self.W(p, a)
            prod = (R[:, None, :] * Wm[None, :, :]).reshape(-1, m)
            prod = prod[np.any(prod != 0, axis=1)]
            if len(prod) == 0:
                return prod
            prod = np.unique(prod, axis=0)
            R = prod[pick_rows(prod)]
        return R

    def rows_all(self, dfac):
        m = self.m
        R = np.ones((1, m), dtype=np.int64)
        for p, a in sorted(dfac.items()):
            Wm = self.W(p, a)
            R = (R[:, None, :] * Wm[None, :, :]).reshape(-1, m)
            R = R[np.any(R != 0, axis=1)]
            if len(R) > 20000:
                R = np.unique(R, axis=0)
        return R

    def bad(self, dfac):
        """sorted array of the indices of the signings (first sign +) bad at d = prod p^a"""
        key = tuple(sorted(dfac.items()))
        if key in self._bad:
            return self._bad[key]
        R = self.rows_reduced(dfac)
        hl = self.hl
        if len(R) == 0:
            out = np.arange(self.nl * self.nr, dtype=np.int64)
            self._bad[key] = out
            return out
        L = self.EL @ R[:, :hl].T
        Rt = -(self.ER @ R[:, hl:].T)
        w = self.hw[:R.shape[0]]
        kl = L @ w
        kr = Rt @ w
        order = np.argsort(kr, kind='stable')
        krs = kr[order]
        lo = np.searchsorted(krs, kl, side='left')
        hi = np.searchsorted(krs, kl, side='right')
        cnt = hi - lo
        tot = int(cnt.sum())
        if tot == 0:
            out = np.zeros(0, dtype=np.int64)
            self._bad[key] = out
            return out
        li = np.repeat(np.arange(self.nl), cnt)
        offs = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        rj = order[np.repeat(lo, cnt) + offs]
        ok = np.all(L[li] == Rt[rj], axis=1)
        li, rj = li[ok], rj[ok]
        out = np.sort(li.astype(np.int64) * self.nr + rj.astype(np.int64))
        if len(out):
            # step 2: every signing found against ALL rows of M, exact integers
            M = self.rows_all(dfac)
            S = self.signs(out)
            step = max(1, 4000000 // max(1, len(out)))
            for s in range(0, len(M), step):
                if np.any(M[s:s + step] @ S.T):
                    raise RuntimeError('rank lost modulo the prime at %s for %s on Z_%d' % (key, self.B, self.n))
        self._bad[key] = out
        return out

    # ---- the tree of a prime ----
    def levels(self, p):
        return self.fac.get(p, 0)

    def full_groups(self, p, i):
        """list of (sorted sizes of the p subclasses, R, mask of the group) for the full groups at level i of p"""
        res = self.arr % (p ** i)
        grp = self.arr % (p ** (i - 1))
        out = []
        for g in np.unique(grp):
            ing = (grp == g)
            cls, cn = np.unique(res[ing], return_counts=True)
            if len(cls) == p:
                out.append((tuple(sorted((int(x) for x in cn), reverse=True)), self.m - int(ing.sum()), ing))
        return out

    def live(self, p, i):
        return len(self.full_groups(p, i)) > 0

    def all_groups(self, p, i):
        """list of sorted sizes of occupied subclasses, for every occupied group at level i"""
        res = self.arr % (p ** i)
        grp = self.arr % (p ** (i - 1))
        out = []
        for g in np.unique(grp):
            ing = (grp == g)
            cls, cn = np.unique(res[ing], return_counts=True)
            out.append(tuple(sorted((int(x) for x in cn), reverse=True)))
        return out


def count_bad_all(B, n):
    """number of bad signings of B on Z_n (all divisors), from the definition"""
    ms = MS(B, n)
    u = np.zeros(0, dtype=np.int64)
    for d in divisor_facs(ms.fac):
        u = np.union1d(u, ms.bad(d))
    return 2 * len(u)


def brute(B, n):
    """slow independent count with floating point roots of unity over all signings; only for small cases (control)"""
    import itertools, cmath
    m = len(B)
    divs = [d for d in range(1, n + 1) if n % d == 0]
    cnt = 0
    for bits in itertools.product((1, -1), repeat=m - 1):
        eps = (1,) + bits
        bad = False
        for d in divs:
            z = cmath.exp(2j * cmath.pi / d)
            s = sum(e * z ** (b % d) for e, b in zip(eps, B))
            if abs(s) < 1e-9:
                bad = True
                break
        cnt += bad
    return 2 * cnt


if __name__ == '__main__':
    import random, sys
    B = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045,
         189615, 223650, 111825]
    print('the known multiset on Z_255255:', count_bad_all(B, 255255))
    print('reduced modulo 85085:', count_bad_all([b % 85085 for b in B], 85085))
    rnd = random.Random(5)
    agree = 0
    tot = 0
    for t in range(300):
        n = rnd.choice([5, 7, 15, 21, 25, 35, 45, 49, 75, 105, 175, 245, 125])
        m = rnd.choice([4, 5, 6, 7, 8, 9, 10])
        k = rnd.choice([2, 3, 5, n])
        pool = [rnd.randrange(n) for _ in range(k)]
        Bs = [rnd.choice(pool) if rnd.random() < 0.6 else rnd.randrange(n) for _ in range(m)]
        a = count_bad_all(Bs, n)
        b = brute(Bs, n)
        tot += 1
        agree += (a == b)
        if a != b:
            print('DIFFERENT', Bs, n, a, b)
    print('control against the floating point count: %d of %d equal' % (agree, tot))
