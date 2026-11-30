# Referee's own exact counter (shares no code with the author's programs).
# Definition: a signing eps of a multiset A of Z_n is bad at d | n if
#   sum_b eps_b z^b = 0 for z a primitive d-th root of unity.
# Method: Z[z_d] is the tensor product of the Z[z_q] over the prime powers q || d,
# and z = prod z_q is a primitive d-th root; z_q^j is written in the basis
# 1, x, ..., x^(phi(q)-1) by x^j mod Phi_q (integer recurrence).
# Screen: a rank-one integer functional modulo the prime P (a zero vector gives 0: no bad
# signing is lost); every candidate is then checked on the whole integer vector.
import numpy as np, random, math

P = (1 << 31) - 1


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


def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** t for d in ds for t in range(a + 1)]
    return sorted(ds)


def pp_table(p, a):
    q = p ** a
    m = p ** (a - 1)
    phi = q - m
    T = np.zeros((q, phi), dtype=np.int64)
    r = np.zeros(phi, dtype=np.int64)
    r[0] = 1
    for j in range(q):
        T[j] = r
        top = int(r[phi - 1])
        r = np.roll(r, 1)
        r[0] = 0
        if top:
            for t in range(p - 1):
                r[t * m] -= top
    return T


def sign_matrix(k, fix_last):
    # all sign vectors of length k (last sign + if fix_last)
    free = k - 1 if fix_last else k
    N = 1 << free
    S = np.ones((N, k), dtype=np.int64)
    for j in range(free):
        S[:, j] = 1 - 2 * ((np.arange(N) >> j) & 1)
    return S


class Counter:
    def __init__(self, n, r=16, seed=12345):
        self.n = n
        self.r = r
        self.fac = factor(n)
        self.divs = [d for d in divisors(n) if d > 1]
        rng = random.Random(seed)
        self.tab = {}
        self.fun = {}
        for p, a in self.fac.items():
            for t in range(1, a + 1):
                q = p ** t
                T = pp_table(p, t)
                w = [rng.randrange(1, P) for _ in range(T.shape[1])]
                self.tab[q] = T
                self.fun[q] = [int(sum(int(c) * wi for c, wi in zip(row, w)) % P) for row in T]
        self.dq = {d: [p ** v for p, v in factor(d).items()] for d in self.divs}
        h = r // 2
        k = r - h
        self.h = h
        self.SL = sign_matrix(h, False)
        self.SH = sign_matrix(k, True)
        self.sig = self.SH.sum(1)[:, None] + self.SL.sum(1)[None, :]
        self.shape = self.sig.shape

    def vectors(self, A, d):
        rows = []
        for b in A:
            v = np.ones(1, dtype=np.int64)
            for q in self.dq[d]:
                v = np.kron(v, self.tab[q][b % q])
            rows.append(v)
        return np.array(rows, dtype=np.int64)

    def bad(self, A, nonzero_only=False):
        # returns boolean array (number of divisors > 1, 2^(k-1), 2^h): bad at d (half: last sign +)
        out = np.zeros((len(self.divs),) + self.shape, dtype=bool)
        h = self.h
        for idx, d in enumerate(self.divs):
            u = []
            for b in A:
                x = 1
                for q in self.dq[d]:
                    x = (x * self.fun[q][b % q]) % P
                u.append(x)
            u = np.array(u, dtype=np.int64)
            L = self.SL @ u[:h]
            H = self.SH @ u[h:]
            tot = (H[:, None] + L[None, :]) % P
            ci, cj = np.nonzero((tot == 0) & (self.sig != 0)) if nonzero_only else np.nonzero(tot == 0)
            if len(ci) == 0:
                continue
            V = self.vectors(A, d)
            S = np.concatenate([self.SL[cj], self.SH[ci]], axis=1)
            ok = ~((S @ V) != 0).any(axis=1)
            out[idx, ci[ok], cj[ok]] = True
        return out

    def signs(self, i, j):
        return np.concatenate([self.SL[j], self.SH[i]])


# ---- an independent check of the counter: polynomial division by Phi_d ----
def cyclotomic(d, cache={}):
    if d in cache:
        return cache[d]
    num = [0] * (d + 1)
    num[0] = -1
    num[d] = 1  # x^d - 1, coefficients by increasing degree
    for e in divisors(d):
        if e < d:
            den = cyclotomic(e)
            # exact division num / den
            q = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(q) - 1, -1, -1):
                c = num[i + len(den) - 1] // den[-1]
                q[i] = c
                if c:
                    for j, dj in enumerate(den):
                        num[i + j] -= c * dj
            assert not any(num)
            num = q
    cache[d] = num
    return num


def bad_by_division(A, eps, d):
    f = [0] * d
    for b, e in zip(A, eps):
        f[b % d] += int(e)
    phi = cyclotomic(d)
    deg = len(phi) - 1
    f = f[:]
    for i in range(d - 1, deg - 1, -1):
        c = f[i]
        if c:
            for j, pj in enumerate(phi):
                f[i - deg + j] -= c * pj
    return not any(f[:deg])


def live_levels(A, p, amax):
    # levels t (1..amax) of p that are live for A: some class modulo p^(t-1) meets all p classes modulo p^t
    res = []
    for t in range(1, amax + 1):
        groups = {}
        for b in A:
            groups.setdefault(b % p ** (t - 1), set()).add(b % p ** t)
        if any(len(s) == p for s in groups.values()):
            res.append(t)
    return res


def crt_combine(res, mods):
    # element of Z_(prod mods) with given residues
    n = 1
    x = 0
    for r, m in zip(res, mods):
        # solve x' = x mod n, x' = r mod m
        inv = pow(n, -1, m)
        x = x + n * (((r - x) * inv) % m)
        n *= m
    return x % n
