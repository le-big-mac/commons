# Referee: K_same of a decoration of pairs, by the sums of the pairs (exact), and through Lemma J1 (iii) the number
# |N'| of "h copies of 0 beside the decoration" for large h.  NOT a count of signings of the large multisets:
# it uses the identity (iii), which refcount.py confirms on small multisets.
from fractions import Fraction as Fr
from math import comb, gcd
import numpy as np
from reflib import field_for, divisors, deco_values, deco_counts


def pair_values(E, M):
    q, w = field_for(M)
    r = 2 * len(E)
    assert q > 4 * r
    wt = np.ones(1, dtype=np.int64)
    for _ in E:
        wt = np.concatenate((wt, 2 * wt, wt))
    out = []
    for d in divisors(M):
        first = None
        for k in range(M):
            if M // gcd(k, M) != d:
                continue
            v = np.zeros(1, dtype=np.int64)
            for e in E:
                c = 2 * pow(w, (k * e) % M, q)
                v = np.concatenate((v - c, v, v + c))
            v %= q
            if first is None:
                first = v
                c0 = np.where(v > q // 2, v - q, v)
                ok = np.abs(c0) <= r
            else:
                ok &= (v == first)
            if not ok.any():
                break
        out.append((d, ok, -c0))
    return wt, out


def summary(E, M):
    r = 2 * len(E)
    wt, vals = pair_values(E, M)
    assert int(wt.sum()) == 2 ** r
    seen = []
    Ksum = 0
    cnt = {}
    for (d, ex, val) in vals:
        new = ex.copy()
        for (e2, v2) in seen:
            new &= ~(e2 & (v2 == val))
        seen.append((ex, val))
        assert (val[new] % 2 == 0).all()
        Ksum += int(wt[new].sum())
        if d != 1:
            vv = val[new]
            ww = wt[new]
            for v in np.unique(vv):
                cnt[int(v)] = cnt.get(int(v), 0) + int(ww[vv == v].sum())
    return r, Ksum, cnt


def crt(a, pa, b, pb):
    for t in range(pa * pb):
        if t % pa == a and t % pb == b:
            return t


# self-test against the listing of every signing of the decoration
E = [7, 14, 21, 28, 5, 30]
r, Ksum, cnt = summary(E, 35)
D = E + E
S_all, S_new, K2 = deco_counts(deco_values(D, 35), len(D), 10)
assert K2 == Ksum, (K2, Ksum)
assert S_new == sum(c * comb(10, (10 + v) // 2) for v, c in cnt.items() if abs(v) <= 10), "self-test of the weights"
print("self-test: pairs by sums = every signing, K and the count for h = 10, on six pairs modulo 35 (asserted)")

designs = {
    "pairs for 5 on Z_5 (r = 8)": ([1, 2, 3, 4], 5),
    "pairs for 5 on two levels, Z_25 (r = 16)": ([1, 2, 3, 4, 5, 10, 15, 20], 25),
    "pairs for 5 and pairs for 7, Z_35 (r = 20)": ([crt(t, 5, 0, 7) for t in range(1, 5)] + [crt(0, 5, u, 7) for u in range(1, 7)], 35),
    "pairs for 5 on two levels and pairs for 7, Z_175 (r = 28)":
        ([crt(t, 25, 0, 7) for t in range(1, 5)] + [crt(5 * t, 25, 0, 7) for t in range(1, 5)] + [crt(0, 25, u, 7) for u in range(1, 7)], 175),
}
for name, (E, M) in designs.items():
    assert len(set(E)) == len(E) and all(e % M != 0 for e in E)
    r, Ksum, cnt = summary(E, M)
    k1 = Fr(Ksum - 2 ** r, 2 ** r)
    assert k1 < Fr(9271, 10 ** 6), "Theorem V (a) fails on this decoration"
    print("%s: K_same - 1 = %s = %.10f ; /0.009271 = %.4f ; against 0.9*0.009271 = 0.0083439: %s"
          % (name, k1, float(k1), float(k1 / Fr(9271, 10 ** 6)), "above" if k1 > Fr(9, 10) * Fr(9271, 10 ** 6) else "below"))
    line = []
    first90 = None
    for h in list(range(2, 2001, 2)) + [10000]:
        Np = sum(c * comb(h, (h + v) // 2) for v, c in cnt.items() if abs(v) <= h)
        ratio = Fr(Np * 10 ** 6, 9271 * comb(h, h // 2) * 2 ** r)
        assert ratio < 1, ("(J2) exceeded", name, h)
        if first90 is None and ratio > Fr(9, 10):
            first90 = h
        if h in (2, 10, 22, 30, 100, 300, 1000, 2000, 10000):
            line.append("h=%d: %.4f" % (h, float(ratio)))
    print("   |N'|/(0.009271 c_h 2^m) for h copies beside it, by the identity (iii):", "; ".join(line))
    print("   least even h with ratio above 0.9:", first90, "(m = h + %d)" % r if first90 else "")
