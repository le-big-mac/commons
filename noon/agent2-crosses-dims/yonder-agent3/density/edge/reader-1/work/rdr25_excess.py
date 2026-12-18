# Reader, twenty-fifth look: by how much the numbers that lie further from the start than the box's size lie beyond it
# (the steps round their numbers to multiples of 2^-40), and how many lie at the wall to within that rounding.
import sys, os, pickle
from fractions import Fraction
class Only(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) == ("fractions", "Fraction"): return Fraction
        raise pickle.UnpicklingError("the pickle asks for %s.%s, which is not let in" % (module, name))
def load(n):
    with open(os.path.join(sys.argv[1], n + ".pickle"), "rb") as f: return Only(f).load()["numbers"]
L4 = load("lift4-from-boxl-1"); half = Fraction(1, 2 ** 41)
for nm, rho in (("d4-cbox-1", Fraction(12, 10000) * Fraction(85, 100) ** 4), ("d4-box-1", Fraction(6, 10000) * Fraction(85, 100) ** 2)):
    S = load(nm); worst = Fraction(-1); n = over = near = 0
    for k in sorted(S):
        for la, lb in zip(L4[k], S[k]):
            for x, y in zip(la, lb):
                d = abs(y - x) - rho; n += 1; over += (d > 0); near += (abs(d) <= half); worst = max(worst, d)
    print("%s: numbers %d; beyond the box's size %s (= %.12f): %d, the furthest by %.3e (half of 2^-40 is %.3e): within the rounding: %s; at the wall to within the rounding: %d" % (nm, n, rho, float(rho), over, float(worst), float(half), worst <= half, near))
