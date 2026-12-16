# Reader, fourteenth look: the bridge between the check's polynomial and the making programme's worth, in one case.
# My check's polynomial for the ninth addendum's second file (depth 1), at the cube of side 9 and for a layer of the
# beams of sides 8, 9, 10, against what the author's floor program prints for the same numbers at its start
# (rdr14_floor-mu0-300000.out, rdr14_floor-mu100-300000.out).
import json, os, re
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__))
J = json.load(open(os.path.join(here, "rdr11-boxfull-1.poly.json")))
P = {k: Fr(*[int(x) for x in v.split("/")]) for k, v in J["coefficients"].items()}
cube = sum(c * 9 ** len(k) for k, c in P.items()) - Fr(729, 7)
# a layer of the beam of M by M columns along the axis 2: the polynomial's growth for one more cell of N2, less M*M/7
beam = lambda M: P["012"] * M * M + P["02"] * M + P["12"] * M + P["2"] - Fr(M * M, 7)
exc = sum(beam(M) for M in (8, 9, 10))
print("my polynomial: the cube of side 9 over a seventh: %.6f; the three beams' excess a layer: %.4e; the cube and 700 times the excess: %.6f" % (float(cube), float(exc), float(cube + 700 * exc)))
for n in ("rdr14_floor-mu0-300000.out", "rdr14_floor-mu100-300000.out", "rdr14_floor-mu0-a.out", "rdr14_floor-mu0-450000.out"):
    t = open(os.path.join(here, n)).read()
    m = re.search(r"the start \(seed-1.pickle\): the cube's ceiling ([\d.]+) centres over a seventh, the beams' excess ([\d.e+-]+) centres a layer \(the programme's value ([\d.]+)\)", t)
    f = re.search(r"A FLOOR \(floating point\): the kept programme's value less a seventh of the cells: ([\d.]+) centres", t)
    c = re.search(r"columns that can become the largest inside the box: (\d+) of (\d+)", t)
    print("%s: the program's start: %s, %s, %s; columns kept %s of %s; the floor: %s; last line: %s" % (n, m.group(1), m.group(2), m.group(3), c.group(1), c.group(2), f.group(1) if f else "NONE", t.strip().split("\n")[-1][:60]))
print("the whole programme's value by the author's print-outs: 4.747295 without the beam column (test-j1-ipm-mu0.out), 150.666703 with it (test-j1-ipm.out)")
