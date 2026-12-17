# Reader, twenty-first look: my check of the theorem's file (depth 3, boxi-8) against the author's record (every T, every T0,
# the eight coefficients as exact fractions) and the check's print-outs; the whole numbers by remainders; cubes; rank of my boxes.
# usage: python -I -B rdr21_cmp.py LONG-FOLDER
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
from fractions import Fraction as Fr
LONG = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
D, K, U, T, T0, poly = L.check(os.path.join(LONG, "boxfull-3-d3-boxi-8.json"))
R = json.load(open(os.path.join(LONG, "boxfull-3-d3-boxi-8.poly.json")))
tT = {(a, tuple(w)): v for a, w, v in R["T"]}; tT0 = {tuple(t): v for t, v in R["T0"]}
print("D = %d; K of %d digits, 216 divides it: %s; the same K as the author's record: %s; lists %d (4 for each of %d ways and classes), each of 930 whole numbers (my check refuses any other)" % (D, len(str(K)), K % 216 == 0, K == R["K"], len(U), len(U) // 4))
print("T: mine %d, the same keys: %s, differing: %d;  T0: mine %d, the same keys: %s, differing: %d" % (len(T), set(T) == set(tT), sum(1 for k in T if T[k] != tT.get(k)), len(T0), set(T0) == set(tT0), sum(1 for k in T0 if T0[k] != tT0.get(k))))
same = True
for k, v in poly.items():
    a = Fr(v, K); ks = "".join(map(str, k)); b = Fr(R["coef"][ks][0], R["coef"][ks][1]); same &= a == b
c = Fr(poly[()], K)
print("the eight coefficients the same as the record's, as exact fractions: %s; mine: %s and the constant %s = %.12f" % (same, [str(Fr(v, K)) for k, v in poly.items() if k != ()], c, float(c)))
print("the constant's denominator = 7 * 27 * 2^28: %s; 3.7795 < constant < 3.7796: %s" % (c.denominator == 7 * 27 * 2 ** 28, Fr(37795, 10000) < c < Fr(37796, 10000)))
for nm in ("check-d3-boxi-8.out", "boxfull-3-d3-boxi-8.checked.out"):
    out = open(os.path.join(LONG, nm)).read(); m = re.search(r"\n   1 +(\d+)/(\d+)  \(= ([0-9.]+)\)", out)
    print("%s: constant %s/%s (= %s); the same fraction as mine: %s; six lines with 0: %s; 1/7 for the product: %s; classes failing (M) on it: %s" % (nm, m.group(1), m.group(2), m.group(3), Fr(int(m.group(1)), int(m.group(2))) == c, len(re.findall(r"^   N[012]( N[012])?  +0  \(= 0\.000000000\)$", out, re.M)) == 6, bool(re.search(r"N0 N1 N2  1/7 ", out)), re.findall(r"not their own mirror image there: ?(\d*)", out)))
fl = lambda q: q.numerator // q.denominator
print("whole numbers: floor(r/7 + constant) for r = 0..6: %s; less the rounding up of r/7 (0 for r = 0, else 1): %s" % ([fl(Fr(r, 7) + c) for r in range(7)], [fl(Fr(r, 7) + c) - (1 if r else 0) for r in range(7)]))
c14 = Fr(*[int(x) for x in json.load(open(os.path.join(HERE, "rdr11-boxfull-3-d3-boxi-3.poly.json")))["coefficients"][""].split("/")])
print("Theorem 14's constant (my record of the twentieth look): %s = %.9f; floor(r/7 + c14): %s; so Theorem 15 gains for remainders %s" % (c14, float(c14), [fl(Fr(r, 7) + c14) for r in range(7)], [r for r in range(7) if fl(Fr(r, 7) + c14) > fl(Fr(r, 7) + c)]))
print("the constant lies between 26/7 = %.6f and 27/7 = %.6f: %s; constant - 26/7 = %.6f; 27/7 - constant = %.6f; a constant just below 26/7 would lower the whole number for remainders %s; just below 25/7: %s" % (26 / 7, 27 / 7, Fr(26, 7) <= c < Fr(27, 7), float(c - Fr(26, 7)), float(Fr(27, 7) - c), [r for r in range(7) if fl(Fr(r, 7) + Fr(26, 7) - Fr(1, 10**9)) < fl(Fr(r, 7) + c)], [r for r in range(7) if fl(Fr(r, 7) + Fr(25, 7) - Fr(1, 10**9)) < fl(Fr(r, 7) + c)]))
for w in ("3.752823", "3.730590", "3.713215", "3.700261", "3.694686"):
    print("   a solver's worth %s: 26/7 less it = %.6f" % (w, float(Fr(26, 7) - Fr(w))))
for N in (12, 13, 14, 15, 16, 17, 18, 19, 20, 25):
    q = Fr(N ** 3, 7) + c; print("   cube of side %d: cells %d, a seventh %.2f rounded up %d; Theorem 15: %d (remainder of the cells by seven: %d); Theorem 14: %d" % (N, N ** 3, N ** 3 / 7, -(-N ** 3 // 7), fl(q), N ** 3 % 7, fl(Fr(N ** 3, 7) + c14)))
for b in ((12, 12, 12), (12, 13, 15), (14, 12, 13)):
    n = b[0] * b[1] * b[2]; print("   box %s: the polynomial's value %.6f" % (b, float(Fr(n, 7) + c)))
boxes = [(12,12,12),(12,13,15),(14,12,13),(12,12,17),(13,13,13),(15,12,12),(12,16,12),(13,12,19),(12,14,16),(17,13,12),(13,13,15),(12,13,17),(15,15,15),(16,12,13),(14,14,14)]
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
