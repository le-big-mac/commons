# Reader, thirteenth look: small files that are a little wrong, for the expander.
# usage: python -I -B rdr13_spoil_small.py SMALL.json OUTDIR
import sys, os, json, copy
from fractions import Fraction as Fr
J = json.load(open(sys.argv[1])); out = sys.argv[2]; D = J["D"]; I = D + 1
def put(name, X): json.dump(X, open(os.path.join(out, "small-" + name + ".json"), "w"))
def first(pred): return [n for n, c in enumerate(J["classes"]) if pred(c[1])][0]
corner = first(lambda lab: I not in lab); inner = first(lambda lab: lab.count(I) == 1)
def bump(s): f = Fr(s) + Fr(1, 100); return "%d/%d" % (f.numerator, f.denominator)
X = copy.deepcopy(J); X["classes"][corner][2][1][77] = bump(X["classes"][corner][2][1][77]); put("a-one-number-of-a-corner-class-changed", X)
X = copy.deepcopy(J); X["classes"][inner][2][0][123] = bump(X["classes"][inner][2][0][123]); put("b-one-number-of-a-class-with-an-I-changed", X)
X = copy.deepcopy(J); del X["classes"][corner]; put("c-a-class-left-out", X)
X = copy.deepcopy(J); X["classes"].append(copy.deepcopy(X["classes"][corner])); X["classes"][-1][2][2][5] = bump(X["classes"][-1][2][2][5]); put("d-a-class-twice-the-second-with-one-number-changed", X)
X = copy.deepcopy(J); c = copy.deepcopy(X["classes"][corner]); lab = c[1]; c[1] = [lab[1], lab[0], lab[2]] if lab[0] != lab[1] else [lab[0], lab[2], lab[1]]; c[0] = (c[0] + 1) % 3; X["classes"].append(c); put("e-one-more-class-that-is-not-the-least-of-its-kind", X)
X = copy.deepcopy(J); X["classes"][corner][2][3] = X["classes"][corner][2][3][:-1]; put("f-a-list-with-929-numbers", X)
X = copy.deepcopy(J); X["classes"][corner][2][1][77] = "1/3"; put("g-one-number-set-to-a-third", X)
print("written 7 files; the corner class changed is %s, the class with an I %s" % (J["classes"][corner][:2], J["classes"][inner][:2]))
