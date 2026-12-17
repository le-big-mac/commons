# Reader, twentieth look: how far the numbers moved from the seventh step's point to the eighth's (a step with the box laid ahead),
# against the box's size 0.0006; and from the eighth step's to the theorem's (the stage's box).  Restricted unpickler.
import sys, os, pickle
from fractions import Fraction
class Only(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) == ("fractions", "Fraction"): return Fraction
        raise pickle.UnpicklingError("the pickle asks for %s.%s, which is not let in" % (module, name))
def load(n):
    with open(os.path.join(sys.argv[1], n + ".pickle"), "rb") as f: return Only(f).load()["numbers"]
A = load("d3-jmom-46"); B = load("d3-jmom-47"); T = load("d3-boxi-3"); rho = Fraction(6, 10000)
def look(X, Y, what):
    n = over = over2 = 0; far = Fraction(0)
    for k in sorted(X):
        for la, lb in zip(X[k], Y[k]):
            for x, y in zip(la, lb): d = abs(y - x); n += 1; over += (d > rho); over2 += (d > 2 * rho); far = max(far, d)
    print("%s: %d numbers; moved by more than 0.0006: %d; by more than 0.0012: %d; the furthest: %.9f (= %.4f times 0.0006)" % (what, n, over, over2, float(far), float(far / rho)))
look(A, B, "from the seventh step's numbers to the eighth's (all 75 classes)")
look(B, T, "from the eighth step's numbers to the theorem's (all 75 classes)")
