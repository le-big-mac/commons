# Reader, seventeenth look: my own check of the file of depth 3 against the author's record of it (every T, every T0,
# the eight coefficients as exact fractions); the author's record of the lifted file against my record of the tenth's
# file; and the figure of the clause.
# usage: python -I -B rdr17_cmp.py D3-FOLDER
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
from fractions import Fraction as Fr
D3 = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
D, K, U, T, T0, poly = L.check(os.path.join(D3, "boxfull-3-d3-cmom-12.json"))
R = json.load(open(os.path.join(D3, "boxfull-3-d3-cmom-12.poly.json")))
tT = {(a, tuple(w)): v for a, w, v in R["T"]}; tT0 = {tuple(t): v for t, v in R["T0"]}
print("the file: D = %d; K of %d digits, the same K as their record: %s; lists %d" % (D, len(str(K)), K == R["K"], len(U)))
print("T: mine %d, the same keys: %s, differing values: %d;  T0: mine %d, the same keys: %s, differing values: %d" % (len(T), set(T) == set(tT), sum(1 for k in T if T[k] != tT.get(k)), len(T0), set(T0) == set(tT0), sum(1 for k in T0 if T0[k] != tT0.get(k))))
same = True
for k, v in poly.items():
    a = Fr(v, K); ks = "".join(map(str, k)); b = Fr(R["coef"][ks][0], R["coef"][ks][1]); same &= a == b
    print("   N%-4s mine %s theirs %s the same: %s" % (ks or "-", a if a.denominator < 100 else "%.12f" % float(a), b if b.denominator < 100 else "%.12f" % float(b), a == b))
c = Fr(poly[()], K); print("all eight the same as exact fractions: %s; the constant %.12f; rounded up to four places: 5.1741 > constant: %s, 5.1740 < constant: %s; below the tenth's 5.918720439: %s; below the floor's 5.876: %s; below 37/7 = %.6f: %s; below 36/7 = %.6f: %s" % (
    same, float(c), Fr(51741, 10000) > c, Fr(51740, 10000) < c, c < Fr(5918720439, 10**9), c < Fr(5876, 1000), 37 / 7, c < Fr(37, 7), 36 / 7, c < Fr(36, 7)))
print("in whole numbers for a box with sides of 12 or more: floor(r/7 + constant) for the remainders r = 0..6 of the product of the sides: %s (the tenth's: [5, 6, 6, 6, 6, 6, 6])" % [(Fr(r, 7) + c).numerator // (Fr(r, 7) + c).denominator for r in range(7)])
# how the file of depth 3 stands to the tenth's file: which lists are the tenth's own (lifted) and which are new
J2 = json.load(open(os.path.join(here, "rdr11-boxfull-2-corner-6.poly.json"))); LF = json.load(open(os.path.join(D3, "boxfull-3-lift3-from-6.poly.json")))
ok = all(Fr(*[int(x) for x in J2["coefficients"][k].split("/")]) == Fr(LF["coef"][k][0], LF["coef"][k][1]) for k in J2["coefficients"])
print("the author's record of the lifted file (depth %d) has the eight coefficients of MY record of the tenth's file (depth %d): %s; the lifted file's K is the tenth's: %s" % (LF["D"], J2["D"], ok, str(LF["K"]) == J2["K"]))
I = D + 1
moved = sorted({(a, w) for (a, w, j) in U if I not in w}); print("classes without a label I (corner windows) in the file: %d of %d ways and classes" % (len(moved), len({(a, w) for (a, w, j) in U})))
