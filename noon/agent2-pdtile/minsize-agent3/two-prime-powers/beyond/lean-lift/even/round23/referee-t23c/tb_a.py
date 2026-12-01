# Referee copy B: Tool A (pure powers of a prime p), written from the statement in T23's text.
# Structures: any number of full groups (p occupied subclasses each) and R other elements.
# Bound: 0 if a full group has sizes of both parities, else
#   sum over (s_1..s_k) of prod_j prod_t C(r_jt, (r_jt+s_j)/2), times C(R, R/2) (R even), 0 (R odd).
# "nonzero": only the terms with s_1+...+s_k != 0 (signs of such a signing add up to p*(s_1+..+s_k)).
from math import comb
from itertools import product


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


def gdict(sizes):
    if len({r % 2 for r in sizes}) > 1:
        return {}
    mn = min(sizes)
    d = {}
    for s in range(-mn, mn + 1):
        if (s - mn) % 2:
            continue
        v = 1
        for r in sizes:
            v *= comb(r, (r + s) // 2)
        d[s] = v
    return d


def tool_a(p, m, nonzero):
    groups = []
    for g in range(p, m + 1):
        for sz in parts_exact(g, p):
            groups.append((g, sz))
    res = []

    def rec(start, left, chosen):
        if chosen:
            R = left
            dicts = [gdict(sz) for g, sz in chosen]
            if R % 2 == 0 and all(dicts):
                tot = 0
                for combo in product(*[list(d.items()) for d in dicts]):
                    if nonzero and sum(s for s, v in combo) == 0:
                        continue
                    pr = 1
                    for s, v in combo:
                        pr *= v
                    tot += pr
                tot *= comb(R, R // 2)
            else:
                tot = 0
            res.append((tot, tuple(sz for g, sz in chosen), R))
        for i in range(start, len(groups)):
            g, sz = groups[i]
            if g <= left:
                rec(i, left - g, chosen + [(g, sz)])

    rec(0, m, [])
    res.sort(key=lambda t: (-t[0], t[1], t[2]))
    return res


def show(title, res, k=8):
    print(title)
    print("   structures (all numbers of full groups):", len(res), " with nonzero bound:", sum(1 for t in res if t[0]))
    for t in res[:k]:
        print("   ", t[0], " groups", t[1], " R", t[2])
    multi = [t for t in res if len(t[1]) > 1]
    if multi:
        print("    largest with two or more full groups:", multi[0])
    withR = [t for t in res if t[2] > 0]
    if withR:
        print("    largest with R > 0:", withR[0])


r = tool_a(5, 23, False)
show("twenty-three, level of 5, Tool A (all sums):", r)
assert r[0] == (184756, ((19, 1, 1, 1, 1),), 0), r[0]
print("   second value:", r[1][0], "; every structure other than ((19,1^4);0) at most 145860:", all(t[0] <= 145860 for t in r[1:]))

r = tool_a(7, 22, True)
show("twenty-two, level of 7, Tool A for 7, total not 0:", r)
r = tool_a(7, 22, False)
show("twenty-two, level of 7, Tool A for 7, all totals (for comparison):", r, 4)
r = tool_a(7, 19, False)
show("nineteen, level of 7, Tool A for 7 (all sums):", r)
r = tool_a(7, 19, True)
show("nineteen, level of 7, Tool A for 7, total not 0 (same as all: nineteen is odd):", r, 3)
r = tool_a(5, 22, True)
show("twenty-two, level of 5, Tool A, total not 0:", r)
print("C22 = 3*512 + 3432 + (330+92+8+2) =", 3 * 512 + 3432 + 330 + 92 + 8 + 2)
