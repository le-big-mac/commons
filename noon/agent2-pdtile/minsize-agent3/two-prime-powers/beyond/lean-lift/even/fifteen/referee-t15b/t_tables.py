# The referee's recomputation of the constants and tables of the main case (from the text's definitions).
from math import comb
from itertools import combinations_with_replacement, product
print("2*C(13,7) =", 2 * comb(13, 7), " 2*C(11,6) =", 2 * comb(11, 6), " 2*C(9,5) =", 2 * comb(9, 5), " 2*C(5,3) =", 2 * comb(5, 3), " 2*C(3,2) =", 2 * comb(3, 2))
print("not heavy at 5: 756+32+254+20+20+2+6 =", 756 + 32 + 254 + 20 + 20 + 2 + 6, " with 3432:", 3432 + 756 + 32 + 254 + 20 + 20 + 2 + 6)
print("heavy at 5: 924+252+20+20+6 =", 924 + 252 + 20 + 20 + 6, " with 3432:", 3432 + 924 + 252 + 20 + 20 + 6, " five sets:", 3432 + 924 + 252 + 20 + 6)
from fractions import Fraction
print("4654/32768 =", Fraction(4654, 32768), " 1204 =", 924 + 254 + 20 + 6)
def parts_exact(n, k, mxp=None):
    if mxp is None: mxp = n
    if k == 0:
        if n == 0: yield ()
        return
    for f in range(min(n - (k - 1), mxp), 0, -1):
        for r in parts_exact(n - f, k - 1, f):
            yield (f,) + r
def parts_any(n, mxp=None):
    if mxp is None: mxp = n
    if n == 0: yield (); return
    for f in range(min(n, mxp), 0, -1):
        for r in parts_any(n - f, f):
            yield (f,) + r
def Z(R): return comb(R, R // 2) if R % 2 == 0 else 0
# first tool: pure powers of 5; full groups with sizes of one parity; common sum s of that parity, |s| <= least size
def group_terms(sizes):
    if len({x % 2 for x in sizes}) != 1: return {}
    out = {}
    lo = min(sizes)
    for s in range(-lo, lo + 1):
        if (s - lo) % 2 == 0:
            pr = 1
            for r in sizes: pr *= comb(r, (r + s) // 2)
            out[s] = pr
    return out
def pure5(m, nonzero):
    rows = []
    allg = [g for tot in range(5, m + 1) for g in parts_exact(tot, 5)]
    for k in (1, 2):
        for gs in combinations_with_replacement(allg, k):
            tot = sum(sum(g) for g in gs)
            if tot > m: continue
            R = m - tot
            terms = [group_terms(g) for g in gs]
            if any(not t for t in terms):
                val = 0
            else:
                val = 0
                for ss in product(*[list(t.items()) for t in terms]):
                    if nonzero and sum(s for s, _ in ss) == 0: continue
                    pr = 1
                    for _, c in ss: pr *= c
                    val += pr
                val *= Z(R)
            rows.append((val, gs, R))
    rows.sort(key=lambda x: -x[0])
    return rows
r = pure5(14, True)
print("fourteen, pure powers of 5, sum not 0 (at most two full groups fit):", [(v, g, R) for v, g, R in r if v >= 12])
r = pure5(9, False)
print("nine, pure powers of 5:", [(v, g, R) for v, g, R in r if v > 0])
r = pure5(15, False)
print("fifteen, pure powers of 5, the first:", [(v, g, R) for v, g, R in r[:4]])
# second tool
def W(R, om, extra=None):
    best = 1 if R == 0 else 0
    for pt in parts_any(R):
        pr = 1
        for x in pt: pr *= om.get(x, 0)
        best = max(best, pr)
    if extra and R in extra: best = max(best, extra[R])
    return best
def level(m, q, n, om, extra=None):
    rows = []
    for R in range(0, m - q + 1):
        for sizes in parts_exact(m - R, q):
            if 1 not in sizes: continue
            pr = 2
            for x in sizes:
                if x >= 2: pr *= n.get(x, 0)
            rows.append((pr * W(R, om, extra), sizes, R))
    rows.sort(key=lambda x: -x[0])
    return rows
n_any = {2: 0, 3: 3, 4: 1, 5: 10}; om_any = {1: 0, 2: 2, 3: 0, 4: 6}
n_5 = dict(n_any); n_5.update({6: 3, 7: 35, 8: 10, 9: 127}); om_5 = dict(om_any); om_5.update({5: 2, 6: 20, 7: 6, 8: 70})
print("n(3) = C(3,2) =", comb(3, 2), " n(5) = C(5,3) =", comb(5, 3), " n(7) = C(7,4) =", comb(7, 4), " omega(4) =", comb(4, 2), " omega(6) =", comb(6, 3), " omega(8) =", comb(8, 4))
r = level(14, 7, n_5, om_5, extra={7: 2})
print("fourteen, level of 7, a full group with a single element:", [(v, s, R) for v, s, R in r if v > 0], " structures gone through:", len(r))
r = level(14, 11, n_any, om_any)
print("fourteen, level of 11:", [(v, s, R) for v, s, R in r])
r = level(14, 13, n_any, om_any)
print("fourteen, level of 13:", [(v, s, R) for v, s, R in r])
r = level(15, 11, n_any, om_any)
print("fifteen, level of 11:", [(v, s, R) for v, s, R in r])
r = level(15, 13, n_any, om_any)
print("fifteen, level of 13:", [(v, s, R) for v, s, R in r])
r = level(15, 7, n_5, om_5)
print("fifteen, level of 7, the first:", [(v, s, R) for v, s, R in r[:6]])
# the 20 of Theorem 2 by the pattern (w, v', s)
cnt = {}
for w in (1, -1):
    for v in (1, -1):
        for s in (1, -1):
            z = s + w + v
            ways = comb(3, (3 + z) // 2)
            tot = 3 * w + 7 * v + 5 * s
            cnt[abs(tot)] = cnt.get(abs(tot), 0) + ways
print("the 20 signings of Y_7 by |sum|:", dict(sorted(cnt.items())), "together", sum(cnt.values()))
