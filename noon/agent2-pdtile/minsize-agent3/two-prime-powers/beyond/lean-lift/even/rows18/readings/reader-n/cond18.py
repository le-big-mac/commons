# Reader's check: the conditions of the box on the twelve multisets and on the two lifts; the picture's scaled value;
# the tallies of the family test.
import json, glob, math, re, sys
from fractions import Fraction
import cnt18, twist18
cases = twist18.placements(sys.argv[1]) + twist18.OTHERS
def sizes(B, q):
    c = {}
    for b in B:
        c[b % q] = c.get(b % q, 0) + 1
    return tuple(sorted(c.values(), reverse=True))
ok = 0
for name, B in cases:
    fs = cnt18.first_split(B, 2835)
    s5, s7 = sizes(B, 5), sizes(B, 7)
    good = fs[0] == (6, 6, 6) and s5 == (4, 4, 4, 4, 2) and s7 == (4, 4, 2, 2, 2, 2, 2)
    ok += good
    print(f"{name:24s} first split {fs[0]} at level {fs[1]}; classes modulo 5 {s5}; modulo 7 {s7}; pairs {sum(1 for x in set(B) if B.count(x) == 2)}, single {sum(1 for x in set(B) if B.count(x) == 1)}")
print("with all three conditions:", ok, "of", len(cases))
print("ceiling_scaled:", float(Fraction(14401, 65536)) * math.sqrt(18), "; value", float(Fraction(14401, 65536)))
t = {}
n = 0
for f in ["fam18-0.out", "fam18-1.out"]:
    for l in open(f):
        mm = re.match(r"\d+ U=.*: count (\d+), least overlap (\d+), guess (\d+), overlap with one copy of k odd (\d+)(.*)", l)
        if mm:
            n += 1
            key = (int(mm.group(1)), int(mm.group(2)), int(mm.group(3)), int(mm.group(4)), "FAILS" in mm.group(5))
            t[key] = t.get(key, 0) + 1
print("family: multisets", n)
for k, v in sorted(t.items()):
    print("   count %d, least overlap %d, guess %d, one copy of k odd %d, guess fails %s: %d" % (k + (v,)))
