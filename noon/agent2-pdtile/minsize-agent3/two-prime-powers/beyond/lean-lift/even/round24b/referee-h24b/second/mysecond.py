# Referee h24b, second look: the numbers that changed, recomputed with my table program, and the multisets of the revision counted with my counter.
import random, sys, time
import numpy as np
import mycount as mc
import mylib3 as ml
import mytab as T      # prints its own output first (the table of the first look)

print("=" * 30, "second look")
# ---- (1) the table: the numbers that changed ----
c5 = sorted((T.name(r[0]), r[1]) for r in T.rows if T.case(r) == "C5")
b1 = 2016 + 280 + 2056
b2 = 2016 + 420 + 2056
assert (b1, b2) == (4352, 4492) and all(p == 2016 for _, p in c5) and len(c5) == 2
print("case C5 with 280 for 1202:", b1, b2, "; the case's number:", max(b1, b2))
# E+: (2,2,2,2,2) with a class of fourteen: 32 for 34
ep = [r for r in T.rows if T.case(r) == "E+" and r[0][0] == ((2, 2, 2, 2, 2),) and r[0][1] == (14,)]
assert len(ep) == 1 and ep[0][1] == 6864
new = 6864 + 32 * 2 ** 5 + 68 + 2056
assert new == 10012 and 32 * 2 ** 5 == 1024 and 6864 + 34 * 32 + 68 + 2056 == 10076
# no other structure of E+ has a class of fourteen
assert sum(1 for r in T.rows if T.case(r) == "E+" and 14 in r[0][1]) == 1
print("E+ (2^5) with a class of fourteen: 10012 with 32 (10076 with 34); the largest numbers of E+ stay:",
      sorted((T.best(r) for r in T.rows if T.case(r) == "E+"), reverse=True)[:5])
# Statement 4c: the sizes in the 91 structures of C and C5
cs = [r for r in T.rows if T.case(r) in ("C", "C5")]
assert len(cs) == 91
for r in cs:
    fulls, outside, g = r[0]
    odd = [f for f in fulls if f[0] % 2]
    even = [f for f in fulls if f[0] % 2 == 0]
    assert len(odd) >= 2
    assert all(f[4] == 1 and f[0] <= 9 and sum(f) <= 13 for f in odd), r[0]
    assert all(f == (2, 2, 2, 2, 2) for f in even), r[0]
    assert all(u <= 10 for u in outside), r[0]
    assert all(f[0] + f[4] <= 10 for f in fulls)
    assert r[4] >= 5
assert max(r[1] for r in cs if T.case(r) == "C") + 2056 == 3736 and 2016 + 2056 == 4072
# the five structures with 1680 have exactly two full groups, both odd with a class of one element
for r in cs:
    if T.case(r) == "C" and r[1] == 1680:
        assert len(r[0][0]) == 2 and all(f[4] == 1 for f in r[0][0])
print("Statement 4c (a): the sizes hold in each of the 91 structures; 3736 and 4072")
vals = [14572, 17440, 11016, 14942, 12364, 3688, 4492, 16252]
assert max(vals) == 17440
# prime to 77
m77 = {c: max((T.best(r) - 2056) for r in T.rows if T.case(r) == c) for c in ["E24", "E+", "O24", "M", "V"]}
print("prime to 77: the numbers of the cases without the 2056:", m77, "; C5:", 2016 + 420, "; C and (a):", 1680 + 330 + 26 + 8)
assert m77["E24"] == 15384 and m77["O24"] == 12886 and max(m77["E+"], m77["M"], m77["V"], 2016 + 420) <= 12886
# heavy: least Tool 1 number
assert min(r[1] for r in T.rows if r[2]) == 22880 and sorted(r[1] for r in T.rows if r[2]) == sorted(
    [28872, 28728, 26880, 27000, 26880, 25344, 25200, 24024, 22880, 25200, 25088, 23760, 23520])
print("the thirteen heavy lists: Tool 1's numbers are N24's thirteen, least 22880")
print("(1) table: every number asserted, holds")

# ---- (2) recounts ----
def tpp_low(B, n, i):
    N, per, allp = mc.count(B, n, detail=True)
    tpp = np.setdiff1d(mc.union(per, [d for d in per if d % 5 ** i == 0 and d % 5 ** (i + 1) != 0]), per[5 ** i])
    low = mc.union(per, [d for d in per if d % 5 == 0 and d % 5 ** i != 0])
    high = mc.union(per, [d for d in per if d % 5 ** (i + 1) == 0])
    return N, len(tpp), len(low), len(high)

B16 = [120, 120, 120, 170, 45, 95, 145, 20, 70, 170, 45, 95, 145, 20, 70, 50, 155, 15, 85, 136, 31, 66, 171, 101]
o = ml.analyse(B16, 175)
N, tpp, low, high = tpp_low(B16, 175, o["i"])
print("h24a's multiset for the 16 | Z_175 | case %s | S = %s | |T''| = %d | |N'| = %d" % (o["case"], o["S"], tpp, N))
assert o["case"] == "O24" and tpp == 16 and N == 12886
B252 = [115, 60, 5, 20, 0, 66, 46, 61, 6, 126, 22, 72, 72, 72, 72, 72, 72, 72, 72, 72, 78, 128, 99, 149]
o = ml.analyse(B252, 175)
N, tpp, low, high = tpp_low(B252, 175, o["i"])
print("h24a's multiset for the 252 | Z_175 | case %s | S = %s | signings at the lower level = %d | |T''| = %d | |N'| = %d" % (o["case"], o["S"], low, tpp, N))
assert o["case"] == "C5" and low == 252 and N == 2268 and tpp == 0
# the author's multiset for the 1024 of Statement 3 (e')
B1024 = [5 * d for d in range(5) for _ in range(2)] + [1 + 25 * d for d, size in enumerate([4, 4, 2, 2, 2]) for _ in range(size)]
o = ml.analyse(B1024, 125)
N, tpp, low, high = tpp_low(B1024, 125, o["i"])
print("the author's multiset for the 1024 | Z_125 | case %s | S = %s | at a higher exponent of 5: %d | |N'| = %d" % (o["case"], o["S"], high, N))
assert o["case"] == "E+" and high == 1024 and N == 7888 and o["S"] == (((2, 2, 2, 2, 2),), (14,), 1)

# ---- (3) 3736 and 4072 without a live level below, built by me (level 3 on Z_9625; three groups in one class modulo 5, two in another) ----
rng = random.Random(7)
def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n
def spread(sizes, nres):
    cs_ = rng.sample(range(nres), len(sizes))
    out = []
    for s, c in zip(sizes, cs_):
        out += [c] * s
    rng.shuffle(out)
    return out
def level3(groups):
    a, b = rng.sample(range(5), 2)
    slots = [(a, d) for d in rng.sample(range(5), 3)] + [(b, d) for d in rng.sample(range(5), 2)]
    rng.shuffle(slots)
    out = []
    for g, (x, y) in zip(groups, slots):
        ds = rng.sample(range(5), len(g))
        for s, d in zip(g, ds):
            out += [x + 5 * y + 25 * d] * s
    return out
S7 = [4, 4, 4, 4, 4, 2, 2]
S11 = [4] + [2] * 10
for groups, want, cse in (([[7, 3, 1, 1, 1], [1] * 5, [2], [2], [2]], 3736, "C"), ([[7, 1, 1, 1, 1], [3, 1, 1, 1, 1], [2], [2], [2]], 3736, "C"),
                          ([[7, 1, 1, 1, 1], [1] * 5, [4], [2], [2]], 3736, "C"), ([[3, 1, 1, 1, 1], [1] * 5, [8], [2], [2]], 3736, "C"),
                          ([[1] * 5, [1] * 5, [8], [4], [2]], 3736, "C"),
                          ([[9, 1, 1, 1, 1], [1] * 5, [2], [2], [2]], 4072, "C5"), ([[1] * 5, [1] * 5, [10], [2], [2]], 4072, "C5")):
    r5 = level3(groups)
    B = [crt(t, (125, 7, 11)) for t in zip(r5, spread(S7, 7), spread(S11, 11))]
    o = ml.analyse(B, 9625)
    print("built: %s | Z_9625 | case %s | level %d | a live level below: %s | outside Pure_i and A: %d | |A| = %d | |N'| = %d | B = %s" % (
        groups, o["case"], o["i"], o["lowlive"], o["X"], o["A"], o["N"], sorted(B)), flush=True)
    assert o["case"] == cse and o["i"] == 3 and o["lowlive"] is False and o["N"] == want and o["X"] == 0
# my five multisets with 3736 of the first look: were they without a live level below?  (They were on Z_1925.)
first = [l for l in open("../built-cases.out") if l.startswith("C: [[")]
for l in first:
    B = eval(l.split("B = ")[1])
    o = ml.analyse(B, 1925)
    print("first look: %s | |N'| = %d | a live level below: %s" % (l.split(" | ")[0], o["N"], o["lowlive"]))
print("done: no assertion failed")
