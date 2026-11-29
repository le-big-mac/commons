"""agent3, 29 November 2026.  Exact counts for a decoration given with multiplicities, on a large modulus.
A decoration is a dictionary residue -> multiplicity k; the k copies have a sum of signs s in {-k, -k+2, ..., k}
with C(k, (k+s)/2) signings each.  All patterns of sums are listed.  For each divisor d > 1 of L a floating-point
evaluation at a primitive d-th root of unity picks the candidates (value within 1e-6 of a rational integer), and
every candidate is then checked EXACTLY: the pattern, read modulo d, is reduced prime by prime with the relation
1 + X^(d/p) + ... + X^((p-1)d/p) = 0 on each fibre (a unique normal form), and counted only if the normal form is
a constant.  (The filter cannot lose a true integer value; the exact check removes what it lets through wrongly.)
values_w(mult, L) returns (dict v -> number of signings with v in V_eps, r)."""
import numpy as np, cmath, math
from math import comb
from itertools import product
def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def exact_value(res, sums, d):
    """sum_i sums[i] * zeta_d^(res[i]) as a rational integer, or None if it is not one (exact)."""
    f = factor(d); primes = sorted(f); mods = [p ** f[p] for p in primes]
    vec = {}
    for b, s in zip(res, sums):
        if s:
            key = tuple((b % d) % q for q in mods); vec[key] = vec.get(key, 0) + s
    for i, p in enumerate(primes):
        step = mods[i] // p; new = {}
        for key, c in vec.items():
            u, t = key[i] % step, key[i] // step
            if t == p - 1:
                for t2 in range(p - 1):
                    k2 = key[:i] + (u + step * t2,) + key[i + 1:]; new[k2] = new.get(k2, 0) - c
            else:
                new[key] = new.get(key, 0) + c
        vec = {k: c for k, c in new.items() if c}
    zero = tuple(0 for _ in mods)
    if all(k == zero for k in vec): return vec.get(zero, 0)
    return None
def values_w(mult, L, chunk=1 << 15, tol=1e-6):
    res = sorted(mult); ks = [mult[b] for b in res]; r = sum(ks)
    opts = [list(range(-k, k + 1, 2)) for k in ks]; wts = [[comb(k, (k + s) // 2) for s in o] for k, o in zip(ks, opts)]
    radix = [len(o) for o in opts]; total = math.prod(radix)
    divs = [d for d in divisors(L) if d > 1]
    roots = {d: np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in res]) for d in divs}
    counts = {}
    optarr = [np.array(o, dtype=np.int64) for o in opts]; wtarr = [np.array(w, dtype=object) for w in wts]
    for start in range(0, total, chunk):
        idx = np.arange(start, min(start + chunk, total), dtype=np.int64)
        S = np.empty((len(idx), len(res)), dtype=np.int64); W = np.ones(len(idx), dtype=object); rem = idx.copy()
        for i, rad in enumerate(radix):
            dig = rem % rad; rem //= rad; S[:, i] = optarr[i][dig]; W = W * wtarr[i][dig]
        vsets = [{-int(t)} for t in S.sum(axis=1)]                 # d = 1: the value is minus the sum of all signs
        Sf = S.astype(np.float64)
        for d in divs:
            val = Sf @ roots[d]
            cand = np.nonzero((np.abs(val.imag) < tol) & (np.abs(val.real - np.round(val.real)) < tol))[0]
            for j in cand.tolist():
                ev = exact_value(res, S[j].tolist(), d)
                if ev is not None: vsets[j].add(-ev)
        for j, vs in enumerate(vsets):
            w = int(W[j])
            for v in vs: counts[v] = counts.get(v, 0) + w
    return counts, r
if __name__ == '__main__':
    from fractions import Fraction as Fr
    from eng import values
    def Ks(c, r): return Fr(sum(n for v, n in c.items() if (v - r) % 2 == 0), 2 ** r), Fr(sum(n for v, n in c.items() if (v - r) % 2), 2 ** r)
    # agreement with the first engine (all signings) on small cases, value by value
    for D, L in (([1, 1, 11, 11, 12, 12, 3, 3, 9, 9], 15), ([1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18], 27), ([5, 10, 3, 6, 9, 12], 15),
                 ([35, 70, 21, 42, 63, 84, 15, 30, 45, 60, 75, 90], 105), ([1, 1, 11, 11, 12, 12, 3, 3, 9, 9, 15, 15, 30, 30], 45), ([0, 1, 2, 3, 9], 15), ([1, 2, 2, 4, 4, 4, 7], 9)):
        m = {}
        for b in D: m[b] = m.get(b, 0) + 1
        c1, r1 = values(D, L); c2, r2 = values_w(m, L)
        print(L, len(D), 'same counts for every value:', c1 == c2, Ks(c2, r2))
    # the decorations of section 21's third text (its table of section 6): pairs at the residues listed
    for L, R, want in ((405, [6, 18, 27, 164, 244, 246, 297, 333], '38529/32768'),):
        c, r = values_w({b: 2 for b in R}, L); print('Z_%d' % L, r, 'elements: K_same, K_other =', Ks(c, r), 'want', want)
