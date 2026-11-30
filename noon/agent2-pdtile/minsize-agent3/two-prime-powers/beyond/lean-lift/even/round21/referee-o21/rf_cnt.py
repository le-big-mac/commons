# The referee's exact counter, from the definition through (F1) used as an exact criterion:
# a form  sum_b w_b eps_b x^b  (w_b in {-1,0,1}) vanishes at the roots of order p^a * d'  iff  for every class r modulo
# p^(a-1) that the support meets: if the support meets all p classes modulo p^a inside r, the p slices are equal at the
# roots of order d'; if not, every slice vanishes there.  (Basis argument: the powers zeta^r, r < p^(a-1), are independent
# over Q(zeta_p, zeta_d'), and 1, w, ..., w^(p-2) with w = zeta_p are independent over Q(zeta_d').)
# So "bad at d" becomes a list of integer linear forms in the signs that must all be 0.  All signings are gone through
# (the last sign fixed +, the count doubled).  No matrix of the size of the modulus.
import numpy as np

def factor(n):
    f = []; p = 3
    while n > 1:
        if n % p == 0:
            a = 0
            while n % p == 0: n //= p; a += 1
            f.append((p, a))
        p += 2
    return f

def divisors(n):
    ds = [(1, ())]
    for p, a in factor(n):
        ds = [(d * p**k, fac + (((p, k),) if k else ())) for d, fac in ds for k in range(a + 1)]
    return sorted(ds)

def forms(B, dfac, idxs=None):
    fs = [{i: 1 for i in (range(len(B)) if idxs is None else idxs)}]
    for p, a in dfac:
        q = p ** (a - 1); new = []
        for w in fs:
            groups = {}
            for i, c in w.items():
                b = B[i]
                groups.setdefault(b % q, {}).setdefault((b % (q * p)) // q, {})[i] = c
            for r, sub in groups.items():
                if len(sub) < p:
                    new.extend(sub.values())
                else:
                    t0 = min(sub, key=lambda t: (len(sub[t]), t)); base = sub[t0]
                    for t, f in sub.items():
                        if t == t0: continue
                        g = dict(f)
                        for i, c in base.items(): g[i] = -c
                        new.append(g)
        fs = new
    return fs

class Counter:
    def __init__(self, m):
        self.m = m; self.lo = (m - 1) // 2; self.hi = (m - 1) - self.lo
        def tab(k):
            s = np.arange(1 << k)
            return np.array([1 - 2 * ((s >> j) & 1) for j in range(k)], dtype=np.int16).reshape(k, 1 << k).T  # (2^k, k)
        self.SL = tab(self.lo); self.SH = tab(self.hi)
        self.size = 1 << (m - 1)
    def bad_set(self, fs):
        """boolean array over the 2^(m-1) signings with last sign +: all forms vanish"""
        m, lo, hi = self.m, self.lo, self.hi
        if any(len(f) % 2 for f in fs):
            return None
        fs = sorted(fs, key=lambda f: -len(f))
        alive = None
        for f in fs:
            w = np.zeros(m, dtype=np.int16)
            for i, c in f.items(): w[i] = c
            L = self.SL @ w[:lo]; H = self.SH @ w[lo:lo + hi] + w[m - 1]
            if alive is None:
                alive = np.flatnonzero((H[:, None] + L[None, :]).ravel() == 0)
            else:
                v = H[alive >> lo] + L[alive & ((1 << lo) - 1)]
                alive = alive[v == 0]
            if alive.size == 0:
                return None
        out = np.zeros(self.size, dtype=bool); out[alive] = True
        return out

def count(B, n, want_sets=False, C=None):
    """returns (number of bad signings, {least divisor: number}, {d: boolean array} if want_sets)"""
    m = len(B); C = C or Counter(m)
    sofar = np.zeros(C.size, dtype=bool); least = {}; sets = {}
    for d, fac in divisors(n):
        s = C.bad_set(forms(B, fac))
        if s is None: continue
        if want_sets: sets[d] = s
        new = s & ~sofar
        k = int(new.sum())
        if k: least[d] = 2 * k
        sofar |= s
    return 2 * int(sofar.sum()), least, sets

def classes(B, p, a=1):
    from collections import Counter as Cn
    return tuple(sorted(Cn(b % p**a for b in B).values(), reverse=True))

def live(B, p, a):
    q = p ** (a - 1); g = {}
    for b in B: g.setdefault(b % q, set()).add((b % (q * p)) // q)
    return any(len(s) == p for s in g.values())
