# Reader, twentieth look: the author's numbers (mine-numbers/), read with an unpickler that lets in nothing but
# fractions.Fraction.  (1) the theorem's numbers against the eleventh's, class by class; (2) the corner windows' numbers
# of the theorem's against the eighth step's rounded to multiples of 2^-RB; (3) the numbers of the classes with a label I
# against the box round the eighth step's numbers, in the stage's whole numbers; (4) the same for the second try
# (seventh step, 2^-20); (5) the theorem's numbers against the smaller form.
# usage: python -I -B rdr20_numbers.py MINE-NUMBERS-FOLDER SMALL.json
import sys, os, pickle, json, itertools
from fractions import Fraction
class Only(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) == ("fractions", "Fraction"): return Fraction
        raise pickle.UnpicklingError("the pickle asks for %s.%s, which is not let in" % (module, name))
def load(n):
    with open(os.path.join(sys.argv[1], n), "rb") as f: return Only(f).load()
P = {n: load(n + ".pickle") for n in ("d3-cmom-18", "d3-jmom-46", "d3-jmom-47", "d3-boxh-2", "d3-boxi-3")}
for n, p in P.items():
    N = p["numbers"]; ok = all(len(v) == 4 and all(len(l) == 930 for l in v) and all(type(x) is Fraction for l in v for x in l) for v in N.values())
    print("%s: keys %s; D = %s; classes %d; four lists of 930 fractions each: %s" % (n, sorted(p), p["D"], len(N), ok))
D = 3; I = D + 1
def canon(k):
    a_, w = k; return min((p.index(a_), tuple(w[p[i]] for i in range(3))) for p in itertools.permutations(range(3)))
allk = [(a_, w) for a_ in range(3) for w in itertools.product(range(I + 1), repeat=3)]; reps = sorted({canon(k) for k in allk})
nI = lambda k: sum(1 for l in k[1] if l == I)
T = P["d3-boxi-3"]["numbers"]; E = P["d3-cmom-18"]["numbers"]
print("the theorem's classes are exactly the %d least of their kind by my rule: %s; with a label I: %d; corner classes: %d" % (len(reps), sorted(T) == reps, sum(1 for k in T if nI(k)), sum(1 for k in T if not nI(k))))
for n in ("d3-jmom-46", "d3-jmom-47", "d3-boxh-2"): print("   %s has the same classes: %s" % (n, sorted(P[n]["numbers"]) == sorted(T)))
print("   the eleventh's (d3-cmom-18) has every one of them: %s (it has %d)" % (all(k in E for k in T), len(E)))
withI = [k for k in sorted(T) if nI(k) > 0]; corner = [k for k in sorted(T) if nI(k) == 0]
# (1)
dif = {k: sum(1 for j in range(4) for x, y in zip(E[k][j], T[k][j]) if x != y) for k in sorted(T)}
print("(1) the theorem's numbers against the eleventh's: classes with no number changed: %d of %d; the least count of changed numbers in a class: %d of 3720 (class %s); changed in all: %d of %d; among the classes with a label I the least: %d; among the corner classes the least: %d" % (sum(1 for k in dif if dif[k] == 0), len(dif), min(dif.values()), min(dif, key=dif.get), sum(dif.values()), 3720 * len(dif), min(dif[k] for k in withI), min(dif[k] for k in corner)))
def versus(endn, seedn, RB, RHO):
    B = P[endn]["numbers"]; A = P[seedn]["numbers"]; RQ = 1 << RB
    # (2) corner numbers: the seed's rounded to multiples of 2^-RB (round half to even, as Python's round of a Fraction)
    n = bad = ties = moved = 0; far = Fraction(0)
    for k in corner:
        for j in range(4):
            for x, y in zip(A[k][j], B[k][j]):
                n += 1; r = Fraction(round(x * RQ), RQ); bad += (r != y); ties += ((2 * x * RQ).denominator == 1 and (x * RQ).denominator != 1); moved += (x != y); far = max(far, abs(x - y))
    print("    corner numbers of %s against %s rounded to multiples of 2^-%d: %d numbers, not equal: %d; halves that the rounding had to break: %d; numbers that the rounding moved: %d, the furthest by %.3e (half of 2^-%d is %.3e)" % (endn, seedn, RB, n, bad, ties, moved, float(far), RB, 0.5 / RQ))
    # the stage's whole numbers: the costs' common denominator Lc is 2^(RB-3) (216 = 8 * 27 over 2^RB), SC = 216 Lc
    Lc = 1 << (RB - 3); SC = 216 * Lc; R = int(round(SC * RHO))
    n = out = wall = notwhole = 0; far = Fraction(0); rows = set(); wallrows = set(); farc = Fraction(0)
    for k in withI:
        for j in range(4):
            for p, (x, y) in enumerate(zip(A[k][j], B[k][j])):
                cen = int(round(Fraction(x) * SC)); d = y * SC - cen; n += 1; out += (abs(d) > R); wall += (abs(d) == R); far = max(far, abs(y - x)); farc = max(farc, abs(d))
    print("    numbers of the classes with a label I of %s: %d; the box: %d parts of %d (= %.12f centres; RHO = %g) on either side of %s's number rounded to such parts: outside it: %d; exactly at its wall: %d; the furthest from the middle: %s parts; the furthest from the step's own number: %.9f centres" % (endn, n, R, SC, R / SC, RHO, seedn, out, wall, farc, float(far)))
    return SC, R
print("(2), (3) the theorem's numbers against the eighth step's:"); versus("d3-boxi-3", "d3-jmom-47", 30, 0.0006)
print("    and against the SEVENTH step's (which must fail):"); versus("d3-boxi-3", "d3-jmom-46", 30, 0.0006)
print("(4) the second try's numbers against the seventh step's:"); versus("d3-boxh-2", "d3-jmom-46", 20, 0.0006)
# how far the joint steps' corner numbers are from multiples of 2^-40 (extrap_b rounds the box's middle to 2^-40)
for n in ("d3-jmom-46", "d3-jmom-47"):
    A = P[n]["numbers"]; dens = {}
    for k in sorted(A):
        for l in A[k]:
            for x in l: b = x.denominator.bit_length() - 1 if x.denominator & (x.denominator - 1) == 0 else -1; dens[b] = dens.get(b, 0) + 1
    print("   %s: the numbers' denominators: powers of two up to 2^%d: %d numbers; other denominators: %d" % (n, max(dens), sum(v for b, v in dens.items() if b >= 0), dens.get(-1, 0)))
# (5)
S = json.load(open(sys.argv[2])); sm = {(c[0], tuple(c[1])): c[2] for c in S["classes"]}
same = sorted(sm) == sorted(T) and all(Fraction(sm[k][j][p]) == T[k][j][p] for k in T for j in range(4) for p in range(930))
print("(5) the smaller form of the theorem's file: D = %s, %d classes; its numbers are d3-boxi-3.pickle's, class by class and number by number: %s" % (S["D"], len(sm), same))
L = 1
for k in withI:
    for l in T[k]:
        for x in l: L = L * x.denominator // __import__("math").gcd(L, x.denominator)
print("the common denominator of the theorem's numbers of the classes with a label I: %d digits" % len(str(L)))
