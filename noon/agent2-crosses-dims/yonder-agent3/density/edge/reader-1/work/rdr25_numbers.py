# Reader, twenty-fifth look: the numbers of the look at depth 4 (mine-numbers/), read with an unpickler that lets in nothing
# but fractions.Fraction.  (1) the start: every class of depth 4 against the class of depth 3 that it is read as, in the
# fourteenth's numbers (pickle) and in the fourteenth's full file (my twenty-second folder); (2) the classes of depth 4 by my
# own rule; (3) the corner step: the classes with a label I as they were, the corner numbers within the box; (4) the joint
# step: every number within the box.          usage: python -I -B rdr25_numbers.py MINE-NUMBERS-FOLDER FULL-FILE-OF-DEPTH-3.json
import sys, os, pickle, json, itertools, math
from fractions import Fraction
class Only(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) == ("fractions", "Fraction"): return Fraction
        raise pickle.UnpicklingError("the pickle asks for %s.%s, which is not let in" % (module, name))
def load(n):
    with open(os.path.join(sys.argv[1], n + ".pickle"), "rb") as f: return Only(f).load()
P = {n: load(n) for n in ("d3-boxl-1", "lift4-from-boxl-1", "d4-cbox-1", "d4-box-1")}
for n, p in P.items():
    N = p["numbers"]; ok = all(len(v) == 4 and all(len(l) == 930 for l in v) and all(type(x) is Fraction for l in v for x in l) for v in N.values())
    print("%s: keys %s; D = %s; classes %d; four lists of 930 fractions each: %s; other entries: %s" % (n, sorted(p), p["D"], len(N), ok, {k: (str(v)[:110]) for k, v in p.items() if k not in ("numbers", "wn", "bn", "target", "dual_obj")}))
L4 = P["lift4-from-boxl-1"]["numbers"]; D3 = P["d3-boxl-1"]["numbers"]; I3 = 4; I4 = 5
# (2) the classes of depth 4 by my own rule: the six orders of the axes
def canon(k):
    a_, w = k; return min((p.index(a_), tuple(w[p[i]] for i in range(3))) for p in itertools.permutations(range(3)))
allk = [(a_, w) for a_ in range(3) for w in itertools.product(range(I4 + 1), repeat=3)]; reps = sorted({canon(k) for k in allk}); nI = lambda k: sum(1 for l in k[1] if l == I4)
print("(2) ways and classes at depth 4: %d; up to the orders of the axes: %d; by their number of labels I: %s; the start has exactly the %d: %s" % (len(allk), len(reps), {n: sum(1 for k in reps if nI(k) == n) for n in range(4)}, len(allk), sorted(L4) == sorted(allk)))
# (1) the start against the fourteenth's numbers
down = lambda k: (k[0], tuple(min(l, I3) for l in k[1]))
inp = [k for k in sorted(L4) if down(k) in D3]; same = sum(1 for k in inp if L4[k] == D3[down(k)])
print("(1a) classes of depth 4 whose class of depth 3 is among the %d of the fourteenth's pickle: %d; with its four lists, number for number: %d; of these, classes with a label 4 or the new I (read from a class with the old I): %d" % (len(D3), len(inp), same, sum(1 for k in inp if any(l >= 4 for l in k[1]))))
X = json.load(open(sys.argv[2])); K = X["K"]; assert X["D"] == 3; U = {(a, tuple(w), j): nums for a, w, j, nums in X["U"]}; del X
bad = 0; lists = 0
for k in sorted(L4):
    dk = down(k)
    for j in range(4):
        lists += 1; u = U[(dk[0], dk[1], j)]; l = L4[k][j]
        if any(x.numerator * K != v * x.denominator for x, v in zip(l, u)): bad += 1
print("(1b) against the fourteenth's full file (K of %d digits): %d lists of the start; not the file's list of the class of depth 3 that it is read as, divided by K: %d; different numbers in the start: %d" % (len(str(K)), lists, bad, len({x for k in L4 for l in L4[k] for x in l})))
del U
# (3), (4) the two steps against the start
def step(nm, rho, what):
    S = P[nm]["numbers"]; keys = sorted(S); print("%s: %d classes; the %d least of their kind by my rule: %s" % (nm, len(keys), len(reps), keys == reps))
    for part, ks in (("classes with a label I", [k for k in keys if nI(k)]), ("corner classes", [k for k in keys if not nI(k)])):
        n = moved = over = 0; far = Fraction(0); den = 0
        for k in ks:
            for la, lb in zip(L4[k], S[k]):
                for x, y in zip(la, lb):
                    d = abs(y - x); n += 1; moved += (d != 0); over += (d > rho); far = max(far, d); den = max(den, y.denominator.bit_length() - 1 if y.denominator & (y.denominator - 1) == 0 else 10 ** 6)
        print("    %s: %d, numbers %d; moved from the start: %d; further than the box's size %.9f: %d; the furthest: %.9f (= %.4f of the size); denominators: %s" % (part, len(ks), n, moved, float(rho), over, float(far), float(far / rho), ("powers of two up to 2^%d" % den) if den < 10 ** 6 else "not all powers of two"))
print("(3) the corner step, its box 0.0012 * 0.85^4:"); step("d4-cbox-1", Fraction(12, 10000) * Fraction(85, 100) ** 4, "corner")
print("(4) the joint step, its box 0.0006 * 0.85^2:"); step("d4-box-1", Fraction(6, 10000) * Fraction(85, 100) ** 2, "joint")
