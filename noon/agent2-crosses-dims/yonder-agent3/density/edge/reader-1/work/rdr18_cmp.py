# Reader, eighteenth look: my check of the theorem's file of depth 3 against the author's record (every T, every T0,
# the eight coefficients as exact fractions) and against the check's print-out; the whole numbers by remainders;
# the rank of my twelve boxes.
# usage: python -I -B rdr18_cmp.py LONG-FOLDER
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
from fractions import Fraction as Fr
LONG = sys.argv[1]
D, K, U, T, T0, poly = L.check(os.path.join(LONG, "boxfull-3-d3-cmom-18.json"))
R = json.load(open(os.path.join(LONG, "boxfull-3-d3-cmom-18.poly.json")))
tT = {(a, tuple(w)): v for a, w, v in R["T"]}; tT0 = {tuple(t): v for t, v in R["T0"]}
print("D = %d; K of %d digits, 216 divides it: %s; the same K as the author's record: %s; lists %d (4 for each of %d ways and classes)" % (D, len(str(K)), K % 216 == 0, K == R["K"], len(U), len(U) // 4))
K10 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr11-boxfull-2-corner-6.poly.json")))["K"]; print("K is the K of the tenth addendum's file (my record of it): %s" % (str(K) == K10))
print("T: mine %d, the same keys: %s, differing: %d;  T0: mine %d, the same keys: %s, differing: %d" % (len(T), set(T) == set(tT), sum(1 for k in T if T[k] != tT.get(k)), len(T0), set(T0) == set(tT0), sum(1 for k in T0 if T0[k] != tT0.get(k))))
same = True
for k, v in poly.items():
    a = Fr(v, K); ks = "".join(map(str, k)); b = Fr(R["coef"][ks][0], R["coef"][ks][1]); same &= a == b
c = Fr(poly[()], K)
print("the eight coefficients the same as the record's, as exact fractions: %s; mine: %s and the constant %d digits over %d digits = %.12f" % (same, [str(Fr(v, K)) for k, v in poly.items() if k != ()], len(str(c.numerator)), len(str(c.denominator)), float(c)))
out = open(os.path.join(LONG, "check-d3-cmom-18.out")).read(); m = re.search(r"1 +\(a fraction of (\d+) digits\)  \(= ([0-9.]+)\)", out)
print("the check's print-out: constant %s, 'a fraction of %s digits' (mine: %d and %d digits, with the stroke %d characters); 5.9188-like rounding: 4.7071 > constant: %s; 4.7070 < constant: %s" % (m.group(2), m.group(1), len(str(c.numerator)), len(str(c.denominator)), len(str(c.numerator)) + 1 + len(str(c.denominator)), Fr(47071, 10000) > c, Fr(47070, 10000) < c))
fl = lambda q: q.numerator // q.denominator
print("whole numbers: floor(r/7 + constant) for r = 0..6: %s; less the rounding up of r/7 (0 for r = 0, else 1): %s" % ([fl(Fr(r, 7) + c) for r in range(7)], [fl(Fr(r, 7) + c) - (1 if r else 0) for r in range(7)]))
print("the constant lies between 32/7 = %.6f and 33/7 = %.6f: %s; 33/7 - constant = %.6f; constant - 32/7 = %.6f" % (32 / 7, 33 / 7, Fr(32, 7) <= c < Fr(33, 7), float(Fr(33, 7) - c), float(c - Fr(32, 7))))
for N in (12, 13, 14, 15, 16, 17, 18, 19, 20, 25):
    q = Fr(N ** 3, 7) + c; print("   cube of side %d: a seventh %.2f; Theorem 13: %d (remainder of the cells by seven: %d)" % (N, N ** 3 / 7, fl(q), N ** 3 % 7))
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
