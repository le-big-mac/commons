# Reader, eighteenth look: the author's numbers at the start and at the end (mine-numbers/), read with an unpickler
# that lets in nothing but fractions.Fraction; the classes with a label I held against each other number by number;
# the classes counted; the end's numbers held against the smaller form of the theorem's file.
# usage: python -I -B rdr18_numbers.py START.pickle END.pickle SMALL.json
import sys, pickle, json, itertools, io
from fractions import Fraction
class Only(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) == ("fractions", "Fraction"): return Fraction
        raise pickle.UnpicklingError("the pickle asks for %s.%s, which is not let in" % (module, name))
def load(p):
    with open(p, "rb") as f: return Only(f).load()
a = load(sys.argv[1]); b = load(sys.argv[2])
print("start: keys %s; D = %s; classes %d.  end: keys %s; D = %s; classes %d" % (sorted(a), a["D"], len(a["numbers"]), sorted(b), b["D"], len(b["numbers"])))
D = b["D"]; I = D + 1; A, B = a["numbers"], b["numbers"]
assert all(len(v) == 4 and all(len(l) == 930 for l in v) and all(type(x) is Fraction for l in v for x in l) for v in B.values())
# the classes up to the cube's symmetries, by my own rule: the six orders of the axes (a mirror moves no label)
def canon(k):
    a_, w = k; return min((p.index(a_), tuple(w[p[i]] for i in range(3))) for p in itertools.permutations(range(3)))
allk = [(a_, w) for a_ in range(3) for w in itertools.product(range(I + 1), repeat=3)]; reps = sorted({canon(k) for k in allk})
nI = lambda k: sum(1 for l in k[1] if l == I)
print("ways and classes at depth %d: %d; up to the orders of the axes: %d; by their number of labels I: %s; corner classes with a label %d: %d, without: %d" % (D, len(allk), len(reps), {n: sum(1 for k in reps if nI(k) == n) for n in range(4)}, D, sum(1 for k in reps if nI(k) == 0 and D in k[1]), sum(1 for k in reps if nI(k) == 0 and D not in k[1])))
print("the end's classes are exactly the %d least of their kind by my rule: %s; the start has every one of them: %s" % (len(reps), sorted(B) == reps, all(k in A for k in B)))
withI = [k for k in sorted(B) if nI(k) > 0]; corner = [k for k in sorted(B) if nI(k) == 0]
dI = [(k, sum(1 for j in range(4) for x, y in zip(A[k][j], B[k][j]) if x != y)) for k in withI]
print("classes with a label I: %d; numbers in them: %d; that differ between the start and the end: %d (classes with a difference: %d)" % (len(withI), 4 * 930 * len(withI), sum(n for k, n in dI), sum(1 for k, n in dI if n)))
dC = [(k, sum(1 for j in range(4) for x, y in zip(A[k][j], B[k][j]) if x != y), max(abs(x - y) for j in range(4) for x, y in zip(A[k][j], B[k][j]))) for k in corner]
print("corner classes: %d; numbers in them: %d; that differ: %d; the largest move of a number from the start to the end: %.6f; the least of the classes' largest moves: %.6f" % (len(corner), 4 * 930 * len(corner), sum(n for k, n, m in dC), float(max(m for k, n, m in dC)), float(min(m for k, n, m in dC))))
S40 = 1 << 40; print("every corner number of the end is a multiple of 2^-40: %s; every number of the start's corner classes is: %s" % (all((x * S40).denominator == 1 for k in corner for l in B[k] for x in l), all((x * S40).denominator == 1 for k in corner for l in A[k] for x in l)))
S = json.load(open(sys.argv[3])); sm = {(c[0], tuple(c[1])): c[2] for c in S["classes"]}
same = sorted(sm) == sorted(B) and all(Fraction(sm[k][j][p]) == B[k][j][p] for k in B for j in range(4) for p in range(930))
print("the smaller form of the theorem's file: D = %s, %d classes; its numbers are the end's numbers, class by class and number by number: %s" % (S["D"], len(sm), same))
