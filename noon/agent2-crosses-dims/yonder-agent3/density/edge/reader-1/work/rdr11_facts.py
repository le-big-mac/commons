# Reader, eleventh look: what the file of depth 1 with corner numbers (boxfull-1.json, the form that trades) gives for
# small boxes, beside Theorem 11; figures of sections 4 and 7.
# usage: python -I -B rdr11_facts.py RDR11-BOXFULL-1.poly.json RDR11-BOXFULL-2-CORNER.poly.json
import sys, json
from fractions import Fraction as Fr
def load(p):
    P = json.load(open(p)); return {tuple(int(ch) for ch in k): Fr(v) for k, v in P["coefficients"].items()}
p1 = load(sys.argv[1]); p2 = load(sys.argv[2])
fl = lambda q: q.numerator // q.denominator
cut = lambda q, k: "%d.%0*d" % (fl(q), k, (q.numerator * 10 ** k // q.denominator) % 10 ** k)
def val(p, box):
    t = Fr(0)
    for k, v in p.items():
        for i in k: v = v * box[i]
        t += v
    return t
print("the file of depth 1 with corner numbers: the coefficient of each side %s, %s, %s (the three the same: %s); the constant %s; the faces' coefficients 0: %s; the volume's 1/7: %s" % (
    cut(p1[(0,)], 9), cut(p1[(1,)], 9), cut(p1[(2,)], 9), p1[(0,)] == p1[(1,)] == p1[(2,)], cut(p1[()], 9), all(p1[k] == 0 for k in p1 if len(k) == 2), p1[(0, 1, 2)] == Fr(1, 7)))
up = lambda q, k: cut(Fr(-((-q * 10 ** k).numerator // (q * 10 ** k).denominator), 10 ** k), k)
print("    rounded up: %s for each cell of a side's length and %s" % (up(p1[(0,)], 4), up(p1[()], 4)))
known = {8: "77 (the most there is)", 9: "107 (sixth addendum, long windows, a file for that cube)", 10: "148 (fifth addendum)", 11: "195 (fifth)", 12: "252 (fifth)", 13: "319 (sixth)"}
for m in range(8, 21):
    a = fl(val(p1, (m, m, m))); b = fl(val(p2, (m, m, m))) if m >= 10 else None
    print("  cube of side %2d: depth 1 with corners: %d (%s); Theorem 11: %s; a file for that cube alone: %s" % (m, a, cut(val(p1, (m, m, m)), 4), b if b is not None else "-", known.get(m, "-")))
s = [m for m in range(10, 200) if fl(val(p1, (m, m, m))) < fl(val(p2, (m, m, m)))]; e = [m for m in range(10, 200) if fl(val(p1, (m, m, m))) == fl(val(p2, (m, m, m)))]
print("cubes of side 10 to 199: the file of depth 1 gives the smaller whole number at the sides %s, the same at %s" % (s, e))
lim = (p2[()] - p1[()]) / p1[(0,)]
print("as fractions the file of depth 1 is the lower one when the three sides add up to less than %s" % cut(lim, 3))
for box in ((8, 8, 8), (8, 9, 11), (9, 9, 9), (8, 8, 20), (9, 10, 12)):
    print("  box %s: at most %d (%s); a seventh of the cells %.2f" % ("x".join(map(str, box)), fl(val(p1, box)), cut(val(p1, box), 4), box[0] * box[1] * box[2] / 7))
print("the cube of side 9: 107.8144 - 729/7 = %.4f" % (107.8144 - 729 / 7))
