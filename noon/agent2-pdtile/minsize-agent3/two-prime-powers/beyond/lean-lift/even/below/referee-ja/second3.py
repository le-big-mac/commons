# Second look (referee ja): the decoration of 28 elements on Z_175 (pairs for 5 on two levels, pairs for 7):
# K_same by every tuple of the sums of its fourteen pairs (each tuple with its number of signings), every divisor of 175,
# integer vectors modulo Phi_d (my own jalib; no residues modulo a prime).  Then the ratios through the identity (iii).
from fractions import Fraction as F
from math import comb
import numpy as np, re
from jalib import divisors, vecs

M = 175
def crt(a, b):   # = a mod 25, = b mod 7
    return next(t for t in range(M) if t % 25 == a and t % 7 == b)
els = [crt(t, 0) for t in (1, 2, 3, 4, 5, 10, 15, 20)] + [crt(0, u) for u in range(1, 7)]
print("the fourteen elements, each taken twice:", els)
assert len(set(els)) == 14 and all(e % M != 0 for e in els)
r = 28

def Ksame_pairs(els, M):
    k = len(els)
    lo = min(k, 10)
    hi = k - lo
    # rows: all tuples of the last `lo` pair sums in {-2, 0, 2}, with weights 1, 2, 1
    idx = np.arange(3 ** lo)
    dig = np.stack([(idx // 3 ** j) % 3 for j in range(lo)], axis=1)
    S_lo = (dig - 1) * 2
    w_lo = np.prod(np.where(dig == 1, 2, 1), axis=1).astype(np.int64)
    divs = divisors(M)
    V = {d: vecs(d)[[e % d for e in els], :] for d in divs}
    Ktot = 0
    wsum = 0
    cnt = {}
    for c in range(3 ** hi):
        dg = [(c // 3 ** j) % 3 for j in range(hi)]
        s_hi = [(t - 1) * 2 for t in dg]
        w_hi = 1
        for t in dg:
            w_hi *= 2 if t == 1 else 1
        w = w_lo * w_hi
        wsum += int(w.sum())
        seen = []
        for d in divs:
            base = np.zeros(V[d].shape[1], dtype=np.int64)
            for j in range(hi):
                base += s_hi[j] * V[d][lo + j]
            Q = S_lo @ V[d][:lo] + base
            ex = ~Q[:, 1:].any(axis=1) if Q.shape[1] > 1 else np.ones(len(idx), dtype=bool)
            val = -Q[:, 0]
            new = ex.copy()
            for (e2, v2) in seen:
                new &= ~(e2 & (v2 == val))
            seen.append((ex, val))
            assert (val[new] % 2 == 0).all()          # r is even: every value of a decoration of pairs is even
            Ktot += int(w[new].sum())
            if d != 1:
                vv = val[new]; ww = w[new]
                for v in np.unique(vv):
                    cnt[int(v)] = cnt.get(int(v), 0) + int(ww[vv == v].sum())
            else:
                assert ex.all()
    assert wsum == 2 ** (2 * k)
    return F(Ktot, 2 ** (2 * k)), cnt

# self-tests on known values: pairs for 5 (129/128), pairs for 5 on two levels (2065/2048), pairs for 5 and 7 on Z_35 (264321/262144)
K5, _ = Ksame_pairs([1, 2, 3, 4], 5)
K25, _ = Ksame_pairs([1, 2, 3, 4, 5, 10, 15, 20], 25)
K35, _ = Ksame_pairs([next(t for t in range(35) if t % 5 == a and t % 7 == 0) for a in range(1, 5)] +
                     [next(t for t in range(35) if t % 5 == 0 and t % 7 == u) for u in range(1, 7)], 35)
print("self-tests: K_same =", K5, K25, K35)
assert (K5, K25, K35) == (F(129, 128), F(2065, 2048), F(264321, 262144))

K, cnt = Ksame_pairs(els, M)
print("Z_175, r = 28: K_same - 1 =", K - 1, "= %.10f" % float(K - 1))
assert K - 1 == F(36881, 4194304)
assert sum(cnt.values()) == (K - 1) * 2 ** r
print("values other than v_1 with their numbers of signings:", sorted(cnt.items()))
s = F(9271, 10 ** 6)
print("(K_same - 1)/0.009271 = %.6f" % float((K - 1) / s))
assert K - 1 < s

def ratio(h):
    # identity (iii): |N'| of h copies of 0 beside the decoration (h even), against 0.009271*c_h*2^(h+r)
    num = sum(c * comb(h, (h + v) // 2) for v, c in cnt.items() if abs(v) <= h and (h + v) % 2 == 0)
    return F(num, 1) / (s * comb(h, h // 2) * 2 ** r)
for h in (2, 10, 22, 100, 208, 210, 212, 214, 1000, 2000):
    print("  h = %d (m = %d): |N'|/(0.009271*c_h*2^m) = %.6f" % (h, h + r, float(ratio(h))))
least = next(h for h in range(2, 2000, 2) if ratio(h) > F(9, 10))
print("least even h with ratio above 0.9:", least, "; increasing in even h from 2 to 2000:", all(ratio(h + 2) > ratio(h) for h in range(2, 2000, 2)))
assert least == 212
assert F(93755, 10 ** 5) < ratio(1000) < F(93765, 10 ** 5)
assert all(ratio(h) < 1 for h in range(2, 4002, 2))
print("asserted: 212; the ratio at 1000 copies rounds to 0.9376; below 1 for every even h up to 4000")

print("== searches for the statement of Remark J7 in other texts (stems, line breaks taken out)")
E = '/home/agent3/lean/lift-check/even/'
for name, path in [('limits', 'limit/limits.md'), ('kconst/one', 'kconst/one/result.md'), ('root/three', 'root/three/result.md'),
                   ('quarter/two', 'quarter/two/result.md'), ('T24', 'round24e/t24/result.final.md'), ('plan', 'below/plan/plan-below.md'),
                   ('combination', 'kpairs/combination-pairs.final.md')]:
    src = ' '.join(open(E + path, encoding='utf-8').read().split())
    for st in ("at most three other", "at most 3 other", "three other elements", "all but three", "all but at most three", "all but at most 3",
               "fewer than four", "at least four elements", "r ≤ 3", "m − 3 copies", "(m−3", "23 of 26"):
        n = src.count(st)
        if n:
            a = src.find(st)
            print("  [%s] %d x '%s': ...%s..." % (name, n, st, src[max(0, a - 100): a + 140]))
print("DONE")
