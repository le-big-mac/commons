"""Exact K_same of a decoration made of PAIRS (two equal elements at each listed residue) on a LARGE odd modulus.
Written after the referee's report, to recompute by a program of mine the decorations on Z_405 (from another text of this
morning, by the referee's brief; not the referee's) and on Z_127575 (the referee's).

For a divisor d = prod p^i of L the ring Z[zeta_d] is the tensor product of the rings Z[zeta_(p^i)], with the basis of
the products of the power bases 1, X, ..., X^(phi(p^i)-1) (the fields Q(zeta_(p^i)) are linearly disjoint), and
zeta_d^c is the product of the zeta_(p^i)^(c mod p^i).  X^x modulo Phi_(p^i) = sum_(t<p) X^(t q), q = p^(i-1): X^x itself
for x < (p-1)q, and -sum_(t<p-1) X^(t q + j) for x = (p-1)q + j.  So Q(zeta_d) is an integer iff every coordinate other
than that of the basis element 1 vanishes, and then it is that coordinate.  Only the rows that are not identically 0 are
kept.  The sum of a pair is -2, 0, 2 with weights 1, 2, 1 (of 4); all 3^n configurations are listed; the distinct values
over all divisors are counted (all values are even and r is even: K_other = 0).
usage: ktensor.py L c1,c2,... [expected p/q]        ktensor.py check   (against kval.py on small moduli)"""
import sys, itertools
from fractions import Fraction
import numpy as np

def factor(n):
    out = {}; p = 3
    while n > 1:
        while n % p == 0: out[p] = out.get(p, 0) + 1; n //= p
        p += 2
    return out

def red_pp(p, i, x):
    """X^x modulo Phi_(p^i) as a dict index -> coefficient, 0 <= x < p^i (i = 0: the integer 1)."""
    if i == 0: return {0: 1}
    q = p ** (i - 1); top = (p - 1) * q
    if x < top: return {x: 1}
    j = x - top
    return {t * q + j: -1 for t in range(p - 1)}

def vector(fac, exps, c):
    """zeta_d^c in the tensor basis: dict flat index -> coefficient (flat index 0 is the basis element 1)."""
    vec = {0: 1}; radix = 1
    for p in fac:
        i = exps[p]; dim = (p - 1) * p ** (i - 1) if i else 1
        r = red_pp(p, i, c % (p ** i))
        vec = {k + radix * k2: v * v2 for k, v in vec.items() for k2, v2 in r.items()}
        radix *= dim
    return vec

def run(L, C, chunk=30000, want_new=False):
    fac = factor(L); ps = list(fac); n = len(C)
    divs = []
    for e in itertools.product(*[range(fac[p] + 1) for p in ps]):
        d = 1
        for p, i in zip(ps, e): d *= p ** i
        divs.append((d, dict(zip(ps, e))))
    divs.sort()
    mats = []
    for d, exps in divs:
        vecs = [vector(fac, exps, c) for c in C]
        rows = sorted({k for v in vecs for k in v} - {0})
        V = np.array([[v.get(k, 0) for v in vecs] for k in rows], dtype=np.int64).reshape(len(rows), n)
        V0 = np.array([v.get(0, 0) for v in vecs], dtype=np.int64)
        mats.append((V, V0))
    total = 0; newtot = [0] * len(divs)
    it = itertools.product((-2, 0, 2), repeat=n)
    while True:
        blk = list(itertools.islice(it, chunk))
        if not blk: break
        S = np.array(blk, dtype=np.int64).T; w = 2 ** (S == 0).sum(axis=0)
        oks = []; vals = []
        for k, (V, V0) in enumerate(mats):
            ok = ~np.any((V @ S) != 0, axis=0) if V.shape[0] else np.ones(S.shape[1], dtype=bool)
            val = -(V0 @ S)
            new = ok.copy()
            for o2, v2 in zip(oks, vals): new &= ~(o2 & (v2 == val))
            oks.append(ok); vals.append(val)
            x = int((w * new).sum()); total += x; newtot[k] += x
    K = Fraction(total, 4 ** n)
    if want_new: return K, {d: Fraction(x, 4 ** n) for (d, _), x in zip(divs, newtot) if x}
    return K

if __name__ == '__main__':
    if sys.argv[1] == 'check':
        import random
        from kval import K as Kdirect
        rnd = random.Random(1); cnt = 0
        cases = [(15, [5, 10, 3, 6, 9, 12]), (45, [5, 10, 15, 30, 9, 18, 27, 36]), (405, [6, 18, 27, 164, 244, 246, 297, 333]),
                 (105, [1, 2, 4, 8, 16, 32]), (135, [5, 10, 15, 30, 45, 90, 27]), (225, [1, 9, 25, 45, 75, 100, 3])]
        for L in (45, 75, 105, 135, 225, 315, 405, 525, 675):
            for _ in range(6):
                cases.append((L, [rnd.randrange(1, L) for _ in range(rnd.randint(3, 7))]))
        for L, C in cases:
            a = run(L, C); D = [c for c in C for _ in range(2)]
            ks, ko, _ = Kdirect(L, D)
            assert a == ks and ko == 0, (L, C, a, ks, ko); cnt += 1
        print(f"ktensor.py against kval.py (all signings): {cnt} decorations of pairs on moduli 15 to 675: equal")
    else:
        L = int(sys.argv[1]); C = [int(x) for x in sys.argv[2].split(',')]
        K, new = run(L, C, want_new=True)
        msg = ""
        if len(sys.argv) > 3: msg = "  expected " + sys.argv[3] + (": EQUAL" if K == Fraction(sys.argv[3]) else ": DIFFERENT")
        print(f"Z_{L}, pairs at {C} ({2 * len(C)} elements): K_same = {K} = {float(K):.9f}{msg}")
        print("   new values first met at: " + "; ".join(f"d={d}: {x}" for d, x in new.items()))
        print("   residues modulo the primes of L: " + "; ".join(f"{c}: " + ",".join(str(c % p) for p in factor(L)) for c in C))
