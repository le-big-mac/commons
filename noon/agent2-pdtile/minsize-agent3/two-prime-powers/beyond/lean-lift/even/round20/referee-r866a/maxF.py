# maxF.py -- the function F of the proof of Lemma III866, from the text's definition:
#   F = sum_v [ prod_t (o_t(v) + zeta_t(v)) - prod_t zeta_t(v) ],  zeta_t(v) = Z_t for v < m_t, zbar_t for v >= m_t,
#   o_t(v) = 0 for v < m_t, sum_v o_t(v) <= obar_t.
# (1) the 13 weak orders (G); (2) the largest F over ALL first levels and ALL distributions on L levels, without Steps 1, 2;
# (3) the same for two classes (eight and six; eight and eight); (4) the largest F by the 3-split of the class of eight.
import sys
from itertools import product
import numpy as np

L = int(sys.argv[1]) if len(sys.argv) > 1 else 5


def G(levels, Z, ob, zb):
    tot = 0
    for v in sorted(set(levels)):
        a = 1
        b = 1
        for t in range(len(levels)):
            ze = Z[t] if v < levels[t] else zb[t]
            a *= (ob[t] if v == levels[t] else 0) + ze
            b *= ze
        tot += a - b
    return tot


def weak_orders(k):
    out = set()
    for lv in product(range(k), repeat=k):
        s = sorted(set(lv))
        out.add(tuple(s.index(x) for x in lv))
    return sorted(out)


Z3, O3, B3 = (70, 20, 20), (8, 2, 2), (24, 8, 8)
vals = {w: G(w, Z3, O3, B3) for w in weak_orders(3)}
print("(1) the weak orders of (a_C, a_1, a_2) as ranks, with G:")
for w, g in sorted(vals.items(), key=lambda x: -x[1]):
    print("   ", w, g)
print("    number of weak orders:", len(vals), " largest G:", max(vals.values()), " second:", sorted(set(vals.values()))[-2])
assert len(vals) == 13 and max(vals.values()) == 4544
text = {(0, 1, 2): 4544, (1, 0, 2): 4464, (2, 0, 1): 4432, (0, 1, 1): 4064, (1, 0, 1): 3824, (1, 0, 0): 3032, (0, 0, 1): 2944, (0, 0, 0): 1664}
for w, g in text.items():
    assert vals[w] == g, (w, g, vals[w])
    w2 = (w[0], w[2], w[1])
    assert vals[w2] == g
print("    the text's eight values (and their images under the exchange of K_1, K_2) are equal to mine: yes")


def comps(total, parts):
    if parts == 0:
        yield ()
        return
    for x in range(total + 1):
        for r in comps(total - x, parts - 1):
            yield (x,) + r


def choices(Z, ob, zb, strict):
    """all (zeta, o) on L levels: m in 0..L (L = no level), o supported on v >= m with sum <= ob.
    strict: only those with m = the least level of the support (or o = 0 and m = L)."""
    ze, oo = [], []
    for m in range(L + 1):
        zeta = [Z if v < m else zb for v in range(L)]
        for tail in comps(ob, L - m):
            o = (0,) * m + tail
            if strict:
                if m < L and o[m] == 0:
                    continue
                if m == L and any(o):
                    continue
            ze.append(zeta)
            oo.append(o)
    return np.array(ze, dtype=np.int64), np.array(oo, dtype=np.int64)


def maxF(cls, strict):
    arrs = [choices(Z, ob, zb, strict) for (Z, ob, zb) in cls]
    letters = 'ijk'[:len(arrs)]
    A = [ze + o for ze, o in arrs]
    Zs = [ze for ze, o in arrs]
    sub = ','.join(l + 'v' for l in letters) + '->' + letters
    F = np.einsum(sub, *A) - np.einsum(sub, *Zs)
    n = 1
    for a in A:
        n *= len(a)
    return int(F.max()), n


for strict in (False, True):
    mx, n = maxF([(70, 8, 24), (20, 2, 8), (20, 2, 8)], strict)
    print("(2) eight, six, six on %d levels, %s: %d choices, largest F = %d" % (L, "m_t = least level of O" if strict else "all m_t <= support", n, mx))
    assert mx == 4544
for name, cls, want in (("eight, six", [(70, 8, 24), (20, 2, 8)], 208), ("eight, eight", [(70, 8, 24), (70, 8, 24)], 752),
                        ("six, six, six", [(20, 2, 8)] * 3, 1248)):
    mx, n = maxF(cls, False)
    print("(3) %s: %d choices, largest F = %d (the texts' number: %d)" % (name, n, mx, want))
print("    two classes by the order: eight before six", G((0, 1), (70, 20), (8, 2), (24, 8)), " six before eight", G((1, 0), (70, 20), (8, 2), (24, 8)),
      " equal", G((0, 0), (70, 20), (8, 2), (24, 8)), " (T16's Remark P86': 208, 204, 128)")
print("    two eights: different levels", G((0, 1), (70, 70), (8, 8), (24, 24)), " equal", G((0, 0), (70, 70), (8, 8), (24, 24)))
print("(4) by the 3-split of the class of eight (obar, zbar from Lemma L8; (6,1,1): all o + z <= 8; O empty: obar = 0):")
bysplit = {'(4,2,2)': [(8, 24)], '(6,2)': [(4, 16)], '(5,3)': [(8, 6)], '(6,1,1)': [(o, 8 - o) for o in range(9)], '(4,3,1)': [(6, 0)],
           '(3,3,2)': [(6, 4)], 'O empty': [(0, 70)]}
for name, lst in bysplit.items():
    best = {}
    for ob, zb in lst:
        for w in weak_orders(3):
            g = G(w, Z3, (ob, 2, 2), (zb, 8, 8))
            best[w] = max(best.get(w, 0), g)
        mx, n = maxF([(70, ob, zb), (20, 2, 8), (20, 2, 8)], False)
        assert mx == max(G(w, Z3, (ob, 2, 2), (zb, 8, 8)) for w in weak_orders(3)), (name, ob, zb)
    top = max(best.values())
    print("    %-8s largest %d at the orders %s" % (name, top, [w for w in best if best[w] == top]))
