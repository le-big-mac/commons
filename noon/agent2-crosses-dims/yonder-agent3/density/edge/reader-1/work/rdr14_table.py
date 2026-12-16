# Reader, fourteenth look: the table of cubes of the tenth addendum by a reckoning of my own.  For every side the
# ceiling in whole numbers that each earlier text gives for the cube, the least of them and where it is from, and
# Theorem 12's.  Sources (read by me in the texts, the fractions copied from them or from records):
#   plain count (first addendum, section 1): N^3/7 + 2*3N^2/7
#   Theorem 6 (first):  N^3/7 + (4/21) 3N + 159, sides 6 or more;  Theorem 7 (second): N^3/7 + (4/175) 3N + 228, sides 8 or more
#   Theorem 8 (third):  N^3/7 + 268, sides 10 or more;   third and fourth for the cube of side 10 alone: 171, 159 (fifth addendum, section 1)
#   fifth addendum, Proposition 2: 148, 195, 252 for the sides 10, 11, 12
#   sixth addendum: its file of the fifth's kind for the cube of side 13: 319 (its section 7 and its table);
#                   Theorem 9 at the depths 1, 2, 3 (sides L or more by the remark after its Lemma 2; L = 6, 8, 10)
#   ninth addendum: Theorem 11 (my record of its file's constant); its second file boxfull-1 (my record; sides 8 or more);
#                   its other files boxfull-2-d1, boxfull-2-c1, box-2 (the author's records; sides 10 or more), box-1 (the print-out's figures; sides 8 or more)
#                   closing paragraph: a file of depth 1 for the cube of side 10 alone, 148.106 by the making program's own count (seen by nobody)
#   Theorem 12: my record of the new file's constant.
# usage: python -I -B rdr14_table.py ELEVENTH-LONG-FOLDER
import sys, os, json
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__)); E = sys.argv[1]
def mine(name):
    J = json.load(open(os.path.join(here, name)))
    return {k: Fr(*[int(x) for x in v.split("/")]) for k, v in J["coefficients"].items()}
def theirs(path):
    J = json.load(open(path)); return {k: Fr(v[0], v[1]) for k, v in J["coef"].items()}
def cube(poly, N):
    return sum(c * N ** len(k) for k, c in poly.items())
P11 = mine("rdr11-boxfull-2-corner.poly.json"); P1 = mine("rdr11-boxfull-1.poly.json"); P12 = mine("rdr11-boxfull-2-corner-6.poly.json")
Pd1 = theirs(os.path.join(E, "boxfull-2-d1.poly.json")); Pc1 = theirs(os.path.join(E, "boxfull-2-c1.poly.json")); Pb2 = theirs(os.path.join(E, "box-2.poly.json"))
T9 = {1: (6, [Fr(1089523, 3937500), Fr(78245837, 283500000), Fr(78266383, 283500000)], Fr(13998491, 1968750)),
      2: (8, [Fr(3672341, 20250000), Fr(25797551, 141750000), Fr(7341899, 40500000)], Fr(113408639, 14175000)),
      3: (10, [Fr(31552404749, 283500000000), Fr(493006679, 4429687500), Fr(31552165619, 283500000000)], Fr(463400689307, 70875000000))}
SINGLE = {10: [("the fifth addendum's file for this cube", 148), ("the third addendum (second figure) for this cube", 171), ("the fourth addendum for this cube", 159), ("the ninth's closing paragraph: a file of depth 1 for this cube alone (seen by nobody)", 148)],
          11: [("the fifth addendum's file for this cube", 195)], 12: [("the fifth addendum's file for this cube", 252)],
          13: [("the SIXTH addendum's file for this cube (its section 7)", 319)]}
def sources(N):
    v = Fr(N ** 3, 7); out = []
    out.append(("the plain count (first addendum)", v + Fr(6 * N * N, 7)))
    if N >= 6: out.append(("Theorem 6 (first addendum)", v + Fr(4, 21) * 3 * N + 159))
    if N >= 8: out.append(("Theorem 7 (second addendum)", v + Fr(4, 175) * 3 * N + 228))
    if N >= 10: out.append(("Theorem 8 (third addendum)", v + 268))
    for D, (L, a, b) in T9.items():
        if N >= L: out.append(("Theorem 9 at depth %d (sixth addendum)%s" % (D, " [at the side L, by the remark after Lemma 2]" if N == L else ""), v + sum(a) * (N - L) + b))
    if N >= 10:
        out.append(("the ninth addendum's Theorem 11", cube(P11, N)))
        out.append(("the ninth addendum's file boxfull-2-d1", cube(Pd1, N)))
        out.append(("the ninth addendum's file boxfull-2-c1", cube(Pc1, N)))
        out.append(("the ninth addendum's file box-2", cube(Pb2, N)))
    if N >= 8:
        out.append(("the ninth addendum's second file (boxfull-1)", cube(P1, N)))
        out.append(("the ninth addendum's file box-1", v + Fr(68284738, 10 ** 9) * 3 * N + Fr(2789880291644, 10 ** 9)))
    out = [(n, x.numerator // x.denominator) for n, x in out] + SINGLE.get(N, [])
    return out
def best_shift(N):
    cnt = [0] * 7
    for x in range(N):
        for y in range(N):
            for z in range(N): cnt[(x + 2 * y + 3 * z) % 7] += 1
    return max(cnt)
c12 = P12[""]; c11 = P11[""]
print("Theorem 12's constant %.9f; Theorem 11's %.9f; boxfull-1: %.9f a cell of each side and %.9f" % (float(c12), float(c11), float(P1["0"]), float(P1[""])))
# the table as the text has it: side, a seventh, best shift, least earlier, Theorem 12
TEXT = {10: (142.86, 143, 148, 148), 11: (190.14, 191, 195, 196), 12: (246.86, 247, 252, 252), 13: (313.86, 314, 320, 319), 14: (392.00, 392, 399, 397),
        15: (482.14, 483, 490, 488), 16: (585.14, 586, 593, 591), 17: (701.86, 702, 710, 707), 18: (833.14, 834, 841, 839), 19: (979.86, 980, 988, 985),
        20: (1142.86, 1143, 1151, 1148), 25: (2232.14, 2233, 2240, 2238), 30: (3857.14, 3858, 3865, 3863), 40: (9142.86, 9143, 9151, 9148), 50: (17857.14, 17858, 17865, 17863)}
wrong = 0
for N in sorted(TEXT):
    src = sources(N); least = min(v for n, v in src); who = [n for n, v in src if v == least]
    x12 = cube(P12, N); t12 = x12.numerator // x12.denominator
    sev = "%.2f" % (N ** 3 / 7); bs = best_shift(N)
    row = TEXT[N]
    ok = ("%.2f" % row[0] == sev, row[1] == bs, row[2] == least, row[3] == t12)
    if not all(ok): wrong += 1
    print("side %2d: a seventh %s (%s); best shift %d (%s); least earlier ceiling %d (text %d: %s) by: %s; Theorem 12: %d (text %d: %s); earlier less Theorem 12: %d" % (
        N, sev, "ok" if ok[0] else "TEXT " + str(row[0]), bs, "ok" if ok[1] else "TEXT %d" % row[1], least, row[2], "ok" if ok[2] else "WRONG", "; ".join(who), t12, row[3], "ok" if ok[3] else "WRONG", least - t12))
    print("          every source: " + "; ".join("%s %d" % (n.split(" [")[0], v) for n, v in sorted(src, key=lambda t: t[1])[:7]))
print("rows of the table with an entry that is not mine: %d" % wrong)
# every side from 10 to 60: the difference
print("all sides 10 to 60: (side: least earlier - Theorem 12) " + " ".join("%d:%d" % (N, min(v for n, v in sources(N)) - cube(P12, N).numerator // cube(P12, N).denominator) for N in range(10, 61)))
d = {}
for N in range(14, 2000):
    k = min(v for n, v in sources(N)) - cube(P12, N).numerator // cube(P12, N).denominator; d[k] = d.get(k, 0) + 1
print("sides 14 to 1,999: the difference and how many sides have it:", d)
# Theorem 9 at depth 3 against the others: where it is among the least
print("sides at which Theorem 9 at depth 3 is among the least earlier: %s" % [N for N in range(10, 61) if any(n.startswith("Theorem 9 at depth 3") and v == min(x for _, x in sources(N)) for n, v in sources(N))])
print("sides at which the ninth's second file is among the least earlier: %s" % [N for N in range(10, 61) if any("boxfull-1" in n and v == min(x for _, x in sources(N)) for n, v in sources(N))])
print("sides at which Theorem 11 is among the least earlier: %s ..." % [N for N in range(10, 61) if any("Theorem 11" in n and v == min(x for _, x in sources(N)) for n, v in sources(N))][:12])
