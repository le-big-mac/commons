# Referee's exact counter for large moduli: the same tensor model as core22.py, with sparse integer vectors.
# In the factor Z[x]/Phi_(p^k), for each t modulo s = p^(k-1) the p powers x^(i s + t) have the one relation "their sum
# is 0"; any p-1 of them are a basis of their span.  The omitted one is chosen among the residues that no element of
# the multisets uses, where there is one, so that the vectors stay short.  Candidates by a random projection, then
# every candidate verified on the full sparse vector (exact).
import numpy as np
import random
from core22 import factor, divisors, v3, epart, signs, sums

class Engine:
    def __init__(self, n, residues):
        self.n = n
        self.res = set(residues)
        self.plans = {}
        self.W = {}
        self.rng = random.Random(4711)
        self.vecs = {}
        self.projs = {}

    def plan(self, d):
        pl = self.plans.get(d)
        if pl is None:
            pl = []
            for p, k in sorted(factor(d).items()):
                q = p ** k
                s = q // p
                used = {r % q for r in self.res}
                omit = {}
                for t in range(s):
                    ch = p - 1
                    for i in range(p - 1, -1, -1):
                        if (i * s + t) not in used:
                            ch = i
                            break
                    omit[t] = ch
                pl.append((q, s, p, omit))
            self.plans[d] = pl
        return pl

    def vec(self, r, d):
        key = (r % d, d)
        v = self.vecs.get(key)
        if v is None:
            v = {(): 1}
            for (q, s, p, omit) in self.plan(d):
                rr = r % q
                t = rr % s
                i = rr // s
                if i != omit[t]:
                    fac = [(rr, 1)]
                else:
                    fac = [(j * s + t, -1) for j in range(p) if j != i]
                v = {kk + (ix,): c * c2 for kk, c in v.items() for ix, c2 in fac}
            self.vecs[key] = v
        return v

    def proj(self, r, d):
        key = (r % d, d)
        t = self.projs.get(key)
        if t is None:
            t = 0
            for kk, c in self.vec(r, d).items():
                w = self.W.get((d, kk))
                if w is None:
                    w = self.rng.randrange(-(1 << 30), 1 << 30)
                    self.W[(d, kk)] = w
                t += c * w
            self.projs[key] = t
        return t

    def exact_zero(self, elems, sgns, d):
        tot = {}
        for b, s in zip(elems, sgns):
            for kk, c in self.vec(b, d).items():
                tot[kk] = tot.get(kk, 0) + int(s) * c
        return not any(tot.values())

    def masks(self, A):
        m = len(A)
        S = signs(m)
        mk = {}
        for i, d in enumerate(divisors(self.n)):
            h = np.array([self.proj(b, d) for b in A], dtype=np.int64)
            cand = np.nonzero((S @ h) == 0)[0]
            bit = 1 << i
            for c in cand.tolist():
                if self.exact_zero(A, S[c], d):
                    mk[c] = mk.get(c, 0) | bit
        return mk

def row_counts(X, Y, Z, n, eng, mkX, mkY, mkZ, j0):
    """From the definition, for B = X + Y + Z (22 elements): the set III(B) of the signings bad at some d with
    v_3(d) > j0, then III \\ F_0 and III° = III \\ (F_0 + N'(B)).  A signing whose three parts are each bad at d is bad
    at d (a sum of zeros); every other candidate of the projection is verified on the full vector.
    Returns (|III|, |III \\ F_0|, |III°|, number of signings bad at d with a part that is not bad at d, the set III°)."""
    divs = divisors(n)
    SX, SY, SZ = signs(len(X)), signs(len(Y)), signs(len(Z))
    sx, sy, sz = sums(len(X)), sums(len(Y)), sums(len(Z))
    III = set()
    notparts = 0
    for i, d in enumerate(divs):
        if v3(d) <= j0:
            continue
        bit = 1 << i
        tx = SX @ np.array([eng.proj(b, d) for b in X], dtype=np.int64)
        ty = SY @ np.array([eng.proj(b, d) for b in Y], dtype=np.int64)
        tz = SZ @ np.array([eng.proj(b, d) for b in Z], dtype=np.int64)
        byval = {}
        for a, t in enumerate(tx.tolist()):
            byval.setdefault(t, []).append(a)
        tyl, tzl = ty.tolist(), tz.tolist()
        for k in range(len(tyl)):
            for l in range(len(tzl)):
                hit = byval.get(-(tyl[k] + tzl[l]))
                if hit:
                    for a in hit:
                        if (mkX.get(a, 0) & bit) and (mkY.get(k, 0) & bit) and (mkZ.get(l, 0) & bit):
                            III.add((a, k, l))
                        elif eng.exact_zero(list(X) + list(Y) + list(Z), list(SX[a]) + list(SY[k]) + list(SZ[l]), d):
                            III.add((a, k, l))
                            notparts += 1
    out0 = [(a, k, l) for (a, k, l) in III if sx[a] + sy[k] + sz[l] != 0]
    inN = set()
    if out0:
        arr = np.array(out0)
        for i, e in enumerate(divs):
            if v3(e) != 0:
                continue
            bit = 1 << i
            tx = SX @ np.array([eng.proj(b, e) for b in X], dtype=np.int64)
            ty = SY @ np.array([eng.proj(b, e) for b in Y], dtype=np.int64)
            tz = SZ @ np.array([eng.proj(b, e) for b in Z], dtype=np.int64)
            tot = tx[arr[:, 0]] + ty[arr[:, 1]] + tz[arr[:, 2]]
            for r in np.nonzero(tot == 0)[0].tolist():
                a, k, l = out0[r]
                if (a, k, l) in inN:
                    continue
                if (mkX.get(a, 0) & bit) and (mkY.get(k, 0) & bit) and (mkZ.get(l, 0) & bit):
                    inN.add((a, k, l))
                elif eng.exact_zero(list(X) + list(Y) + list(Z), list(SX[a]) + list(SY[k]) + list(SZ[l]), e):
                    inN.add((a, k, l))
    IIIo = set(out0) - inN
    return len(III), len(out0), len(IIIo), notparts, IIIo
