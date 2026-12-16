# Reader, eighteenth look: the tenth addendum's file read as a file of depth 3.
#  (1) my own check of the lifted file: its eight coefficients against my record of the tenth's file (depth 2);
#  (2) the lifted file's lists against the tenth's own file: U'(a, w', j) = U(a, pi(w'), j), pi sending the labels
#      D + 1 and the new I to the old I and leaving the others;
#  (3) the theorem's file against the lifted file: which lists are the same.
# usage: python -I -B rdr18_lift.py LIFTED.json TENTH.json THEOREM.json
import sys, os, json, gc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__))
D, K, U, T, T0, poly = L.check(sys.argv[1]); I3 = D + 1
J2 = json.load(open(os.path.join(here, "rdr11-boxfull-2-corner-6.poly.json")))
mine = {("".join(map(str, k))): Fr(v, K) for k, v in poly.items()}; tenth = {k: Fr(*[int(x) for x in v.split("/")]) for k, v in J2["coefficients"].items()}
print("(1) the lifted file: D = %d, (M) holds, %d values T, %d values T0; its eight coefficients by my check are those of my record of the tenth's file (depth %d), fraction for fraction: %s; the constant %.12f; K the same: %s" % (D, len(T), len(T0), J2["D"], mine == tenth, float(mine[""]), str(K) == J2["K"]))
X = json.load(open(sys.argv[2])); D2, K2 = X["D"], X["K"]; I2 = D2 + 1; U2 = {(a, tuple(w), j): nums for a, w, j, nums in X["U"]}; del X; gc.collect()
assert D2 + 1 == D and K2 == K
pi = lambda w: tuple(min(l, I2) for l in w)
bad = [k for k in U if U[k] != U2[(k[0], pi(k[1]), k[2])]]
moved = sum(1 for k in U if pi(k[1]) != k[1])
print("(2) the tenth's own file: D = %d, %d lists; of the lifted file's %d lists, those that are not the tenth's list of the class that the sentence names: %d (lists whose class has a label 3 or the new I, and so is read from another class of the tenth's: %d)" % (D2, len(U2), len(U), len(bad), moved))
del U2; gc.collect()
Y = json.load(open(sys.argv[3])); assert Y["D"] == D and Y["K"] == K; U3 = {(a, tuple(w), j): nums for a, w, j, nums in Y["U"]}; del Y; gc.collect()
withI = [k for k in U3 if I3 in k[1]]; corner = [k for k in U3 if I3 not in k[1]]
dI = sum(1 for k in withI if U3[k] != U[k]); dC = sum(1 for k in corner if U3[k] != U[k]); nums = sum(sum(1 for x, y in zip(U3[k], U[k]) if x != y) for k in corner)
print("(3) the theorem's file against the lifted file: lists of classes with a label I: %d (%d ways and classes), differing: %d; lists of corner classes: %d (%d ways and classes), differing: %d (numbers that differ in them: %d of %d)" % (len(withI), len(withI) // 4, dI, len(corner), len(corner) // 4, dC, nums, 930 * len(corner)))
