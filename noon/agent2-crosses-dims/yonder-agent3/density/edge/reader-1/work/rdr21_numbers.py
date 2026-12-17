# Reader, twenty-first look: the author's numbers (mine-numbers/), read with an unpickler that lets in nothing but
# fractions.Fraction.  (1) the corner windows' numbers of the theorem's (d3-boxi-8) against those after step 14 of the
# road (d3-jmom-53) rounded to multiples of 2^-30; (2) the numbers of the 35 classes with a label I against the stage's box
# round that step's numbers, in the stage's whole numbers; (3) the common denominator of the sought numbers; (4) the
# theorem's numbers against the smaller form; (5) against the twelfth's numbers.
# usage: python -I -B rdr21_numbers.py MINE-NUMBERS-FOLDER SMALL.json
import sys, os, pickle, json, itertools, math
from fractions import Fraction
class Only(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) == ("fractions", "Fraction"): return Fraction
        raise pickle.UnpicklingError("the pickle asks for %s.%s, which is not let in" % (module, name))
def load(n):
    with open(os.path.join(sys.argv[1], n), "rb") as f: return Only(f).load()
P = {n: load(n + ".pickle") for n in ("d3-jmom-53", "d3-boxi-8", "d3-boxi-3")}
for n, p in P.items():
    N = p["numbers"]; ok = all(len(v) == 4 and all(len(l) == 930 for l in v) and all(type(x) is Fraction for l in v for x in l) for v in N.values())
    print("%s: keys %s; D = %s; classes %d; four lists of 930 fractions each: %s; says of itself: %s" % (n, sorted(p), p["D"], len(N), ok, str(p.get("after", ""))[:90]))
D = 3; I = D + 1
def canon(k):
    a_, w = k; return min((p.index(a_), tuple(w[p[i]] for i in range(3))) for p in itertools.permutations(range(3)))
allk = [(a_, w) for a_ in range(3) for w in itertools.product(range(I + 1), repeat=3)]; reps = sorted({canon(k) for k in allk})
nI = lambda k: sum(1 for l in k[1] if l == I)
T = P["d3-boxi-8"]["numbers"]
print("the theorem's classes are exactly the %d least of their kind by my rule: %s; with a label I: %d; corner classes: %d; the two others have the same classes: %s" % (len(reps), sorted(T) == reps, sum(1 for k in T if nI(k)), sum(1 for k in T if not nI(k)), all(sorted(P[n]["numbers"]) == sorted(T) for n in P)))
withI = [k for k in sorted(T) if nI(k) > 0]; corner = [k for k in sorted(T) if nI(k) == 0]
def versus(endn, seedn, RB, RHO):
    B = P[endn]["numbers"]; A = P[seedn]["numbers"]; RQ = 1 << RB
    n = bad = ties = moved = 0; far = Fraction(0)
    for k in corner:
        for j in range(4):
            for x, y in zip(A[k][j], B[k][j]):
                n += 1; r = Fraction(round(x * RQ), RQ); bad += (r != y); ties += ((2 * x * RQ).denominator == 1 and (x * RQ).denominator != 1); moved += (x != y); far = max(far, abs(x - y))
    print("    corner numbers of %s against %s rounded to multiples of 2^-%d: %d numbers, not equal: %d; halves that the rounding had to break: %d; numbers that the rounding moved: %d, the furthest by %.3e (half of 2^-%d is %.3e)" % (endn, seedn, RB, n, bad, ties, moved, float(far), RB, 0.5 / RQ))
    Lc = 1 << (RB - 3); SC = 216 * Lc; R = int(round(SC * RHO))
    n = out = wall = 0; far = Fraction(0); farc = Fraction(0)
    for k in withI:
        for j in range(4):
            for x, y in zip(A[k][j], B[k][j]):
                cen = int(round(Fraction(x) * SC)); d = y * SC - cen; n += 1; out += (abs(d) > R); wall += (abs(d) == R); far = max(far, abs(y - x)); farc = max(farc, abs(d))
    print("    numbers of the classes with a label I of %s: %d; the box: %d parts of %d (RHO = %g) on either side of %s's number rounded to such parts: outside it: %d; exactly at its wall: %d; the furthest from the middle: %s parts; the furthest from the step's own number: %.9f centres" % (endn, n, R, SC, RHO, seedn, out, wall, farc, float(far)))
print("(1), (2) the theorem's numbers against those after step 14 of the road:"); versus("d3-boxi-8", "d3-jmom-53", 30, 0.0006)
print("    and, as a test of the test, the TWELFTH's numbers against the same step's (which must fail):"); versus("d3-boxi-3", "d3-jmom-53", 30, 0.0006)
L = 1
for k in withI:
    for l in T[k]:
        for x in l: L = L * x.denominator // math.gcd(L, x.denominator)
SC = 216 << 27; L2 = 1
for k in withI:
    for l in T[k]:
        for x in l: y = x * SC; L2 = L2 * y.denominator // math.gcd(L2, y.denominator)
print("(3) the common denominator of the theorem's numbers of the classes with a label I: %d digits; of those numbers times %d (the stage's duals): %d digits" % (len(str(L)), SC, len(str(L2))))
S = json.load(open(sys.argv[2])); sm = {(c[0], tuple(c[1])): c[2] for c in S["classes"]}
same = sorted(sm) == sorted(T) and all(Fraction(sm[k][j][p]) == T[k][j][p] for k in T for j in range(4) for p in range(930))
print("(4) the smaller form of the theorem's file: D = %s, %d classes; its numbers are d3-boxi-8.pickle's, class by class and number by number: %s" % (S["D"], len(sm), same))
E = P["d3-boxi-3"]["numbers"]; dif = {k: sum(1 for j in range(4) for x, y in zip(E[k][j], T[k][j]) if x != y) for k in sorted(T)}
print("(5) the theorem's numbers against the twelfth's: classes with no number changed: %d of %d; numbers changed in all: %d of %d; the furthest move: %.6f" % (sum(1 for k in dif if dif[k] == 0), len(dif), sum(dif.values()), 3720 * len(dif), float(max(abs(x - y) for k in T for j in range(4) for x, y in zip(E[k][j], T[k][j])))))
