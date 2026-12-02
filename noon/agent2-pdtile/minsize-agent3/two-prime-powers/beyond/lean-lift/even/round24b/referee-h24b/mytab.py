# Referee h24b: the table of the structures of a level of 5 of twenty-four elements, written from the text's
# definitions (not from tabh24.py), and the sorting by the HYPOTHESES of the lemmas as stated.
from math import comb, ceil
from itertools import combinations_with_replacement
import sys

M = 24
OTHERS = 13006 + 1202 + 330 + 26 + 8
A_MAX = 2056

def Z(r):
    return comb(r, r // 2)

def parts(n, k, mx=None):
    # partitions of n into exactly k positive parts, non-increasing
    if mx is None:
        mx = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for first in range(min(mx, n - (k - 1)), 0, -1):
        if first * k < n:
            break
        for rest in parts(n - first, k - 1, first):
            yield (first,) + rest

def even_parts(n, mx=None):
    # partitions of n into even positive parts
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for first in range(min(mx, n), 1, -1):
        if first % 2:
            continue
        for rest in even_parts(n - first, first):
            yield (first,) + rest

# all full groups: five positive sizes of one parity, at most 24 elements
FULL = []
for tot in range(5, M + 1):
    for p in parts(tot, 5):
        if len({x % 2 for x in p}) == 1:
            FULL.append(p)
FULL.sort(key=lambda p: (-sum(p), p))

def multisets_of_full(maxtot):
    # non-empty multisets of full groups with total at most maxtot
    out = []
    def rec(start, chosen, tot):
        if chosen:
            out.append((tuple(chosen), tot))
        for j in range(start, len(FULL)):
            s = sum(FULL[j])
            if tot + s <= maxtot:
                chosen.append(FULL[j])
                rec(j, chosen, tot + s)
                chosen.pop()
    rec(0, [], 0)
    return out

def tool1(fulls, outside):
    # signings outside F_0 with five equal sums in every group
    total = 0
    def rec(j, ssum, prod):
        nonlocal total
        if j == len(fulls):
            if ssum != 0:
                total += prod
            return
        g = fulls[j]
        par = g[0] % 2
        mn = min(g)
        for s in range(-mn, mn + 1):
            if (s - par) % 2:
                continue
            pr = 1
            for r in g:
                pr *= comb(r, (r + s) // 2)
            rec(j + 1, ssum + s, prod * pr)
    rec(0, 0, 1)
    z = 1
    for u in outside:
        z *= Z(u)
    return total * z

structs = []     # (fulls, outside, g)
odd_outside = 0
for fulls, tot in multisets_of_full(M):
    R = M - tot
    if R % 2:
        odd_outside += 1
        continue
    for outside in even_parts(R):
        c = len(outside)
        if c == 0:
            structs.append((fulls, outside, 0))
        else:
            for g in range(ceil(c / 4), c + 1):
                structs.append((fulls, outside, g))

print("structures:", len(structs), "; multisets of full groups with an odd number outside:", odd_outside)

HEAVY13 = [(6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2),
           (16,2,2,2,2), (8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (10,8,2,2,2)]

NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 32, 16: 128}

def e24_bound(s, R, p):
    # N24's Lemma E24 (c), (d): p + t + t'' + 2056
    prodZ = 1
    prodZn = 1
    for r in s:
        prodZ *= Z(r)
        prodZn *= Z(r) + NP[r]
    t = (prodZn - prodZ) * Z(R)
    s1, s5 = s[0], s[4]
    if s1 + s5 <= 12:
        t2 = 0
    elif s1 + s5 == 14:
        assert s1 == 12 and s5 == 2, s
        pr = 1
        for r in s[1:4]:
            pr *= comb(r, r // 2 + 1)
        t2 = 2 * pr * Z(R)
    else:
        pr = 1
        for r in s[1:4]:
            pr *= Z(r)
        t2 = (8 if s1 + s5 == 16 else 32) * pr * Z(R)
        assert s1 + s5 in (16, 18)
    return p + t + t2 + A_MAX, t, t2

def name(S):
    fulls, outside, g = S
    return "+".join("(" + ",".join(map(str, f)) + ")" for f in fulls) + " ; outside " + str(outside) + " in " + str(g) + " groups"

rows = []
nolemma = []
count = {}
for S in structs:
    fulls, outside, g = S
    P = tool1(fulls, outside)
    assert P > 0
    R = sum(outside)
    nfull = len(fulls)
    ngroups = nfull + g
    single = any(1 in f for f in fulls)
    allclasses = [r for f in fulls for r in f] + list(outside)
    lem = {}   # lemma -> bound
    heavy = (nfull == 1 and R == 0)
    if heavy:
        assert fulls[0] in HEAVY13, fulls
    # N24 Lemma E24: exactly one full group, even sizes, R <= 6 (R = 0 is heavy)
    if nfull == 1 and fulls[0][0] % 2 == 0 and 0 < R <= 6:
        s = fulls[0]
        pN24 = tool1(fulls, (R,))          # N24's Tool 1 with Z(R)
        b, t, t2 = e24_bound(s, R, pN24)
        bexact, _, _ = e24_bound(s, R, P)
        lem["E24"] = (b, bexact, t, t2)
    # N24 Lemma O24
    if sorted(fulls) == sorted([(15,1,1,1,1), (1,1,1,1,1)]) and R == 0:
        lem["O24"] = (12870 + 16 + A_MAX,)
    # Statement 2: a class of one element, at most four groups
    if single and ngroups <= 4:
        # x(S): by the statement
        fs = sorted(fulls)
        if fs == sorted([(15,1,1,1,1), (1,1,1,1,1)]) and R == 0:
            x = 16
        elif fs == sorted([(13,3,1,1,1), (1,1,1,1,1)]) and R == 0:
            x = 12
        elif fs == sorted([(13,1,1,1,1), (3,1,1,1,1)]) and R == 0:
            x = 12
        elif fs == sorted([(13,1,1,1,1), (1,1,1,1,1)]) and outside == (2,):
            x = 8
        elif fs == [(1,1,1,1,1), (1,1,1,1,1)] and outside == (14,):
            x = 8
        else:
            x = 0
        # the statement's criterion for T'' empty: no full group with largest + least >= 14, no class outside >= 14
        crit = any(f[0] + f[4] >= 14 for f in fulls) or any(u >= 14 for u in outside)
        lem["St2"] = (P + x + A_MAX, x, crit)
    # Statement 3: exactly one full group, R >= 8
    if nfull == 1 and R >= 8:
        H = fulls[0]
        assert H[0] % 2 == 0
        big = [u for u in allclasses if u >= 10]
        tp = 0
        if big:
            assert len(big) == 1 and big[0] in outside and big[0] <= 14, S
            n = {10: 2, 12: 8, 14: 34}[big[0]]
            pr = 1
            skipped = False
            for u in allclasses:
                if u == big[0] and not skipped:
                    skipped = True
                    continue
                pr *= Z(u)
            tp = n * pr
        t2 = 68 if (H == (2,2,2,2,2) and outside == (14,)) else 0
        assert H[0] + H[4] <= 10
        lem["St3"] = (P + tp + t2 + A_MAX, tp, t2)
    # Statement 4: at least two full groups, no class of one element
    if nfull >= 2 and not single:
        lem["St4"] = (P + A_MAX,)
    # Statement 4b
    if (sorted(fulls) == sorted([(9,1,1,1,1), (1,1,1,1,1)]) and outside == (2,2,2) and g == 3):
        lem["St4b"] = (2016 + 1202 + A_MAX,)
    if (sorted(fulls) == [(1,1,1,1,1), (1,1,1,1,1)] and outside == (10,2,2) and g == 3):
        lem["St4b"] = (2016 + 420 + A_MAX,)
    # crude: a class of one element at the lowest level with a pure signing (Statement 1 (b)) + Lemma C24
    if single:
        lem["crude"] = (P + OTHERS,)
    rows.append((S, P, heavy, lem, ngroups, single))

print("heavy:", sum(1 for r in rows if r[2]))
# every structure that is not heavy: under which lemmas
for S, P, heavy, lem, ng, single in rows:
    if heavy:
        continue
    if not lem:
        nolemma.append(S)
print("not heavy, under no lemma at all:", len(nolemma), [name(S) for S in nolemma])

# the author's case names, from the hypotheses
def case(r):
    S, P, heavy, lem, ng, single = r
    if heavy:
        return "heavy"
    if "E24" in lem:
        return "E24"
    if "St3" in lem:
        return "E+"
    if "O24" in lem:
        return "O24"
    if "St2" in lem:
        return "M"
    if "St4" in lem:
        return "V"
    if "St4b" in lem:
        return "C5"
    if "crude" in lem:
        return "C"
    return "NONE"

from collections import Counter
cc = Counter(case(r) for r in rows)
print("by case:", dict(cc))

def best(r):
    S, P, heavy, lem, ng, single = r
    c = case(r)
    key = {"E24": "E24", "E+": "St3", "O24": "O24", "M": "St2", "V": "St4", "C5": "St4b", "C": "crude"}[c]
    return lem[key][0]

for c in ["E24", "E+", "O24", "M", "V", "C5", "C"]:
    rs = [r for r in rows if case(r) == c]
    rs.sort(key=lambda r: -best(r))
    print("case", c, len(rs), "top bounds:", [(name(r[0]), best(r), r[1]) for r in rs[:8]])
    print("   largest Tool 1 number:", sorted({r[1] for r in rs}, reverse=True)[:4], "at", [name(r[0]) for r in rs if r[1] == max(x[1] for x in rs)])

# E24: number of N24's ((s); R) forms
forms = {(r[0][0][0], sum(r[0][1])) for r in rows if case(r) == "E24"}
print("E24 forms ((s); R):", len(forms))
e24 = sorted(((r[3]["E24"][0], r[3]["E24"][1], name(r[0]), r[1]) for r in rows if case(r) == "E24"), reverse=True)
print("E24 bounds (N24 form, with exact P, name, P):")
for x in e24[:14]:
    print("   ", x)
print("largest p+t+t'' in E24:", max(r[3]["E24"][0] - A_MAX for r in rows if case(r) == "E24"),
      [name(r[0]) for r in rows if case(r) == "E24" and r[3]["E24"][0] - A_MAX == 15384])

# not heavy above 16252
ab = sorted(((best(r), name(r[0]), case(r)) for r in rows if not r[2] and best(r) > 16252), reverse=True)
print("not heavy with bound above 16252:", ab)
ab = sorted(((best(r), name(r[0]), case(r)) for r in rows if not r[2] and best(r) >= 16000), reverse=True)
print("not heavy with bound at least 16000:", len(ab), ab[:12])

# Statement 2 (c): which structures with (alpha), (beta) meet the criterion
crit = [(name(r[0]), r[3]["St2"][1]) for r in rows if "St2" in r[3] and r[3]["St2"][2]]
print("Statement 2 structures with a full group largest+least >= 14 or a class of >= 14 outside:", crit)
# those with the criterion true but x = 0 would be a slip
for r in rows:
    if "St2" in r[3]:
        x, cr = r[3]["St2"][1], r[3]["St2"][2]
        assert (x > 0) == cr, name(r[0])
# max largest+least and max class outside in St2
print("St2: max largest+least:", max(f[0] + f[4] for r in rows if "St2" in r[3] for f in r[0][0]),
      "max class outside:", max([u for r in rows if "St2" in r[3] for u in r[0][1]] + [0]))
m = sorted(((r[3]["St2"][0], name(r[0])) for r in rows if "St2" in r[3] and "O24" not in r[3]), reverse=True)
print("St2 outside O24, top:", m[:4])

# case C details
cs = [r for r in rows if case(r) == "C"]
print("C: min number of groups:", min(r[4] for r in cs), "; number with exactly five groups:", sum(1 for r in cs if r[4] == 5))
print("C: Tool 1 numbers from the top:", sorted((r[1] for r in cs), reverse=True)[:10])
for r in sorted(cs, key=lambda r: -r[1])[:8]:
    print("    ", name(r[0]), r[1])
# structures with a class of one element: all (for the crude bound)
print("structures with a class of one element:", sum(1 for r in rows if r[5]), "; of them with at most four groups:",
      sum(1 for r in rows if r[5] and r[4] <= 4))
# sanity: is there a structure with a single element and exactly one full group?
print("single element with one full group:", sum(1 for r in rows if r[5] and len(r[0][0]) == 1))
# V details
vs = [r for r in rows if case(r) == "V"]
for r in sorted(vs, key=lambda r: -r[1]):
    print("  V:", name(r[0]), r[1], "nfull", len(r[0][0]))
# E+ details
es = sorted(((best(r), name(r[0]), r[1], r[3]["St3"][1], r[3]["St3"][2]) for r in rows if case(r) == "E+"), reverse=True)
print("E+ top:")
for x in es[:8]:
    print("   ", x)
print("E+ with (2,2,2,2,2) and 14:", [x for x in es if "(2,2,2,2,2) ; outside (14,)" in x[1]])
# C5
print("C5:", [(name(r[0]), r[1], best(r)) for r in rows if case(r) == "C5"])
# does any P equal 8640?
print("structures with Tool 1 number 8640:", [name(r[0]) for r in rows if r[1] == 8640])
# sums of Statement 6 (e)
print("6 (e): prime to 7: others max(12870+16+8) =", 12870 + 16 + 8, "; C: ", 1680 + 1202 + 330 + 26 + 8)
print("max P over E+, O24, M, V, C5:", {c: max(r[1] for r in rows if case(r) == c) for c in ["E+", "O24", "M", "V", "C5", "C", "E24"]})
print("max P+T+T'' E+ :", max(best(r) - A_MAX for r in rows if case(r) == "E+"), "; M: ", max(best(r) - A_MAX for r in rows if case(r) == "M"))
