# look2.py -- second look: counts and an enumeration of the referee's own for what the first and the second referee drew.
import itertools, random, time
from collections import Counter
from math import gcd
import numpy as np
import rc20 as rc, row20, famtest
t0 = time.time()
# --- Remark U20: the multiset on Z_455
U20 = [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]
bs = rc.badsets(U20, 455)
print("Remark U20: classes modulo 5:", sorted(Counter(b % 5 for b in U20).values()), "; modulo 7:", sorted(Counter(b % 7 for b in U20).values()),
      "; modulo 13:", sorted(Counter(b % 13 for b in U20).values()), "; twenty equal signs bad exactly at", [d for d in rc.divisors(455) if bs[d][0]])
# --- Remark E20': the multiset on Z_1001
E = [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]
bs = rc.badsets(E, 1001)
F0 = rc.sigma(20, range(20)) == 0
sg = rc.sigma(20, range(20))
N = np.zeros(1 << 20, dtype=bool)
for d in rc.divisors(1001):
    if d > 1: N |= bs[d]
NP = N & ~F0
kinds = Counter()
for s in np.nonzero(NP)[0]:
    kinds[(tuple(d for d in rc.divisors(1001) if d > 1 and bs[d][s]), abs(int(sg[s])))] += 1
print("Remark E20': on Z_1001 |N'| =", int(NP.sum()), "; (divisors > 1 at which bad, |sum|): number of signings:", sorted(kinds.items()))
# --- Remark W20''': the classes of six of multisets with 34434
def tree_of_six(K, n):
    j, cl = row20.split_p(K, n, 3)
    return j, tuple(sorted((len(v) for v in cl.values()), reverse=True)) if j else None
named = [(2835, [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]),
         (8505, [1025, 1025, 1265, 1265, 2672, 2672, 2828, 2828, 3914, 3914, 4493, 4493, 4846, 4846, 4881, 4881, 5072, 5072, 7319, 7319]),
         (14175, [1579, 1579, 1795, 1795, 4042, 4042, 6490, 6490, 8966, 8966, 10348, 10348, 10348, 10348, 10401, 10401, 10612, 10612, 11569, 11569]),
         (2835, [36, 36, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598, 2684, 2684])]
for n, B in named:
    j0, cl = row20.split_p(B, n, 3)
    C = [B[t] for t in max(cl.values(), key=len)]
    j1, clC = row20.split_p(C, n, 3)
    out = []
    for v in clC.values():
        K = [C[t] for t in v]
        if len(K) == 6:
            tot, by = rc.count_all(K, n)
            out.append((tree_of_six(K, n), tot - by[1]))
    out.sort()
    print("Remark W20''': Z_%d: the two classes of six of C (split level in the own tree, its 3-split), bad signings outside sum 0:" % n, out,
          "; different split levels:", out[0][0][0] != out[1][0][0], "; the lower one is (2,2,2):", out[0][0][1] == (2, 2, 2))
# --- Remark X: my own enumeration
P = [5, 7, 11, 13, 17, 19]
LIM = 20
def mins_prime(p):
    d = {}
    for c in range(1, LIM // p + 1):
        d[p * c] = p * c; d[-p * c] = p * c
    return d
def mins_two(p, q):          # p < q: u on Z_p (p positions), w on Z_q (q columns); after a shift sum|u| <= 20 // q
    d = {}
    cap = LIM // q
    upats = [()]
    for k in range(1, cap + 1):
        for vals in itertools.combinations_with_replacement([v for v in range(-cap, cap + 1) if v], k):
            if sum(abs(v) for v in vals) <= cap: upats.append(vals)
    for u in set(upats):
        g = lambda t: (p - len(u)) * abs(t) + sum(abs(v + t) for v in u)
        g0 = g(0)
        ts = [t for t in range(-8, 9) if t and g(t) <= LIM]
        def rec(start, k, cost, sw):
            # k columns chosen so far with nonzero w; the other q - k columns have w = 0 and cost g0 each
            tot = cost + (q - k) * g0
            if tot <= LIM:
                s = q * sum(u) + p * sw
                if s and (s not in d or tot < d[s]): d[s] = tot
            if k == q: return
            for i in range(start, len(ts)):
                c2 = cost + g(ts[i])
                if c2 + (q - k - 1) * min(g0, 0) <= LIM:
                    rec(i, k + 1, c2, sw + ts[i])
        rec(0, 0, 0, 0)
    return d
mods = {p: mins_prime(p) for p in P}
for p, q in itertools.combinations(P, 2): mods[p * q] = mins_two(p, q)
# hold the two-prime list against a direct search on Z_35: all f on Z_5 x Z_7 of the form u + w with small entries
d35 = {}
for u in itertools.product(range(-2, 3), repeat=5):
    if u[0] != min(u): continue
    for wv in itertools.combinations_with_replacement(range(-3, 4), 7):
        tot = sum(abs(a + b) for a in u for b in wv)
        if tot <= LIM:
            s = 7 * sum(u) + 5 * sum(wv)
            if s and (s not in d35 or tot < d35[s]): d35[s] = tot
print("Remark X: least numbers of elements on Z_35 by the sum (enumeration against a direct search over u in [-2,2]^5 up to order, w in [-3,3]^7):",
      "equal" if d35 == mods[35] else ("DIFFERENT", sorted(d35.items()), sorted(mods[35].items())))
found = {16: [], 18: [], 20: []}
for M1, M2 in itertools.combinations(sorted(mods), 2):
    if gcd(M1, M2) != 1: continue
    for s in mods[M1]:
        if s > 0 and s in mods[M2]:
            m = max(mods[M1][s], mods[M2][s])
            for size in (16, 18, 20):
                if m <= size: found[size].append(((M1, M2), s, m))
print("Remark X: moduli:", len(mods), "(6 primes and 15 products); coprime pairs sharing a sum other than 0 (pair, sum, least number of elements):")
for size in (16, 18, 20): print("   with at most %d elements:" % size, found[size])
print("   least numbers for the sums named: 91:", {s: mods[91][s] for s in (6, 20) if s in mods[91]}, "; 55:", {s: mods[55][s] for s in (6, 20) if s in mods[55]},
      "; 65:", {s: mods[65].get(s) for s in (18,)}, "; 77:", {s: mods[77].get(s) for s in (18,)}, "; 85:", {s: mods[85].get(s) for s in (20,)}, "; 95:", {s: mods[95].get(s) for s in (20,)})
# --- Remark V18': eighteen elements with classes (4,4,4,3,3) at 5
rnd = random.Random(11)
vals = Counter(); n7 = 0; cnt = 0
tstart = time.time()
while time.time() - tstart < 75:
    m = rnd.choice([35, 35, 385, 455, 245])
    c5 = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 3 + [4] * 3
    if rnd.random() < 0.5:      # the structure of the proof: (3,3,3,3,2,2,2) at 7, the classes of three on three residues, those of four on the four others
        c7 = [3, 4, 5, 6] * 3 + [0, 1, 2] * 2
    else:
        c7 = [rnd.randrange(7) for _ in range(18)] if rnd.random() < 0.5 else famtest.deal(rnd, (4, 4, 2, 2, 2, 2, 2, 2), 0.0)[:18]
    res = []
    for t in range(18):
        r = [c5[t], c7[t] % 7]
        mm = [5, 7]
        if m == 385: r.append(rnd.choice([0, 0, 0, 1, 2])); mm.append(11)
        if m == 455: r.append(rnd.choice([0, 0, 0, 1, 2])); mm.append(13)
        if m == 245: r[1] = c7[t] % 7 + 7 * rnd.choice([0, 0, 1]); mm = [5, 49]
        res.append(famtest.crt(r, mm))
    bsA = rc.badsets(res, m)
    F0A = rc.sigma(18, range(18)) == 0
    NA = np.zeros(1 << 18, dtype=bool); with5 = np.zeros(1 << 18, dtype=bool)
    for d in rc.divisors(m):
        if d > 1:
            NA |= bsA[d]
            if d % 5 == 0: with5 |= bsA[d]
    NA &= ~F0A
    v = int(NA.sum()); cnt += 1; vals[v] += 1
    assert v <= 32, (res, m, v)
    # signings of N' not bad at any divisor prime to 5: then the structure of the remark
    onlyfive = NA.copy()
    for d in rc.divisors(m):
        if d > 1 and d % 5: onlyfive &= ~bsA[d]
    if onlyfive.any():
        n7 += 1
        f7 = row20.one_full_group(res, m, 7)
        assert f7 is not None and f7[1] == (3, 3, 3, 3, 2, 2, 2) and v <= 2, (res, m, v, f7)
print("Remark V18': %d multisets of eighteen elements with classes (4,4,4,3,3) modulo 5 on Z_35, Z_245, Z_385, Z_455: |N'| by value: %s; asserted |N'| <= 32; with a signing of N' bad only at divisors with 5: %d, each (3,3,3,3,2,2,2) at 7 with |N'| <= 2 (asserted)" % (cnt, sorted(vals.items()), n7))
print("%.0f s" % (time.time() - t0))
