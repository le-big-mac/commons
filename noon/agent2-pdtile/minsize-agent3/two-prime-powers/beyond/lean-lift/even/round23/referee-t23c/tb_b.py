# Referee copy B: Tool B tables, Rule R7', Lemma L23's further7, from the statements in T23's text.
from itertools import product

N5 = dict(zip(range(2, 18), [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 165, 1733, 462, 6503, 2224, 25516]))
W5 = dict(zip(range(1, 17), [0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 330, 3466, 924, 13006]))
N3 = dict(zip(range(2, 14), [0, 3, 1, 10, 4, 35, 13, 127, 46, 466, 165, 1733]))
W3 = dict(zip(range(1, 13), [0, 2, 0, 6, 2, 20, 8, 70, 26, 254, 92, 932]))


def parts_exact(n, k, maxpart=None):
    if maxpart is None:
        maxpart = n
    if k == 0:
        if n == 0:
            yield ()
        return
    if n < k:
        return
    for first in range(min(maxpart, n - (k - 1)), 0, -1):
        if first * k < n:
            break
        for rest in parts_exact(n - first, k - 1, first):
            yield (first,) + rest


def parts_any(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for first in range(min(maxpart, n), 0, -1):
        for rest in parts_any(n - first, first):
            yield (first,) + rest


def r7prime(sz):
    # Rule R7' as stated: all sizes >= 2, c of them equal to 2, omega for the powers of 5
    assert len(sz) == 7 and min(sz) >= 2
    c = sum(1 for r in sz if r == 2)
    if c == 0:
        table = {(3,) * 7: 2 * 3 ** 7 + 2, (4,) + (3,) * 6: 6 * 3 ** 5, (5,) + (3,) * 6: 2 * 10 * 3 ** 6 + 2 * 5,
                 (4, 4) + (3,) * 5: 6 * 6 * 3 ** 4}
        return table[tuple(sorted(sz, reverse=True))]
    pr = 1
    for r in sz:
        if r >= 3:
            pr *= W5[r + 2] // 2
    return 2 * pr if 3 in sz else (2 + 2 ** c) * pr


def nosingle11(sz, which):
    # text, (B11): (3,2^10): at most 2 patterns; (2^11): at most 2^11 + 2 patterns
    s = tuple(sorted(sz, reverse=True))
    if s == (3,) + (2,) * 10:
        return 2
    if s == (2,) * 11:
        return 2 ** 11 + 2
    raise ValueError(s)


def group_factor(sz, q, N, nosingle):
    if 1 in sz:
        pr = 2
        for r in sz:
            if r >= 2:
                pr *= N[r]
        return pr
    return nosingle(sz)


def make_W(q, N, OM, nosingle, Rmax):
    FG = {}
    FGarg = {}
    for u in range(q, Rmax + 1):
        best, arg = -1, None
        for sz in parts_exact(u, q):
            v = group_factor(sz, q, N, nosingle)
            if v > best:
                best, arg = v, sz
        FG[u], FGarg[u] = best, arg
    W = {0: 1}
    how = {0: ()}
    for R in range(1, Rmax + 1):
        best, arg = -1, None
        for u in range(1, R + 1):
            for kind, f in (("U", OM[u]), ("G", FG.get(u, -1))):
                if f < 0:
                    continue
                v = f * W[R - u]
                if v > best:
                    best, arg = v, ((kind, u),) + how[R - u]
        W[R], how[R] = best, arg
    return W, how, FG, FGarg


def level(q, m, N, OM, nosingle):
    W, how, FG, FGarg = make_W(q, N, OM, nosingle, m - q)
    res = []
    for g in range(q, m + 1):
        for sz in parts_exact(g, q):
            R = m - g
            v = group_factor(sz, q, N, nosingle) * W[R]
            res.append((v, sz, R))
    res.sort(key=lambda t: (-t[0], t[1], t[2]))
    return res, W, how, FG, FGarg


def fmt(t):
    return "((%s); %d): %d" % (",".join(map(str, t[1])), t[2], t[0])


# ---------- level of 7, twenty-three ----------
res7, Wt, how, FG, FGarg = level(7, 23, N5, W5, r7prime)
print("W(R) at 7 (powers of 5), R = 0..16:", [Wt[R] for R in range(17)])
print("   how (largest product):", {R: how[R] for R in range(17) if Wt[R]})
print("   further full groups FG(u):", {u: (FG[u], FGarg[u]) for u in FG})
single = [t for t in res7 if 1 in t[1]]
nosing = [t for t in res7 if 1 not in t[1]]
print("twenty-three, level of 7, a full group WITH a single element, from the top:", "; ".join(fmt(t) for t in single[:8]))
print("twenty-three, level of 7, WITHOUT a single element, first level alone, from the top:", "; ".join(fmt(t) for t in nosing[:8]))
print("   number of structures at 7: with single", len(single), " without", len(nosing))

# Omega(s): largest product of omega(u) over the partitions of s; Omega(0) = 1
OMG = {}
for s in range(0, 24):
    best = 0
    for p in parts_any(s):
        v = 1
        for u in p:
            v *= W5.get(u, None) if u in W5 else 0
        best = max(best, v)
    OMG[s] = best if s else 1
print("Omega(0..16):", [OMG[s] for s in range(17)])

# PK(kappa): largest 2*prod n(r_t) * Omega(kappa - |G'|) over full groups G' with a single element inside K
PK = {}
PKarg = {}
for kappa in range(7, 12):
    best, arg = -1, None
    for g in range(7, kappa + 1):
        for sz in parts_exact(g, 7):
            if 1 not in sz:
                continue
            v = 2
            for r in sz:
                if r >= 2:
                    v *= N5[r]
            v *= OMG[kappa - g]
            if v > best:
                best, arg = v, (sz, kappa - g)
    PK[kappa], PKarg[kappa] = best, arg
print("PK(7..11):", [PK[k] for k in range(7, 12)], " attained at", PKarg)


def further7(sz, R):
    # formula as written in the text: PK(kappa) * prod over classes c != K of G of Omega(|c|)
    #   * Omega(number of elements outside G and K), maximised over the choice of K
    if 1 in sz:
        return 0, None
    best, arg = 0, None
    # K a class of G (7 <= kappa <= 11)
    for idx, kappa in enumerate(sz):
        if 7 <= kappa <= 11:
            v = PK[kappa]
            for j, c in enumerate(sz):
                if j != idx:
                    v *= OMG[c]
            v *= OMG[R]
            if v > best:
                best, arg = v, ("K in G", kappa)
    # K outside G (7 <= kappa <= 9)
    for kappa in range(7, min(9, R) + 1):
        v = PK[kappa]
        for c in sz:
            v *= OMG[c]
        v *= OMG[R - kappa]
        if v > best:
            best, arg = v, ("K outside G", kappa)
    return best, arg


fur = []
for t in res7:
    v, arg = further7(t[1], t[2])
    if v:
        fur.append((v, t[1], t[2], arg))
fur.sort(key=lambda t: (-t[0], t[1]))
print("further7: structures with a nonzero bound:", len(fur))
for t in fur:
    print("   ((%s); %d): %d  %s" % (",".join(map(str, t[1])), t[2], t[0], t[3]))
print("   largest further7:", max(t[0] for t in fur))
both = sorted(((t[0] + further7(t[1], t[2])[0], t[1], t[2], t[0]) for t in nosing), key=lambda t: (-t[0], t[1]))
print("level of 7 without a single element, both levels together, from the top:",
      "; ".join("((%s); %d): %d (first %d)" % (",".join(map(str, t[1])), t[2], t[0], t[3]) for t in both[:6]))
tot7 = sorted(((t[0] + further7(t[1], t[2])[0], t[1], t[2]) for t in res7), key=lambda t: (-t[0], t[1]))
print("total at 7 (first level + further7), from the top:", "; ".join(fmt((t[0], t[1], t[2])) for t in tot7[:4]))
print("   largest", tot7[0][0], " second", tot7[1][0], "; every structure other than ((17,1^6);0) at most 39018:",
      all(t[0] <= 39018 for t in tot7[1:]))
# R7' new cases and the c >= 1 shapes that can occur with at most 23 elements
shapes = sorted({sz for g in range(14, 24) for sz in parts_exact(g, 7) if min(sz) >= 2})
print("shapes of a full group of 7 without a single element, at most 23 elements:", len(shapes),
      "; with c = 0:", [s for s in shapes if 2 not in s])
print("   R7' values of the c = 0 shapes:", {s: r7prime(s) for s in shapes if 2 not in s})

# ---------- levels of 11, 13, 17, 19, 23, twenty-three ----------
total = 184756 + tot7[0][0]
for q in (11, 13, 17, 19, 23):
    res, Wq, howq, FGq, FGargq = level(q, 23, N3, W3, lambda sz: nosingle11(sz, 23))
    sing = [t for t in res if 1 in t[1]]
    nos = [t for t in res if 1 not in t[1]]
    print("twenty-three, level of %d, from the top:" % q, "; ".join(fmt(t) for t in sing[:6]))
    if nos:
        print("   without a single element:", "; ".join(fmt(t) for t in nos))
    if q == 11:
        print("   W(R) at 11, R = 0..12:", [Wq[R] for R in range(13)], " FG(11), FG(12):", FGq.get(11), FGargq.get(11), FGq.get(12), FGargq.get(12))
        # two full groups, explicitly
        two = []
        for g1 in range(11, 13):
            for s1 in parts_exact(g1, 11):
                for g2 in range(11, 23 - g1 + 1):
                    for s2 in parts_exact(g2, 11):
                        if 1 in s1 and 1 in s2:
                            R = 23 - g1 - g2
                            v = group_factor(s1, 11, N3, None) * group_factor(s2, 11, N3, None) * (W3[R] if R else 1)
                            two.append((v, s1, s2, R))
        print("   two full groups with single elements, as products:", [(t[0], t[1][:2], t[2][:2], t[3]) for t in two])
    total += max(t[0] for t in res)
print("N23 = 184756 + 51032 + 3466 + 932 + 70 + 20 + 2 =", total)

# ---------- twenty-two elements at 11, 13, 17, 19 (Lemma C22) ----------
for q in (11, 13, 17, 19):
    res, Wq, howq, FGq, FGargq = level(q, 22, N3, W3, lambda sz: nosingle11(sz, 22))
    sing = [t for t in res if 1 in t[1]]
    nos = [t for t in res if 1 not in t[1]]
    print("twenty-two, level of %d, with a single element, from the top:" % q, "; ".join(fmt(t) for t in sing[:5]))
    if nos:
        print("   without a single element (all patterns, sum 0 included):", "; ".join(fmt(t) for t in nos))
    if q == 11:
        print("   ((1^11); 11):", [fmt(t) for t in res if t[1] == (1,) * 11], " W(11) =", Wq[11], howq[11])
print("C22 parts: 330 + 92 + 8 + 2 =", 330 + 92 + 8 + 2)
