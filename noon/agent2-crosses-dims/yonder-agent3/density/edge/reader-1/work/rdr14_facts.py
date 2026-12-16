# Reader, fourteenth look: small reckonings for the report.
import json, os, sys, itertools
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__))
J = json.load(open(os.path.join(here, "rdr11-boxfull-2-corner-6.poly.json")))
c = Fr(*[int(x) for x in J["coefficients"][""].split("/")])
# 1. the thirteen boxes of my test: are the eight products of the sides independent?
boxes = [(10,10,10),(10,11,13),(13,10,11),(12,14,11),(10,10,24),(11,23,10),(16,12,13),(11,11,11),(10,14,10),(15,10,12),(12,10,10),(10,12,16),(14,14,14)]
rows = [[Fr(v) for v in (a*b*h, a*b, a*h, b*h, a, b, h, 1)] for a, b, h in boxes]
def rank(M):
    M = [r[:] for r in M]; rk = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col] / M[rk][col]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
print("1. boxes %d; rank of their eight products of sides: %d" % (len(boxes), rank(rows)))
# 2. Theorem 12 in whole numbers: floor(mnh/7 + c) by the residue r of mnh modulo 7
print("2. the constant = %.12f; floor(r/7 + constant) for r = 0..6: %s  (so: a seventh rounded UP, and 5)" % (float(c), [(Fr(r, 7) + c).numerator // (Fr(r, 7) + c).denominator for r in range(7)]))
ok = all((Fr(m*n*h, 7) + c).numerator // (Fr(m*n*h, 7) + c).denominator == -((-m*n*h) // 7) + 5 for m in range(10, 41) for n in range(m, 41) for h in range(n, 41))
print("   every box with 10 <= m <= n <= h <= 40: the whole number is ceil(mnh/7) + 5: %s" % ok)
print("   the constants that give these same whole numbers for every box: from 41/7 = %.9f (r = 1) up to 6 (r = 0), 6 itself not; Theorem 11's 8.3112 gives ceil + %s" % (float(Fr(41, 7)), sorted({(Fr(r, 7) + Fr(83112, 10000)).numerator // (Fr(r, 7) + Fr(83112, 10000)).denominator - (1 if r else 0) for r in range(7)})))
# 3. every constant between 5.876 and 5.9188: the same whole number for every cube of side 10 to 999, and for every residue
lo, hi = Fr(5876, 1000), Fr(59188, 10000)
fl = lambda q: q.numerator // q.denominator
print("3. cubes of side 10 to 999: differing whole numbers between the constants 5.876 and 5.9188: %d; residues of N^3 modulo 7 that occur: %s; for all seven residues of mnh: differing: %d" % (
    sum(1 for N in range(10, 1000) if fl(Fr(N**3, 7) + lo) != fl(Fr(N**3, 7) + hi)), sorted({N**3 % 7 for N in range(10, 1000)}), sum(1 for r in range(7) if fl(Fr(r, 7) + lo) != fl(Fr(r, 7) + hi))))
print("   the cube of side 11: 1331 = 7 * 190 + %d; 195 needs a constant below 196 - 1331/7 = %s = %.9f" % (1331 % 7, 196 - Fr(1331, 7), float(196 - Fr(1331, 7))))
# 4. sizes
print("4. 72,920,655 bytes = %.1f MB; 1,259,964 = %.2f MB; 4,481,884 = %.1f MB" % (72920655 / 1e6, 1259964 / 1e6, 4481884 / 1e6))
# 5. the floor from the solver's objective
print("5. (54590.3904 - 373248/7) / 216 = %.6f; the dual objective's: %.6f" % ((54590.3904 - 373248 / 7) / 216, (54590.3907 - 373248 / 7) / 216))
# 6. how far the rounding of the kept corner numbers to multiples of 2^-20 can move the cube's ceiling (side 12, depth 2)
D = 2; M = 12
corner_w = sum(1 for a in range(3) for p in itertools.product(*[range(M - (3 if i == a else 4) + 1) for i in range(3)]) if all(p[i] <= D or M - (3 if i == a else 4) - p[i] <= D for i in range(3)))
print("6. corner windows in the cube of side 12: %d; each largest value moves by at most 4 * 2^-21 = %.2e: together %.5f centres (the blocks' rests come on top)" % (corner_w, 4 * 2**-21, corner_w * 4 * 2**-21))
