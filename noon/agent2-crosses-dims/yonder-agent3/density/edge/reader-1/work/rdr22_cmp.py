# Reader, twenty-second look: my check of the theorem's file (depth 3, boxl-1) against the author's record (every T, every T0,
# the eight coefficients as exact fractions) and the check's print-outs; the whole numbers by remainders; the boxes of fewest
# cells that gain; the count of what the tiling leaves in a box, by my own reckoning; the next whole number.
# usage: python -I -B rdr22_cmp.py LONG-FOLDER
import sys, os, json, re, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
from fractions import Fraction as Fr
LONG = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
D, K, U, T, T0, poly = L.check(os.path.join(LONG, "boxfull-3-d3-boxl-1.json"))
R = json.load(open(os.path.join(LONG, "boxfull-3-d3-boxl-1.poly.json")))
tT = {(a, tuple(w)): v for a, w, v in R["T"]}; tT0 = {tuple(t): v for t, v in R["T0"]}
print("D = %d; K of %d digits, 216 divides it: %s; the same K as the author's record: %s; lists %d (4 for each of %d ways and classes), each of 930 whole numbers (my check refuses any other)" % (D, len(str(K)), K % 216 == 0, K == R["K"], len(U), len(U) // 4))
print("T: mine %d, the same keys: %s, differing: %d;  T0: mine %d, the same keys: %s, differing: %d" % (len(T), set(T) == set(tT), sum(1 for k in T if T[k] != tT.get(k)), len(T0), set(T0) == set(tT0), sum(1 for k in T0 if T0[k] != tT0.get(k))))
same = True
for k, v in poly.items():
    a = Fr(v, K); ks = "".join(map(str, k)); b = Fr(R["coef"][ks][0], R["coef"][ks][1]); same &= a == b
c = Fr(poly[()], K)
print("the eight coefficients the same as the record's, as exact fractions: %s; mine: %s and the constant %s = %.12f" % (same, [str(Fr(v, K)) for k, v in poly.items() if k != ()], c, float(c)))
for nm in ("check-d3-boxl-1.out", "boxfull-3-d3-boxl-1.checked.out"):
    out = open(os.path.join(LONG, nm)).read(); m = re.search(r"\n   1 +(\d+)/(\d+)  \(= ([0-9.]+)\)", out)
    print("%s: constant %s/%s (= %s); the same fraction as mine: %s; six lines with 0: %s; 1/7 for the product: %s; classes failing (M) on it: %s" % (nm, m.group(1), m.group(2), m.group(3), Fr(int(m.group(1)), int(m.group(2))) == c, len(re.findall(r"^   N[012]( N[012])?  +0  \(= 0\.000000000\)$", out, re.M)) == 6, bool(re.search(r"N0 N1 N2  1/7 ", out)), re.findall(r"not their own mirror image there: ?(\d*)", out)))
fl = lambda q: q.numerator // q.denominator
print("whole numbers: floor(r/7 + constant) for r = 0..6: %s; less the rounding up of r/7 (0 for r = 0, else 1): %s" % ([fl(Fr(r, 7) + c) for r in range(7)], [fl(Fr(r, 7) + c) - (1 if r else 0) for r in range(7)]))
c15 = Fr(*[int(x) for x in json.load(open(os.path.join(HERE, "rdr11-boxfull-3-d3-boxi-8.poly.json")))["coefficients"][""].split("/")])
print("Theorem 15's constant (my record of the twenty-first look): %s = %.9f; floor(r/7 + c15): %s; so Theorem 16 gains for remainders %s" % (c15, float(c15), [fl(Fr(r, 7) + c15) for r in range(7)], [r for r in range(7) if fl(Fr(r, 7) + c15) > fl(Fr(r, 7) + c)]))
print("the constant lies between 25/7 = %.6f and 26/7 = %.6f: %s; constant - 25/7 = %.6f; 26/7 - constant = %.6f; a constant just below 25/7 would lower the whole number for remainders %s" % (25 / 7, 26 / 7, Fr(25, 7) <= c < Fr(26, 7), float(c - Fr(25, 7)), float(Fr(26, 7) - c), [r for r in range(7) if fl(Fr(r, 7) + Fr(25, 7) - Fr(1, 10**9)) < fl(Fr(r, 7) + c)]))
print("remainders of cubes by seven: %s" % sorted(set(n ** 3 % 7 for n in range(7))))
for b in ((12, 12, 12), (12, 13, 15), (14, 12, 13)):
    n = b[0] * b[1] * b[2]; print("   box %s: the polynomial's value %.6f" % (b, float(Fr(n, 7) + c)))
# the boxes with every side 12 or more whose number of cells leaves 2 by seven, by their number of cells (sides in rising order)
gain = sorted((m * n * h, m, n, h) for m in range(12, 120) for n in range(m, 120) for h in range(n, 400) if m * n * h <= 5000 and m * n * h % 7 == 2)
print("boxes (sides in rising order, each 12 or more) with at most 5000 cells that leave 2 by seven: %d; the first 12 by their cells: %s" % (len(gain), [(a, "%dx%dx%d" % (m, n, h)) for a, m, n, h in gain[:12]]))
print("the eighth has %d cells, the ninth %d: a tie at the cut: %s" % (gain[7][0], gain[8][0], gain[7][0] == gain[8][0]))
def counts(box, coef):
    cnt = [0] * 7
    for x in range(box[0]):
        for y in range(box[1]):
            for z in range(box[2]): cnt[(coef[0] * x + coef[1] * y + coef[2] * z) % 7] += 1
    return cnt
def crosses_ok(box, coef, s):          # the cells picked are pairwise three or more steps apart (by the differences of the lattice: no difference of at most two steps leaves 0)
    return all((coef[0] * dx + coef[1] * dy + coef[2] * dz) % 7 != 0 for dx in range(-2, 3) for dy in range(-2, 3) for dz in range(-2, 3) if 0 < abs(dx) + abs(dy) + abs(dz) <= 2)
perms = list(itertools.permutations((1, 2, 3))); signs = list(itertools.product((1, -1), repeat=3))
print("every one of the 48 ways (6 orders, 8 choices of signs) gives cells pairwise three or more steps apart: %s" % all(crosses_ok(None, tuple(s_ * p_ for s_, p_ in zip(sg, p)), 0) for p in perms for sg in signs))
for a, m, n, h in gain[:8]:
    box = (m, n, h); c42 = [counts(box, p) for p in perms]; best42 = max(max(cc) for cc in c42)
    samesets = all(sorted(counts(box, tuple(s_ * p_ for s_, p_ in zip(sg, p)))) == sorted(counts(box, p)) for p in perms for sg in signs)
    plain = max(counts(box, (1, 2, 3))); least = min(min(cc) for cc in c42)
    print("   %2d by %2d by %2d: cells %d, a seventh %.2f, rounded up %d; the largest of the 42 counts %d (of the plain order 1, 2, 3 alone: %d; the least of the 42: %d; the six orders' largest: %s); the other signs give the same seven counts in another order: %s; Theorem 15: %d; Theorem 16: %d; Theorem 16 less the count: %d" % (m, n, h, a, a / 7, -(-a // 7), best42, plain, least, [max(cc) for cc in c42], samesets, fl(Fr(a, 7) + c15), fl(Fr(a, 7) + c), fl(Fr(a, 7) + c) - best42))
boxes = [(12,12,12),(12,13,15),(14,12,13),(12,12,17),(13,13,13),(15,12,12),(12,16,12),(13,12,19),(12,14,16),(17,13,12),(12,12,18),(13,13,16),(12,13,13),(13,13,15),(12,13,17),(15,15,15),(16,12,13),(14,14,14)]
M = [[Fr(v) for v in (a*b*h, a*b, a*h, b*h, a, b, h, 1)] for a, b, h in boxes]; rk = 0
for col in range(8):
    piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
    if piv is None: continue
    M[rk], M[piv] = M[piv], M[rk]
    for i in range(len(M)):
        if i != rk and M[i][col] != 0:
            f = M[i][col] / M[rk][col]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
    rk += 1
print("my %d boxes: the rank of their eight products of the sides: %d; remainders of their cells by seven: %s" % (len(boxes), rk, [a * b * h % 7 for a, b, h in boxes]))
