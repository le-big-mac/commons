# Referee's recomputation of the constants of Lemmas B, C, C', Theorem R1064 and Theorem R1244, by brute force.
import itertools
from math import comb
def vecs_of(total, caps):
    if not caps:
        if total == 0: yield ()
        return
    for a in range(min(total, caps[0]) + 1):
        for rest in vecs_of(total - a, caps[1:]): yield (a,) + rest
def equal_sum_signings(sizes):
    # signings of one full group with the given sizes that have five equal class sums and total not 0
    r = sum(sizes); out = []
    bounds = [0]
    for s in sizes: bounds.append(bounds[-1] + s)
    for t in itertools.product((1, -1), repeat=r):
        sums = [sum(t[bounds[i]:bounds[i + 1]]) for i in range(5)]
        if len(set(sums)) == 1 and sums[0] != 0: out.append(t)
    return out, bounds
def weight_table(sizes, zsize, wfun):
    sg, bounds = equal_sum_signings(sizes)
    res = {}
    for zv in vecs_of(zsize, list(sizes)):
        idx = [bounds[i] + k for i in range(5) for k in range(zv[i])]
        res[zv] = sum(wfun(-sum(t[i] for i in idx)) for t in sg)
    return len(sg), res
w6 = lambda tau: comb(6, (6 + tau) // 2)
w4 = lambda tau: comb(4, (4 + tau) // 2)
# Lemma B (2)
n, res = weight_table((4, 4, 2, 2, 2), 4, w6)
bad = [zv for zv, v in res.items() if v != 2 * (96 + 36 * (zv[0] + zv[1]) - 4 * zv[0] * zv[1])]
print("(4,4,2,2,2): signings", n, "; formula 2*(96+36(p+q)-4pq) differs at", bad, "; largest", max(res.values()), "at", [zv for zv, v in res.items() if v == max(res.values())])
n, res = weight_table((6, 2, 2, 2, 2), 4, w6)
byp = {}
for zv, v in res.items(): byp.setdefault(zv[0], set()).add(v)
print("(6,2,2,2,2): signings", n, "; weights by the number p of elements of Z in the class of six:", {p: sorted(s) for p, s in sorted(byp.items())})
Wp = {"N_5 empty": 14 + 28 * 21, "(4,4,2,2,2)": 14 + 480 + 32, "(6,2,2,2,2)": 14 + 492 + 30, "seven others": 14 + 20 * 21}
print("W+ by case:", Wp, "max", max(Wp.values()), "; with 22 for N_5 empty:", 22 * 21, "max", max(22 * 21, 526, 536, 434), "; |S'|:", max(Wp.values()) + 136, max(22 * 21, 526, 536, 434) + 136)
# Theorem R1244 (ii)
for sizes in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    n, res = weight_table(sizes, 4, w4)
    mx = max(res.values())
    print(sizes, ": signings", n, "; largest weight", mx, "at", [zv for zv, v in res.items() if v == mx], "; second", sorted(set(res.values()))[-2])
print("W(A) for (12,4,4):", max(118 * 6, 512 + 48, 552 + 48, 520 + 48, 70 * 6 + 48), "; with 96 for N_5 empty (Remark N16'):", max(96 * 6, 512 + 48, 552 + 48, 520 + 48, 70 * 6 + 48))
# Lemma C (H): vectors
def allowed(r):
    out = []
    for a in itertools.combinations_with_replacement(range(4, 0, -1), 5):
        if sum(a) != r: continue
        par = set(x % 2 for x in a)
        if par == {0}: out.append(a)
        elif par == {0, 1} and all(x == 4 for x in a if x % 2 == 0) and all(x == 3 for x in a if x % 2): out.append(a)
    return out
for r in (10, 14, 16): print("r =", r, "vectors with positive entries at most 4 allowed by (H):", allowed(r))
# Lemma C, C': the counts by type under (4,4,4,4,4), from the conditions on the sums (class by class)
cols = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]
types = [c for c in itertools.combinations_with_replacement(cols, 5) if sum(x[0] for x in c) == 10 and sum(x[1] for x in c) == 6]
def nsign(k, s):  # signings of k elements with sum s
    return comb(k, (k + s) // 2) if abs(s) <= k and (k + s) % 2 == 0 else 0
best = {"a_both": 0, "a_one_sided": 0, "b1": 0, "b2": 0}
for ty in types:
    for u in (1, -1):
        # kind (a), both sides: in every class sigma(X_t) - sigma(Z_t) = 2u = sigma(X_t) - sigma(Y_t)
        prod = 1; prod1 = 1
        for (x, y, z) in ty:
            c = 0; c1 = 0
            for sx in range(-x, x + 1):
                for sz in range(-z, z + 1):
                    if sx - sz != 2 * u: continue
                    c1 += nsign(x, sx) * nsign(z, sz)
                    c += nsign(x, sx) * nsign(z, sz) * nsign(y, sx - 2 * u)
            prod *= c; prod1 *= c1
        best["a_both"] = max(best["a_both"], prod)
        # one-sided: eta' with five equal sums 2u on X u Z, times the signings of Y with sum tau: weight
        # (computed exactly: sum over eta' of w(tau)), by a polynomial in the sum on Z
        from collections import Counter
        dist = Counter({0: 1})
        for (x, y, z) in ty:
            nd = Counter()
            for sx in range(-x, x + 1):
                for sz in range(-z, z + 1):
                    if sx - sz != 2 * u: continue
                    k = nsign(x, sx) * nsign(z, sz)
                    if k:
                        for s0, c0 in dist.items(): nd[s0 + sz] += c0 * k
            dist = nd
        wsum = sum(c0 * nsign(6, s0) for s0, c0 in dist.items())
        best["a_one_sided"] = max(best["a_one_sided"], wsum)
    kyz = [y + z for (x, y, z) in ty]
    if all(v == 2 for v in kyz):
        for w in (1, -1):
            # (b1): eps = w on Y, -w on Z; eta' = (eps|X, w on Z) has five equal sums 2u on X u Z, sigma(X) != sigma(Z) = -4w
            tot = 0
            for u in (1, -1):
                prod = 1
                for (x, y, z) in ty: prod *= nsign(x, 2 * u - z * w)
                tot += prod
            best["b1"] = max(best["b1"], tot)
            # (b2): theta = (eps|X, -w on Y) has five equal sums 2u on X u Y and sigma(X) = -4w
            tot = 0
            for u in (1, -1):
                # sigma(X) = sum_t (2u + y_t w) = 10u + 6w must be -4w: u = -w
                if 10 * u + 6 * w != -4 * w: continue
                prod = 1
                for (x, y, z) in ty: prod *= nsign(x, 2 * u + y * w)
                tot += prod
            best["b2"] = max(best["b2"], tot)
print("types under (4,4,4,4,4):", len(types), "; per u: largest number of signings with the two-sided conditions of Lemma C':", best["a_both"], "; largest one-sided weight (Lemma C: 240 per u):", best["a_one_sided"], "; (b1) with five equal sums, both w:", best["b1"], "(text: 8, plus 2 with fourteen equal signs); (b2), both w:", best["b2"], "(text: 16)")
# the theorems
E = 2 * sum(comb(10, (10 + s) // 2) * comb(6, (6 + s) // 2) * comb(4, (4 + s) // 2) for s in (2, 4))
print("|E| (10,6,4) =", E, "; C(20,10) =", comb(20, 10))
for name, iii, s in (("0", 4968, 738), ("U", 4944, 738), ("N", 4968, 672), ("U+N", 4944, 672)):
    for c in (2076, 2048):
        m = max(518 + 2178, s + c); row = E + iii + m
        print("road", name, "with", c, ": S'+N' <=", m, "row", row, "bad", row + comb(20, 10), "below 219190:", 219190 - row - comb(20, 10), "; closed as long as N' <=", 34434 - E - iii - s)
print("heavy (4,4,4,4,4):", E + 4968 + 102 + 2178, "; without Fact E16:", E + 4968 + max(638 + 2178, 738 + 2076))
E2 = 2 * sum(comb(12, (12 + s) // 2) * comb(4, (4 + s) // 2) ** 2 for s in (2, 4))
for c in (2076, 2048):
    print("(12,4,4): |E| =", E2, "; 36*146 =", 36 * 146, "; with", c, ":", E2 + 5256 + max(708 + c, 560 + 2178), "bad", E2 + 5256 + max(708 + c, 560 + 2178) + comb(20, 10), "; with 600 for 708:", E2 + 5256 + max(600 + c, 560 + 2178), "; closed as long as N' <=", 34434 - E2 - 5256 - 708)
