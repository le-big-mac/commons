# Reader, fourteenth look: the numbers of a small file (the smaller form of a file of numbers for long windows:
# [way, labels, four lists of 930 fractions as texts] for each class up to the cube's symmetries) written in the
# form that the author's making programs read as a start ("numbers": {(way, labels): four lists of 930 fractions}).
# For a small test of the floor program at depth 1, where the whole programme's value is known.
# usage: python -I -B rdr14_seed.py SMALL.json OUT.pickle
import sys, json, pickle, os
from fractions import Fraction
S = json.load(open(sys.argv[1])); assert not os.path.exists(sys.argv[2])
numbers = {(a, tuple(lab)): [[Fraction(s) for s in lst] for lst in lists] for a, lab, lists in S["classes"]}
assert len(numbers) == len(S["classes"]) and all(len(v) == 4 and all(len(l) == 930 for l in v) for v in numbers.values())
pickle.dump({"D": S["D"], "numbers": numbers, "from": os.path.basename(sys.argv[1])}, open(sys.argv[2], "wb"))
print("written %s: D = %d, %d classes: %s" % (sys.argv[2], S["D"], len(numbers), sorted(numbers)[:4]))
