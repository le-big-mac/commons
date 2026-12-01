# Referee b: the finite lists of the text, formed from the text's definitions (no author's code).
# (1) Tool 2's list at the prime 7 for eighteen elements
# (2) Tool 1 at one level of 5: thirteen and ten elements (exact numbers of signings bad at 5^k)
# (3) weights of the signings with five equal sums, for every vector of Y, by formula and by brute force
# (4) Lemma S64: the two-sided product for every pair (y, z), and brute force for some
import sys, itertools
from math import comb
from functools import lru_cache

def Zc(r):
    return comb(r, r // 2) if r % 2 == 0 else 0

# ---------- (1) Tool 2 at 7 ----------
n7 = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 126}
om = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70}

def parts(total, k, maxpart=None):
    # partitions of total into exactly k positive parts, non-increasing
    if maxpart is None:
        maxpart = total
    if k == 0:
        if total == 0:
            yield ()
        return
    for first in range(min(total - (k - 1), maxpart), 0, -1):
        for rest in parts(total - first, k - 1, first):
            yield (first,) + rest

def gfactor(sizes):
    v = 2
    for r in sizes:
        if r >= 2:
            v *= n7[r]
    return v

def groups_with_single(q, maxsize):
    out = []
    for tot in range(q, maxsize + 1):
        for p in parts(tot, q):
            if p[-1] == 1:
                out.append(p)
    return out

@lru_cache(None)
def W(R):
    # largest product over ways to distribute R elements over subclasses U of groups that are not full
    # (factor om(|U|)) and further full groups with a single element (factor 2*prod n)
    if R == 0:
        return 1
    best = 0
    for u in range(1, R + 1):
        if u in om:
            best = max(best, om[u] * W(R - u))
    for g in groups_with_single(7, R):
        best = max(best, gfactor(g) * W(R - sum(g)))
    return best

def tool2_list():
    rows = []
    for g in groups_with_single(7, 18):
        R = 18 - sum(g)
        rows.append((gfactor(g) * W(R), g, R))
    rows.sort(reverse=True)
    return rows

# ---------- (2) Tool 1 at one level of 5, exact ----------
def full_count(sizes, s):
    v = 1
    for r in sizes:
        if (r + s) % 2 or abs(s) > r:
            return 0
        v *= comb(r, (r + s) // 2)
    return v

def tool1_structures(m):
    # a structure: a multiset of full groups (5 positive sizes each) and a partition of the rest into subclasses
    # returns list of (number of signings bad at 5^k, number outside F_0, description)
    res = []
    fullgroups = []
    for tot in range(5, m + 1):
        for p in parts(tot, 5):
            fullgroups.append(p)
    def rec(start, left, chosen):
        # rest: all partitions of left into occupied subclasses of non-full groups (any sizes; odd -> 0)
        for restp in all_partitions(left):
            res.append(evaluate(chosen, restp))
        for gi in range(start, len(fullgroups)):
            g = fullgroups[gi]
            if sum(g) <= left:
                rec(gi, left - sum(g), chosen + [g])
    def evaluate(chosen, restp):
        zr = 1
        for u in restp:
            zr *= Zc(u)
        tot = 0
        tot_out = 0
        ranges = [range(-min(g), min(g) + 1) for g in chosen]
        for ss in itertools.product(*ranges):
            v = 1
            for g, s in zip(chosen, ss):
                v *= full_count(g, s)
                if v == 0:
                    break
            tot += v
            if sum(ss) != 0:
                tot_out += v
        return (tot * zr, tot_out * zr, tuple(chosen), tuple(restp))
    rec(0, m, [])
    return res

@lru_cache(None)
def all_partitions(n):
    out = []
    for k in range(0, n + 1):
        for p in parts(n, k):
            out.append(p)
    return tuple(out)

# ---------- (3) weights ----------
def wt(tau):
    return comb(4, (4 + tau) // 2)

def vectors(sizes, k):
    # all vectors p with 0 <= p_t <= sizes_t, sum k
    out = []
    for p in itertools.product(*[range(min(r, k) + 1) for r in sizes]):
        if sum(p) == k:
            out.append(p)
    return out

def weight_formula(sizes, p):
    # signings with five equal sums q = 2u (u = +-1): in class of r elements exactly (r-2)/2 signs -u.
    # weight of eta: w(tau), tau = -sum over Y of eta = -u*(4 - 2m), m = number of signs -u on Y
    total = 0
    for u in (1, -1):
        # distribution of m by classes
        dist = {0: 1}
        for r, pt in zip(sizes, p):
            k = (r - 2) // 2
            nd = {}
            for mt in range(0, pt + 1):
                ways = comb(pt, mt) * (comb(r - pt, k - mt) if 0 <= k - mt <= r - pt else 0)
                if ways:
                    for m0, c0 in dist.items():
                        nd[m0 + mt] = nd.get(m0 + mt, 0) + c0 * ways
            dist = nd
        for m, c in dist.items():
            total += c * wt(-u * (4 - 2 * m))
    return total

def weight_brute(sizes, p):
    import numpy as np
    m = sum(sizes)
    idx = np.arange(1 << m, dtype=np.int64)
    signs = [1 - 2 * ((idx >> k) & 1) for k in range(m)]
    pos = 0
    cls = []
    for r in sizes:
        cls.append(list(range(pos, pos + r)))
        pos += r
    sums = [sum(signs[k] for k in c) for c in cls]
    ok = np.ones(1 << m, dtype=bool)
    for s in sums[1:]:
        ok &= (s == sums[0])
    ok &= (sums[0] != 0)
    Y = []
    for c, pt in zip(cls, p):
        Y += c[:pt]
    tau = -sum(signs[k] for k in Y)
    wtab = np.array([wt(t) if t % 2 == 0 else 0 for t in range(-4, 5)])
    return int(wtab[tau[ok] + 4].sum()), int(ok.sum())

# ---------- (4) S64 ----------
def s64_product(y, z):
    # B one full group (6,4,4,4,4); C = B - Y - Z. Signings with:
    # sigma(C_t) - sigma(Y_t) = 2u and sigma(C_t) - sigma(Z_t) = 2u for every t (u = +-1)
    sizes = (6, 4, 4, 4, 4)
    total = 0
    for u in (1, -1):
        prod = 1
        for r, yt, zt in zip(sizes, y, z):
            ct = r - yt - zt
            if ct < 0:
                return None
            ways = 0
            for a in range(ct + 1):          # plus signs in C_t
                sc = 2 * a - ct
                for b in range(yt + 1):
                    sy = 2 * b - yt
                    if sc - sy != 2 * u:
                        continue
                    for c in range(zt + 1):
                        sz = 2 * c - zt
                        if sc - sz != 2 * u:
                            continue
                        ways += comb(ct, a) * comb(yt, b) * comb(zt, c)
            prod *= ways
        total += prod
    return total

def s64_brute(y, z):
    import numpy as np
    sizes = (6, 4, 4, 4, 4)
    m = 22
    idx = np.arange(1 << m, dtype=np.int64)
    pos = 0
    Cs, Ys, Zs = [], [], []
    for r, yt, zt in zip(sizes, y, z):
        c = list(range(pos, pos + r))
        Ys.append(c[:yt]); Zs.append(c[yt:yt + zt]); Cs.append(c[yt + zt:])
        pos += r
    def sg(k):
        return (1 - 2 * ((idx >> k) & 1)).astype(np.int8)
    def ssum(L):
        s = np.zeros(1 << m, dtype=np.int8)
        for k in L:
            s += sg(k)
        return s
    # eta = (eps|C, -eps|Y) has five equal sums not 0 on A = C+Y ; eta' likewise on C+Z ; sigma(Y)=sigma(Z)
    d1 = [ssum(c) - ssum(yy) for c, yy in zip(Cs, Ys)]
    d2 = [ssum(c) - ssum(zz) for c, zz in zip(Cs, Zs)]
    ok = np.ones(1 << m, dtype=bool)
    for d in d1[1:]:
        ok &= (d == d1[0])
    for d in d2[1:]:
        ok &= (d == d2[0])
    ok &= (d1[0] != 0) & (d2[0] != 0)
    sY = ssum([k for L in Ys for k in L]); sZ = ssum([k for L in Zs for k in L])
    ok &= (sY == sZ)
    return int(ok.sum())

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "1"):
        rows = tool2_list()
        print("(1) Tool 2 at 7, eighteen elements:", len(rows), "structures with a single element")
        for v, g, R in rows[:12]:
            print("   ", v, g, "R =", R)
        above = [(v, g, R) for v, g, R in rows if v > 210]
        print("    above 210:", above)
        assert sorted(above) == sorted([(254, (9, 4, 1, 1, 1, 1, 1), 0), (252, (12, 1, 1, 1, 1, 1, 1), 0)])
        print("    W(R) for R = 0..11:", [W(R) for R in range(12)])
    if what in ("all", "2"):
        for m in (13, 10):
            res = tool1_structures(m)
            res.sort(key=lambda t: -t[0])
            print("(2) Tool 1,", m, "elements at one level of 5:", len(res), "structures; the largest numbers of signings bad at 5^k:")
            seen = []
            for t in res:
                if t[0] not in seen:
                    seen.append(t[0])
                if len(seen) > 5:
                    break
                print("   ", t[0], "(outside sum 0:", t[1], ")", "full groups", t[2], "other subclasses", t[3])
            print("    distinct values from the top:", seen[:6])
    if what in ("all", "3"):
        lists = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
        claimed = [2048, 2208, 2070, 2080, 1944]
        for sizes, cl in zip(lists, claimed):
            vs = vectors(sizes, 4)
            vals = []
            for p in vs:
                f = weight_formula(sizes, p)
                vals.append((f, p))
            vals.sort(reverse=True)
            distinct = sorted(set(v for v, _ in vals), reverse=True)
            print("(3)", sizes, len(vs), "vectors (with order); largest weights:", distinct[:3], "at", [p for v, p in vals if v == distinct[0]])
            assert distinct[0] == cl, (distinct[0], cl)
            if what == "3" or what == "all":
                # brute force for every vector up to the order of equal classes
                done = set()
                nb = 0
                for p in vs:
                    key = tuple(sorted(zip(sizes, p)))
                    if key in done:
                        continue
                    done.add(key)
                    b, cnt = weight_brute(sizes, p)
                    assert b == weight_formula(sizes, p), (sizes, p, b)
                    nb += 1
                print("    brute force over 2^18 equals the formula for", nb, "vectors up to order; number of signings with five equal sums not 0:", cnt)
    if what in ("all", "4"):
        sizes = (6, 4, 4, 4, 4)
        ys = vectors(sizes, 4)
        pairs = []
        for y in ys:
            for z in ys:
                v = s64_product(y, z)
                if v is None:
                    continue
                pairs.append((v, y, z))
        nz = [t for t in pairs if t[0] > 0]
        def kind(z):
            a = [r - t for r, t in zip(sizes, z)]
            return all(t > 0 and t % 2 == 0 for t in a)
        print("(4) pairs (y, z) with C = B - Y - Z possible:", len(pairs), "; product not 0 for", len(nz))
        assert all(kind(y) and kind(z) for v, y, z in nz)
        both = [t for t in pairs if kind(t[1]) and kind(t[2])]
        print("    pairs with both of the three kinds:", len(both), "; of them with product 0:", len([t for t in both if t[0] == 0]))
        distinct = sorted(set(v for v, _, _ in pairs), reverse=True)
        print("    distinct values:", distinct[:8])
        print("    largest at:", [(y, z) for v, y, z in pairs if v == distinct[0]])
        assert distinct[0] == 1024
    if what == "4b":
        # brute force on a few pairs
        tests = [((4, 0, 0, 0, 0), (2, 2, 0, 0, 0)), ((2, 2, 0, 0, 0), (0, 0, 2, 2, 0)), ((2, 2, 0, 0, 0), (2, 0, 2, 0, 0)),
                 ((0, 2, 2, 0, 0), (0, 0, 0, 2, 2)), ((4, 0, 0, 0, 0), (0, 2, 2, 0, 0)), ((2, 2, 0, 0, 0), (0, 2, 2, 0, 0)),
                 ((1, 1, 1, 1, 0), (2, 2, 0, 0, 0)), ((0, 4, 0, 0, 0), (4, 0, 0, 0, 0))]
        for y, z in tests:
            p = s64_product(y, z); b = s64_brute(y, z)
            print("    ", y, z, "product", p, "brute", b)
            assert p == b
