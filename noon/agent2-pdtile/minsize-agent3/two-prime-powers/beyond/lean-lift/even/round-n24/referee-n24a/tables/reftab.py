# Referee n24a, copy T: the tables of the text recomputed from the text's rules (parts 1 and 2 of
# result.as-returned.md), not from the author's code.  Prints its numbers; a second program compares.
from math import comb
from itertools import combinations_with_replacement

BIG = 10**12          # sentinel: a number that the "Given" does not have


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def parts_k(n, k, lo, hi):
    """nonincreasing tuples of k integers in [lo, hi] with sum n"""
    if k == 0:
        if n == 0:
            yield ()
        return
    for first in range(min(hi, n - lo * (k - 1)), lo - 1, -1):
        if first * k < n:
            break
        for rest in parts_k(n - first, k - 1, lo, first):
            yield (first,) + rest


def parts_any(n, lo):
    """partitions of n into any number of parts >= lo"""
    if n == 0:
        yield ()
        return
    for k in range(1, n // lo + 1):
        yield from parts_k(n, k, lo, n)


def name(sizes):
    out = []
    i = 0
    while i < len(sizes):
        j = i
        while j < len(sizes) and sizes[j] == sizes[i]:
            j += 1
        m = j - i
        out.append(str(sizes[i]) if m == 1 else "%d^%d" % (sizes[i], m))
        i = j
    return "(" + ",".join(out) + ")"


def sname(groups, R):
    return "(" + " and ".join(name(g) for g in groups) + "; %d)" % R


def top(d, k=None):
    items = sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))
    items = [kv for kv in items if kv[1] != 0]
    if k is not None:
        items = items[:k]
    return "; ".join("%s: %d" % kv for kv in items)


# ---------------------------------------------------------------- Tool 1
def tool1(u, p):
    """Tool 1 for the prime p, u elements: for every structure (full groups with sizes of one parity,
    R others in classes of even size) the number Z(R) * sum over common sums (s_G), total not 0,
    of the products of binomials."""
    groups = []
    for s in range(p, u + 1):
        for g in parts_k(s, p, 1, s):
            if len(set(x % 2 for x in g)) == 1:
                groups.append(g)
    res = {}
    for m in range(1, u // p + 1):
        for gs in combinations_with_replacement(groups, m):
            tot = sum(sum(g) for g in gs)
            if tot > u:
                continue
            R = u - tot
            if R % 2:
                continue
            dist = {0: 1}
            for g in gs:
                lo = min(g)
                nd = {}
                for s in range(-lo, lo + 1):
                    if (s - g[0]) % 2:
                        continue
                    f = 1
                    for r in g:
                        f *= comb(r, (r + s) // 2)
                    for t, c in dist.items():
                        nd[t + s] = nd.get(t + s, 0) + c * f
                dist = nd
            val = sum(c for t, c in dist.items() if t != 0) * Z(R)
            res[sname(sorted(gs), R)] = val
    return res


# ---------------------------------------------------------------- Tool B
def lst(vals):
    """bounds for u = 1, 2, ... as a function; beyond the list: BIG"""
    def om(u):
        if u == 0:
            return 1
        return vals[u - 1] if u <= len(vals) else BIG
    return om


def half(om):
    def n(r):
        v = om(r + 1)
        if v >= BIG:
            return BIG
        assert v % 2 == 0
        return v // 2
    return n


def wplain(R, om):
    """the largest product of om over the ways to split R elements into subclasses of groups that are not full"""
    best = [1] + [0] * R
    for t in range(1, R + 1):
        best[t] = max(om(u) * best[t - u] for u in range(1, t + 1))
    return best[R]


def gnum(g, n):
    f = 2
    for r in g:
        if r >= 2:
            f *= n(r)
    return f


def toolB(N, q, om, further=True):
    """Tool B for the prime q, N elements: structures ((sizes of a full group with a single element); R);
    number 2 * prod n(r_t) * W(R); W takes the R others in subclasses of groups that are not full or
    (if further) in further full groups with a single element, whichever gives more.
    Returns two dictionaries: the numbers, and the number of single elements of the first group."""
    n = half(om)
    gl = {}
    for s in range(q, N + 1):
        gl[s] = [g for g in parts_k(s, q, 1, s) if g[-1] == 1]
    W = [1] + [0] * N
    for t in range(1, N + 1):
        b = max(om(u) * W[t - u] for u in range(1, t + 1))
        if further:
            for s in range(q, t + 1):
                for g in gl[s]:
                    b = max(b, gnum(g, n) * W[t - s])
        W[t] = b
    res, singles = {}, {}
    for s in range(q, N + 1):
        for g in gl[s]:
            R = N - s
            w = W[R] if further else wplain(R, om)
            res[sname([g], R)] = gnum(g, n) * w
            singles[sname([g], R)] = sum(1 for r in g if r == 1)
    return res, singles


# ---------------------------------------------------------------- the numbers
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}           # |N'| for even numbers
P5odd = {1: 0, 3: 0, 5: 2, 7: 6, 9: 20, 11: 70, 13: 252, 15: 924, 17: 3432, 19: 12870}
V5 = [Z(u) + NP[u] if u % 2 == 0 else P5odd[u] for u in range(1, 20)]
V3 = [0, 2, 0, 6, 2, 20, 8, 70, 26, 254, 92, 932, 330, 3466, 1202]
print("powers of 5, u = 1..19:", V5)
print("all prime to 3, u = 1..15:", V3)

# powers of 7: even: Z(u) up to twelve, Z + 2 for fourteen, Z + 10 for sixteen; odd: Tool 1 for 7
t1odd7 = {}
for u in (1, 3, 5, 7, 9, 11, 13, 15, 17):
    d = tool1(u, 7)
    t1odd7[u] = max(d.values()) if d else 0
    if d:
        print("Tool 1 for 7,", u, "elements, from the top:", top(d, 3))
V7 = []
for u in range(1, 17):
    if u % 2:
        V7.append(t1odd7[u])
    else:
        V7.append(Z(u) + (0 if u <= 12 else 2 if u == 14 else 10))
print("powers of 7, u = 1..16:", V7)
t1odd11 = {}
for u in (11, 13):
    d = tool1(u, 11)
    t1odd11[u] = max(d.values())
    print("Tool 1 for 11,", u, "elements, from the top:", top(d, 3))
V11 = [Z(u) if u % 2 == 0 else (t1odd11.get(u, 0)) for u in range(1, 14)]
print("powers of 11, u = 1..13:", V11)
om5, om3, om7, om11 = lst(V5), lst(V3), lst(V7), lst(V11)

# {7^b 11^a}: eleven: 20 + 2; thirteen: 70 + (Tool B at the level of 11 of thirteen elements, powers of 7)
d13, _ = toolB(13, 11, om7)
print("thirteen elements, level of 11, cofactor a power of 7, from the top:", top(d13, 4))
d11, _ = toolB(11, 11, om7)
print("eleven elements, level of 11, cofactor a power of 7:", top(d11, 4))
V711 = list(V7)
V711[10] = V7[10] + max(d11.values())
V711[12] = V7[12] + max(d13.values())
V711 = V711[:14]          # fifteen and sixteen: the text gives "the same" only where no 11 enters; not used below
print("{7^b 11^a}, u = 1..14:", V711)
om711 = lst(V711)

# ---------------------------------------------------------------- Tool 1 for 5 (a check of tool1) and for 7
for u in (19, 17):
    d = tool1(u, 5)
    print("Tool 1 for 5,", u, "elements, from the top:", top(d, 3))
T7 = tool1(24, 7)
print("TABLE pure7 :", top(T7, 14))
print("pure7: structures with a number:", sum(1 for v in T7.values() if v), "of", len(T7))
for u in (16, 18):
    d = tool1(u, 7)
    print("Tool 1 for 7,", u, "elements, from the top:", top(d, 3))

# ---------------------------------------------------------------- R16, R18
for N in (16, 18):
    p7 = max(tool1(N, 7).values())
    a11, _ = toolB(N, 11, om7)
    a13, _ = toolB(N, 13, om711)
    a17 = toolB(N, 17, om711)[0] if N >= 17 else {}
    print("R%d: pure 7: %d; level of 11: %s; level of 13: %s; level of 17: %s" % (
        N, p7, top(a11, 3) or "none", top(a13, 3) or "none", top(a17, 3) or "none"))
    print("R%d numbers:" % N, p7, max(a11.values()), max(a13.values()), max(a17.values()) if a17 else 0)

# ---------------------------------------------------------------- kinds at divisors prime to 15, twenty-four
A11, S11 = toolB(24, 11, om7)
print("TABLE A11 :", top(A11, 14))
A11one, S11one = toolB(24, 11, om7, further=False)
nz = {k: v for k, v in A11one.items() if v}
print("A11 one full group only: structures with a number:", len(nz), "; least number of single elements:",
      min(S11one[k] for k in nz), "; with at most eight single elements:",
      top({k: v for k, v in nz.items() if S11one[k] <= 8}, 8))
print("A11 one full group only, by number of single elements:",
      sorted((s, sum(1 for k in nz if S11one[k] == s)) for s in set(S11one[k] for k in nz)))
print("A11 one full group only, all with a number:", top(nz))
A13, S13 = toolB(24, 13, om711)
nz = {k: v for k, v in A13.items() if v}
print("TABLE A13 :", top(A13, 12), " least number of single elements:", min(S13[k] for k in nz), " structures:", len(nz))
A13b, S13b = toolB(24, 13, om11)
nz = {k: v for k, v in A13b.items() if v}
print("TABLE A13 cofactor a power of 11 :", top(A13b), " least number of single elements:", min(S13b[k] for k in nz))
A17, S17 = toolB(24, 17, om7)
nz = {k: v for k, v in A17.items() if v}
print("TABLE A17 :", top(A17), " least number of single elements:", min(S17[k] for k in nz))
A19, S19 = toolB(24, 19, om7)
nz = {k: v for k, v in A19.items() if v}
print("TABLE A19 :", top(A19), " least number of single elements:", min(S19[k] for k in nz))
A23, _ = toolB(24, 23, om7)
print("TABLE A23 :", top(A23) or "none")
for nm, d in (("A11", A11), ("A13", A13), ("A13b", A13b), ("A17", A17), ("A19", A19)):
    assert all(v < BIG for v in d.values()), nm
print("no table at divisors prime to 15 uses a number beyond the lists: asserted")
print("AM11, AM13, AM13b, AM17, AM19 =", max(A11.values()), max(A13.values()), max(A13b.values()),
      max(A17.values()), max(A19.values()))

# ---------------------------------------------------------------- Lemma C24 (11), (13), (17), (19), (23)
C11, _ = toolB(24, 11, om3)
print("TABLE C11 (forms E2, E5):", top(C11, 12))
C13, _ = toolB(24, 13, om3)
print("TABLE C13 :", top(C13, 10))
C17, _ = toolB(24, 17, om3)
print("TABLE C17 :", top(C17, 8))
C19, _ = toolB(24, 19, om3)
print("TABLE C19 :", top(C19, 8))
C23, _ = toolB(24, 23, om3)
print("TABLE C23 :", top(C23) or "none")
for nm, d in (("C11", C11), ("C13", C13), ("C17", C17), ("C19", C19), ("C23", C23)):
    assert all(v < BIG for v in d.values()), nm
print("no table of the levels 11 to 23 uses a number beyond the lists: asserted")

# ---------------------------------------------------------------- Lemma C24 (7), a full group with a single element
C7s, _ = toolB(24, 7, om5)
print("TABLE C7 single :", top(C7s, 14))
assert all(v < BIG for v in C7s.values())
V5x = list(V5)
V5x[17] = BIG
C7sx, _ = toolB(24, 7, lst(V5x))
print("C7 single with the number for eighteen elements replaced by 10^12: the same table:", C7s == C7sx)

# ---------------------------------------------------------------- Lemma C24 (7), mixed
mixed = {}
gp = {2: 0, 3: 3, 4: 1}
tp = {2: 2, 3: 1, 4: 6, 5: 6}
for s1 in range(7, 11):
    for g in parts_k(s1, 7, 1, s1):
        if g[-1] != 1:
            continue
        f1 = 2
        for r in g:
            if r >= 2:
                f1 *= gp[r]
        for s2 in range(14, 24 - s1 + 1):
            for g2 in parts_k(s2, 7, 2, s2):
                assert g2[-1] == 2 and g2[0] <= 5
                f2 = 4
                for r in g2[:-1]:
                    f2 *= tp[r]
                rest = 24 - s1 - s2
                f3 = {0: 1, 1: 0, 2: 2, 3: 0}[rest]
                mixed[sname([g, g2], rest)] = f1 * f2 * f3
print("TABLE C7 mixed :", top(mixed, 10))
print("mixed, on the full group without a single element alone (4 * product):",
      "; ".join("%s: %d" % (name(g2), 4 * eval("*".join(str(tp[r]) for r in g2[:-1])))
                for s2 in range(14, 18) for g2 in parts_k(s2, 7, 2, s2)))

# ---------------------------------------------------------------- Lemma C24 (7), no single element
more = {2: 0, 4: 0, 6: 0, 8: 1, 10: 4, 12: 17}          # half of n'(r + 2)
oddp = {5: 3, 7: 10, 9: 35, 11: 126}


def nosingle(g, R):
    w = wplain(R, om5)
    if g[-1] == 2:
        others = g[:-1]
        # sigma(P) = +-2
        a = 2
        for r in others:
            a *= (comb(r, r // 2 + 1) + more[r]) if r % 2 == 0 else (1 if r == 3 else oddp[r])
        a *= w
        # sigma(P) = 0
        b = 2
        for r in others:
            b *= (comb(r, r // 2) + more[r]) if r % 2 == 0 else (0 if r == 3 else oddp[r])
        b *= w
        if all(r % 2 == 0 for r in g):
            z = 2
            for r in others:
                z *= comb(r, r // 2)
            assert R % 2 == 0
            z *= (w - 2) if R == 10 else w
            b -= z
        return a + b
    assert g[0] <= 6 and 3 in g
    ev = [i for i, r in enumerate(g) if r % 2 == 0]
    if not ev:
        assert R in (1, 3) and w == 0
        return 0
    ip = g.index(3)
    best = None
    for i in ev:
        f = 6 if g[i] == 4 else 20
        for j, r in enumerate(g):
            if j in (i, ip):
                continue
            f *= {3: 3, 4: 6, 5: 10, 6: 20}[r]
        f *= w
        best = f if best is None else min(best, f)
    return best


print("w(R), R = 0..10:", [wplain(R, om5) for R in range(11)])
NS = {}
for s in range(14, 25):
    for g in parts_k(s, 7, 2, s):
        NS[sname([g], 24 - s)] = nosingle(g, 24 - s)
print("TABLE C7 nosingle :", top(NS, 16), " number of structures:", len(NS))

# ---------------------------------------------------------------- Lemma F24 (a)
V21 = [0, 2, 0, 6, 2, 20, 6]           # divisors prime to 21, u = 1..7
om21 = lst(V21)
PI = {c: wplain(c, om21) for c in range(1, 8)}
print("pi(|c|), |c| = 2..7:", [PI[c] for c in range(2, 8)])
tk = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3}
KAPPA, KWHERE = {}, {}
for k in range(7, 13):
    best, where = 0, []
    for s in range(7, k + 1):
        for g in parts_k(s, 7, 1, s):
            if g[-1] != 1:
                continue
            f = 2
            for r in g:
                if r >= 2:
                    f *= tk[r]
            f *= wplain(k - s, om21)
            if f > best:
                best, where = f, [sname([g], k - s)]
            elif f == best and f:
                where.append(sname([g], k - s))
    KAPPA[k], KWHERE[k] = best, where
print("kappa(|K|), |K| = 7..12:", [KAPPA[k] for k in range(7, 13)], KWHERE)
F24 = {}
nstruct = 0
for s in range(14, 25):
    for g in parts_k(s, 7, 2, s):
        R = 24 - s
        best = 0
        for split in parts_any(R, 2):
            nstruct += 1
            classes = list(g) + list(split)
            big = [i for i, c in enumerate(classes) if c >= 7]
            assert len(big) <= 2
            if len(big) == 2:
                assert classes[big[0]] == 7 == classes[big[1]] and g == (7, 7, 2, 2, 2, 2, 2)
            for i in big:
                assert classes[i] <= 12
                f = KAPPA[classes[i]]
                for j, c in enumerate(classes):
                    if j == i:
                        continue
                    assert c <= 7
                    if c == 7:
                        f *= max(KAPPA[7], PI[7])
                    else:
                        f *= PI[c]
                best = max(best, f)
        F24[sname([g], R)] = best
print("TABLE F24 :", top(F24), " structures with a number:", sum(1 for v in F24.values() if v),
      " (structures with their splits run over: %d)" % nstruct)
NSF = {k: NS[k] + F24.get(k, 0) for k in NS}
print("TABLE C7 nosingle with F24 :", top(NSF, 8))

# ---------------------------------------------------------------- the forms (E0) at 11 and the sums
E0 = {"(4,2^10)": 8, "(3,3,2^9)": 2, "(2^11) with two": 4}
M7s, M7n, M7m = max(C7s.values()), max(NSF.values()), max(mixed.values())
M11 = max(max(C11.values()), max(E0.values()))
M13, M17, M19 = max(C13.values()), max(C17.values()), max(C19.values())
M23 = max(C23.values()) if C23 else 0
print("M7 (single; no single with F24; mixed), M11, M13, M17, M19, M23 =", M7s, M7n, M7m, M11, M13, M17, M19, M23,
      " sum of max(M7), M11..M23:", max(M7s, M7n, M7m) + M11 + M13 + M17 + M19 + M23)
p7top = sorted(T7.values(), reverse=True)
print("at divisors prime to 15, B not one of the four full groups: at most", p7top[4], "+",
      max(A11.values()) + max(A13.values()) + max(A17.values()) + max(A19.values()), "=",
      p7top[4] + max(A11.values()) + max(A13.values()) + max(A17.values()) + max(A19.values()))

import json
json.dump({"T7": T7, "A11": A11, "A11one": A11one, "S11one": S11one, "A13": A13, "S13": S13, "A13b": A13b, "S13b": S13b,
           "A17": A17, "S17": S17, "A19": A19, "S19": S19, "C11": C11, "C13": C13, "C17": C17, "C19": C19, "C7s": C7s,
           "mixed": mixed, "NS": NS, "F24": F24, "NSF": NSF, "V5": V5, "V3": V3, "V7": V7, "V711": V711, "V11": V11,
           "PI": PI, "KAPPA": KAPPA}, open("reftab.json", "w"))
print("done")
