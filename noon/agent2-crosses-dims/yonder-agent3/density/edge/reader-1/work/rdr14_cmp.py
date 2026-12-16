# Reader, fourteenth look: my check's coefficients for the theorem's file against the author's .poly.json (exact
# fractions, and every T and T0 if the author's record holds them), and against my records of the spoiled copies.
import json, sys, os
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__))
mine = json.load(open(os.path.join(here, "rdr11-boxfull-2-corner-6.poly.json")))
theirs = json.load(open(sys.argv[1]))
print("their record's keys:", sorted(theirs))
assert int(mine["K"]) == theirs["K"]; print("K the same:", True, "; digits:", len(mine["K"]), "; 216 divides it:", theirs["K"] % 216 == 0)
same = True
for k, v in mine["coefficients"].items():
    n, d = v.split("/"); a = Fr(int(n), int(d)); b = Fr(theirs["coef"][k][0], theirs["coef"][k][1])
    print("  coefficient of N%s: mine %s theirs %s the same: %s" % (k or " (none: the constant)", a if a.denominator < 100 else "%.12f" % float(a), b if b.denominator < 100 else "%.12f" % float(b), a == b))
    same &= a == b
print("all eight the same as exact fractions:", same)
c = Fr(*[int(x) for x in mine["coefficients"][""].split("/")])
print("the constant: %d digits over %d digits; in lowest terms as the author's: %s" % (len(str(c.numerator)), len(str(c.denominator)), [c.numerator, c.denominator] == theirs["coef"][""]))
q = c.numerator * 10 ** 15 // c.denominator
print("the constant cut off after 15 places: %d.%015d;  5.9188 - constant = %.12f (> 0: %s)" % (q // 10 ** 15, q % 10 ** 15, float(Fr(59188, 10000) - c), Fr(59188, 10000) > c))
print("5.9187 < constant: %s" % (Fr(59187, 10000) < c))
for name in sys.argv[2:]:
    J = json.load(open(os.path.join(here, name)))
    diff = [k for k in mine["coefficients"] if J["coefficients"][k] != mine["coefficients"][k]]
    print("%s: coefficients other than the theorem's file's: %s" % (name, diff or "NONE"))
    for k in diff:
        n, d = J["coefficients"][k].split("/"); n0, d0 = mine["coefficients"][k].split("/")
        print("      N%s: %.15f against %.15f" % (k, float(Fr(int(n), int(d))), float(Fr(int(n0), int(d0)))))
