# Referee's arithmetic (integers and fractions only) and counts by values.
#  part 1: NP(r), r = 10..24, read from T24's "Given" line, against floor(0.0046355*2^r)
#  part 2: NP(m) = floor(0.0046355*2^m), m = 26..38, and its share of C(m, m/2)
#  part 3: h0(m) for every even m <= 60 (and the rule of Corollary J5 (i) up to 2000)
#  part 4: the constants of Remark J6 (b)
#  part 5: counts by values at 26 to 38 elements (thresholds of J5; the author's two largest ratios; others)
#  part 6 (argument "n24"): N24's multiset on Z_385, every signing
import sys, re
from fractions import Fraction as Fr
from math import comb, gcd
import numpy as np
from reflib import field_for, divisors, part_prime_to_3, central, bad_sets, union, classes

T24 = "/home/agent3/lean/lift-check/even/round24e/t24/result.final.md"


def cfr(h):
    return Fr(comb(h, h // 2), 2 ** h)


print("== part 1: NP(r) of T24's Given against 0.0046355*2^r")
text = open(T24, encoding="utf-8").read().replace("\n", " ")
mm = re.search(r"\*\*NP\(r\)\*\* = ([0-9, ]+) for r = 2, 4, …, 24", text)
assert mm, "NP line not found"
NPlist = [int(t) for t in mm.group(1).split(",")]
assert len(NPlist) == 12
NP = {2 * (i + 1): v for i, v in enumerate(NPlist)}
print("read from T24:", NP)
for r in range(2, 25, 2):
    fl = 46355 * 2 ** r // 10 ** 7
    assert NP[r] <= fl, r
    assert (46355 * 2 ** r) % 10 ** 7 != 0
    q = Fr(46355 * 2 ** r, 10 ** 7) / NP[r] if NP[r] else None
    # the largest h with NP(r) < 0.009271*c_h*2^r
    hs = [h for h in range(1, r + 1) if NP[r] * 10 ** 6 < 9271 * cfr(h) * 2 ** r]
    print("r=%2d NP=%6d floor(0.0046355*2^r)=%6d  0.0046355*2^r=%.3f  quotient=%s  largest h with NP < 0.009271 c_h 2^r: %d"
          % (r, NP[r], fl, 46355 * 2 ** r / 10 ** 7, ("%.4f" % float(q)) if q else "-", max(hs)))

print("== part 2: NP(m) = floor(0.0046355*2^m) and its share of C(m, m/2)")
for m in range(26, 39, 2):
    fl = 46355 * 2 ** m // 10 ** 7
    assert (46355 * 2 ** m) % 10 ** 7 != 0
    C = comb(m, m // 2)
    sh7 = fl * 10 ** 7 // C          # share cut after seven places
    print("m=%d NP=%d  C(m,m/2)=%d  share=0.%07d (cut)  to five places %.5f   exact bound %s"
          % (m, fl, C, sh7, round(Fr(fl, C), 5), Fr(46355 * 2 ** m, 10 ** 7)))

print("== part 3: h0(m) = least h with 1.182175*c_h < 1/sqrt(m), exact; even m <= 60")
A = Fr(1182175, 10 ** 6)


def below(h, m):
    return A * A * cfr(h) ** 2 * m < 1


PI_LO = Fr(314159265358979, 10 ** 14)
PI_HI = Fr(314159265358980, 10 ** 14)
lam_lo = 2 * A * A / PI_HI
lam_hi = 2 * A * A / PI_LO
print("lambda between %.12f and %.12f" % (float(lam_lo), float(lam_hi)))
assert lam_hi < Fr(8897002, 10 ** 7)
row = []
maxdiff = 0
for m in range(2, 2001, 2):
    good = [h for h in range(1, m + 1) if below(h, m)]
    if not good:
        if m <= 60:
            row.append((m, None))
        continue
    h0 = good[0]
    assert good == list(range(h0, m + 1)), ("not an upper set", m)
    # ceil(lambda*m - 1/2): the same with both bounds for pi, or say so
    import math
    c_lo = math.ceil(lam_lo * m - Fr(1, 2))
    c_hi = math.ceil(lam_hi * m - Fr(1, 2))
    assert c_lo == c_hi, ("pi not sharp enough", m)
    assert h0 <= c_lo, ("rule (i) below the exact threshold", m)
    maxdiff = max(maxdiff, c_lo - h0)
    if m <= 60 or m in (100, 1000):
        row.append((m, h0, m - h0, c_lo))
for t in row:
    print("  m, h0, m - h0, ceil(lambda m - 1/2):", t)
print("largest ceil(lambda m - 1/2) - h0(m) over even m <= 2000:", maxdiff)
# the bound c_h < sqrt(2/(pi (h+1/2))) for h < 3000 (with the upper bound for pi)
for h in range(1, 3000):
    assert cfr(h) ** 2 * PI_HI * (2 * h + 1) < 4, h
    if h > 1:
        assert cfr(h) <= cfr(h - 1)
print("c_h^2 * pi * (h + 1/2) < 2 and c_h not increasing: asserted for 1 <= h < 3000")

print("== part 4: Remark J6 (b)")
print("0.009271*3/8 =", Fr(9271, 10 ** 6) * Fr(3, 8), "=", float(Fr(9271, 10 ** 6) * Fr(3, 8)), " above 0.0034766:",
      Fr(9271, 10 ** 6) * Fr(3, 8) > Fr(34766, 10 ** 7))
print("0.009270181*3/8 =", float(Fr(9270181, 10 ** 9) * Fr(3, 8)), " at most 0.0034766:",
      Fr(9270181, 10 ** 9) * Fr(3, 8) <= Fr(34766, 10 ** 7))
print("0.009271*5/16 =", float(Fr(9271, 10 ** 6) * Fr(5, 16)), " at most 0.0034766:",
      Fr(9271, 10 ** 6) * Fr(5, 16) <= Fr(34766, 10 ** 7))
for s, name in ((Fr(9271, 10 ** 6), "0.009271"), (Fr(9270181, 10 ** 9), "0.009270181")):
    out = []
    for m in list(range(26, 72, 2)) + [100, 200, 400, 1000]:
        h = next(h for h in range(1, m + 1) if s * cfr(h) <= Fr(35, 1000) * cfr(m))
        out.append((m, h))
    print("s = %s: least h with s*c_h <= 0.035*c_m:" % name, out)

print("== part 5: counts by values (every signing in groups, every divisor)")


def by_values(elts, n):
    """elts: list of (element, multiplicity).  returns (2^m check, nbad, |N'|, |F0|)"""
    q, w = field_for(n)
    m = sum(g for _, g in elts)
    assert q > 4 * m
    L = part_prime_to_3(n)
    # the grid of the sums t_j of the signs on each distinct element, with weights
    sums = [np.arange(-g, g + 1, 2, dtype=np.int64) for _, g in elts]
    wts = [np.array([comb(g, (g + int(t)) // 2) for t in s], dtype=np.int64) for (_, g), s in zip(elts, sums)]
    grids = np.meshgrid(*sums, indexing="ij")
    wgrid = np.ones(grids[0].shape, dtype=np.int64)
    for j, wt in enumerate(wts):
        shape = [1] * len(elts)
        shape[j] = len(wt)
        wgrid = wgrid * wt.reshape(shape)
    assert int(wgrid.sum()) == 2 ** m
    bad = {}
    for k in range(n):
        d = n // gcd(k, n)
        v = np.zeros(grids[0].shape, dtype=np.int64)
        for (b, _), gsum in zip(elts, grids):
            v += gsum * pow(w, (k * b) % n, q)
        z = (v % q) == 0
        bad[d] = (bad[d] & z) if d in bad else z
    F0 = bad[1]
    allbad = np.zeros(F0.shape, dtype=bool)
    for d in bad:
        allbad |= bad[d]
    N = np.zeros(F0.shape, dtype=bool)
    for d in divisors(L):
        N |= bad[d]
    return m, int(wgrid[allbad].sum()), int(wgrid[N & ~F0].sum()), int(wgrid[F0].sum())


def report(name, elts, n):
    m, nbad, nNp, nF0 = by_values(elts, n)
    assert nF0 == comb(m, m // 2)
    L = part_prime_to_3(n)
    cl = {}
    for b, g in elts:
        cl[b % L] = cl.get(b % L, 0) + g
    h = max(cl.values())
    mult = {}
    for b, g in elts:
        mult[b % n] = mult.get(b % n, 0) + g
    g = max(mult.values())
    for hh in cl.values():
        assert nNp * 10 ** 6 < 9271 * cfr(hh) * 2 ** m, ("J2", name)
    for gg in mult.values():
        assert nbad * 10 ** 6 < 1182175 * cfr(gg) * 2 ** m, ("J4", name)
    assert nNp * 10 ** 7 < 46355 * 2 ** m
    sq = Fr(nbad, 2 ** m) ** 2 * m
    print("  %-44s m=%d n=%d: bad %d (sum 0: %d), N'=%d; largest class mod L %d: N'/(0.009271 c_h 2^m)=%.4f; "
          "N'/(0.0046355 2^m)=%.4f; N'/C(m,m/2)=%.5f; multiplicity %d: bad/(1.182175 c_g 2^m)=%.4f; share^2*m=%.4f %s"
          % (name, m, n, nbad, nF0, nNp, h, float(nNp * 10 ** 6 / (9271 * cfr(h) * 2 ** m)),
             float(Fr(nNp * 10 ** 7, 46355 * 2 ** m)), nNp / comb(m, m // 2), g,
             float(nbad * 10 ** 6 / (1182175 * cfr(g) * 2 ** m)), float(sq), "(below 1/sqrt m)" if sq < 1 else "(NOT below 1/sqrt m)"))
    return nbad, nNp


# self-test of the counter by values against the counter of every signing (16 elements)
for elts, n in (([(3, 8), (4, 2), (0, 2), (1, 2), (2, 2)], 5), ([(7, 6), (10, 2), (13, 2), (1, 2), (4, 2), (8, 1), (11, 1)], 45),
                ([(2, 4), (9, 4), (16, 2), (23, 2), (30, 2), (5, 1), (33, 1)], 35)):
    B = []
    for b, g in elts:
        B += [b] * g
    bad = bad_sets(B, n)
    size = 1 << len(B)
    nb = int(union(bad, divisors(n), size).sum())
    npr = int((union(bad, divisors(part_prime_to_3(n)), size) & ~bad[1]).sum())
    m_, nbad_, nNp_, _ = by_values(elts, n)
    assert (nb, npr) == (nbad_, nNp_), (elts, n, nb, npr, nbad_, nNp_)
print("  self-test: by values = every signing on three multisets of 16 elements (asserted)")

print(" -- Corollary J5 at the threshold")
report("26: 23 copies and 3 others (first layer of 3)", [(7, 23), (22, 1), (37, 1), (12, 1)], 45)
report("26: 23 copies, 3 others in one class mod 5", [(1, 23), (6, 1), (11, 1), (16, 1)], 25)
report("26: 23 copies, 3 single others mod 7", [(3, 23), (4, 1), (5, 1), (0, 1)], 7)
report("32: 27 copies, pairs at 3 and one at 9", [(0, 27), (1, 2), (2, 2), (3, 1)], 9)
report("32: 27 copies, 4 singles at 5 and one more", [(0, 27), (3, 1), (6, 1), (9, 1), (12, 1), (5, 1)], 15)
report("38: 33 copies, pairs at 3 and one at 9", [(4, 33), (5, 2), (6, 2), (7, 1)], 9)
print(" -- one step below the threshold (J4 is silent there): 21 copies and 5 others, 26 elements")
report("26: 21 copies, pairs at 3 and one at 9", [(0, 21), (1, 2), (2, 2), (3, 1)], 9)
print(" -- the author's largest ratios, counted again, and other heavy shapes")
for m in range(26, 39, 2):
    report("%d: m-8 copies beside pairs for 5" % m, [(2, m - 8), (3, 2), (4, 2), (0, 2), (1, 2)], 5)
report("26: lists (6,6,6,4,4) modulo 5", [(0, 6), (1, 6), (2, 6), (3, 4), (4, 4)], 5)
report("38: lists (8,8,8,8,6) modulo 5", [(0, 8), (1, 8), (2, 8), (3, 8), (4, 6)], 5)
report("38: lists (10,8,8,6,6) modulo 5", [(0, 10), (1, 8), (2, 8), (3, 6), (4, 6)], 5)
for m in (26, 32, 38):
    report("%d: m-16 copies beside fours for 5" % m, [(2, m - 16), (3, 4), (4, 4), (0, 4), (1, 4)], 5)
    report("%d: m-16 copies, pairs for 5 on two levels" % m,
           [(7, m - 16), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (17, 2), (22, 2), (2, 2)], 25)
    report("%d: m-10 copies, (4,2,2,2) for 5" % m, [(2, m - 10), (3, 4), (4, 2), (0, 2), (1, 2)], 5)
    report("%d: (m-8)/2 + (m-8)/2 in one class mod 5, spread mod 3" % m,
           [(2, (m - 8) // 2), (7, (m - 8) // 2), (3, 2), (4, 2), (0, 2), (1, 2)], 15)
    report("%d: m-12 copies beside pairs for 7" % m, [(3, m - 12)] + [((3 + t) % 7, 2) for t in range(1, 7)], 7)
    report("%d: m-12 copies, pairs along the 3-chain, three levels" % m,
           [(0, m - 12), (9, 2), (18, 2), (3, 2), (6, 2), (1, 2), (2, 2)], 27)
    report("%d: m-8 copies, pairs along the 3-chain, two levels" % m, [(0, m - 8), (3, 2), (6, 2), (1, 2), (2, 2)], 9)
    report("%d: m-8 copies, fours at 3" % m, [(0, m - 8), (1, 4), (2, 4)], 3)
    report("%d: m-12 copies, fours at 3 and pairs at 9" % m, [(0, m - 12), (1, 4), (2, 4), (3, 2), (6, 2)], 9)

if len(sys.argv) > 1 and sys.argv[1] == "n24":
    print("== part 6: N24's multiset E385-0 on Z_385, every signing, every divisor")
    B = [8, 9, 16, 21, 34, 47, 50, 60, 61, 63, 69, 79, 90, 165, 220, 241, 257, 261, 272, 273, 287, 290, 348, 381]
    n = 385
    bad = bad_sets(B, n)
    size = 1 << 24
    F0 = bad[1]
    Np = union(bad, divisors(385), size) & ~F0
    c = int(Np.sum())
    print("  |F0| =", int(F0.sum()), " |N'| =", c, " by divisor (outside sum 0):",
          {d: int((bad[d] & ~F0).sum()) for d in sorted(bad)})
    for M in (5, 7, 11, 35, 55, 77, 385):
        cl = classes(B, M)
        print("  classes modulo %d: sizes %s" % (M, sorted((len(v) for v in cl.values()), reverse=True)))
    h = max(len(v) for v in classes(B, 385).values())
    print("  N'/(0.0046355*2^24) = %.4f ; with the largest class modulo 385 (h=%d): N'/(0.009271 c_h 2^24) = %.4f"
          % (c * 10 ** 7 / (46355 * 2 ** 24), h, float(c * 10 ** 6 / (9271 * cfr(h) * 2 ** 24))))
    assert c * 10 ** 7 < 46355 * 2 ** 24
