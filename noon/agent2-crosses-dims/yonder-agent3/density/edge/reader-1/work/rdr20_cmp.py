# Reader, twentieth look: my check of the theorem's file (depth 3, boxi-3) against the author's record (every T, every T0,
# the eight coefficients as exact fractions) and the check's print-out; the whole numbers by remainders; cubes; rank of my boxes.
# usage: python -I -B rdr20_cmp.py LONG-FOLDER
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
from fractions import Fraction as Fr
LONG = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
D, K, U, T, T0, poly = L.check(os.path.join(LONG, "boxfull-3-d3-boxi-3.json"))
R = json.load(open(os.path.join(LONG, "boxfull-3-d3-boxi-3.poly.json")))
print("keys of the author's record:", sorted(R.keys()))
tT = {(a, tuple(w)): v for a, w, v in R["T"]}; tT0 = {tuple(t): v for t, v in R["T0"]}
print("D = %d; K of %d digits, 216 divides it: %s; the same K as the author's record: %s; lists %d (4 for each of %d ways and classes)" % (D, len(str(K)), K % 216 == 0, K == R["K"], len(U), len(U) // 4))
for nm in ("rdr11-boxfull-2-corner-6.poly.json", "rdr11-boxfull-3-d3-cmom-18.poly.json"):
    Kx = json.load(open(os.path.join(HERE, nm)))["K"]; print("K against my record %s: the same: %s (that one has %d digits)" % (nm, str(K) == str(Kx), len(str(Kx))))
print("T: mine %d, the same keys: %s, differing: %d;  T0: mine %d, the same keys: %s, differing: %d" % (len(T), set(T) == set(tT), sum(1 for k in T if T[k] != tT.get(k)), len(T0), set(T0) == set(tT0), sum(1 for k in T0 if T0[k] != tT0.get(k))))
same = True
for k, v in poly.items():
    a = Fr(v, K); ks = "".join(map(str, k)); b = Fr(R["coef"][ks][0], R["coef"][ks][1]); same &= a == b
c = Fr(poly[()], K)
print("the eight coefficients the same as the record's, as exact fractions: %s; mine: %s and the constant %s = %.12f" % (same, [str(Fr(v, K)) for k, v in poly.items() if k != ()], c, float(c)))
print("the constant's denominator = 7 * 27 * 2^29: %s; 3.9933 < constant < 3.9934: %s; constant < 4: %s; 4 - constant = %.9f" % (c.denominator == 7 * 27 * 2 ** 29, Fr(39933, 10000) < c < Fr(39934, 10000), c < 4, float(4 - c)))
out = open(os.path.join(LONG, "check-d3-boxi-3.out")).read(); m = re.search(r"\n   1 +(\d+)/(\d+)  \(= ([0-9.]+)\)", out)
print("the check's print-out: constant %s/%s (= %s); the same fraction as mine: %s" % (m.group(1), m.group(2), m.group(3), Fr(int(m.group(1)), int(m.group(2))) == c))
fl = lambda q: q.numerator // q.denominator
print("whole numbers: floor(r/7 + constant) for r = 0..6: %s; less the rounding up of r/7 (0 for r = 0, else 1): %s" % ([fl(Fr(r, 7) + c) for r in range(7)], [fl(Fr(r, 7) + c) - (1 if r else 0) for r in range(7)]))
c13 = Fr(*[int(x) for x in json.load(open(os.path.join(HERE, "rdr11-boxfull-3-d3-cmom-18.poly.json")))["coefficients"][""].split("/")])
if c13 is not None:
    print("Theorem 13's constant (my record): %.9f; by remainders, floor(r/7 + c13) - ceil: %s; so Theorem 14 gains for remainders %s" % (float(c13), [fl(Fr(r, 7) + c13) - (1 if r else 0) for r in range(7)], [r for r in range(7) if fl(Fr(r, 7) + c13) > fl(Fr(r, 7) + c)]))
print("the constant lies between 27/7 = %.6f and 28/7 = 4: %s; constant - 27/7 = %.6f; for which remainders would a constant just below 27/7 lower the whole number: %s" % (27 / 7, Fr(27, 7) <= c < 4, float(c - Fr(27, 7)), [r for r in range(7) if fl(Fr(r, 7) + Fr(27, 7) - Fr(1, 10**9)) < fl(Fr(r, 7) + c)]))
print("   and a constant just below 26/7, 25/7, 24/7, 23/7, 22/7, 3: %s" % ([[r for r in range(7) if fl(Fr(r, 7) + Fr(q, 7) - Fr(1, 10**9)) < fl(Fr(r, 7) + c)] for q in (26, 25, 24, 23, 22, 21)]))
for N in (12, 13, 14, 15, 16, 17, 18, 19, 20, 25):
    q = Fr(N ** 3, 7) + c; print("   cube of side %d: cells %d, a seventh %.2f rounded up %d; Theorem 14: %d (remainder of the cells by seven: %d); Theorem 13: %s" % (N, N ** 3, N ** 3 / 7, -(-N ** 3 // 7), fl(q), N ** 3 % 7, fl(Fr(N ** 3, 7) + c13) if c13 is not None else "?"))
print("remainders of cubes by seven, sides 0..6: %s" % sorted(set(n ** 3 % 7 for n in range(7))))
for b in ((12, 13, 17), (10, 12, 13)):
    n = b[0] * b[1] * b[2]; print("   box %s: cells %d, remainder %d, a seventh %.3f; Theorem 14: %d; Theorem 13: %s; rounded up + 3: %d" % (b, n, n % 7, n / 7, fl(Fr(n, 7) + c), fl(Fr(n, 7) + c13) if c13 is not None else "?", -(-n // 7) + 3))
boxes = [(12,12,12),(12,13,15),(14,12,13),(12,12,17),(13,13,13),(15,12,12),(12,16,12),(13,12,19),(12,14,16),(17,13,12),(16,12,13),(14,14,14)]
M = [[Fr(v) for v in (a*b*h, a*b, a*h, b*h, a, b, h, 1)] for a, b, h in boxes]; rk = 0
for col in range(8):
    piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
    if piv is None: continue
    M[rk], M[piv] = M[piv], M[rk]
    for i in range(len(M)):
        if i != rk and M[i][col] != 0:
            f = M[i][col] / M[rk][col]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
    rk += 1
print("my %d boxes: the rank of their eight products of the sides: %d" % (len(boxes), rk))
