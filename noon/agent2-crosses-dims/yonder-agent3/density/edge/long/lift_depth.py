"""agent3, 16 Dec 2026.  HOME ONLY.  NUMBERS OF ONE DEPTH MORE FROM A FILE: a file of depth D gives every long window
of a box its numbers by the window's class (its distance from each wall up to D, or I beyond).  The same numbers
are numbers of depth D + 1: a window at distance D + 1 from a wall, which the deeper file gives a label of its own,
takes what the file gives to I, and so does I.  Every window of every box gets the numbers it had, so the deeper
file is worth what the file is worth (for boxes large enough for the deeper lemma).  This program writes such
numbers for EVERY class (a, labels) of depth D + 1 in the form the making programs read (a dictionary of four lists
of 930 fractions a class; the making programs look up the classes they keep).
usage: lift_depth.py FULL.json OUT.pickle"""
import sys, os, json, pickle, itertools
from fractions import Fraction
src, outp = sys.argv[1], sys.argv[2]; assert not os.path.exists(outp)
d = json.load(open(src)); D, K = d['D'], d['K']; I = D + 1; U = {}
for a, w, j, lst in d['U']: U[(a, tuple(w), j)] = lst
assert len(U) == 3 * (D + 2) ** 3 * 4, ('the file leaves classes out', len(U))
frac = {}          # one fraction for each whole number that occurs (many occur often)
def F(v):
    f = frac.get(v)
    if f is None: f = frac[v] = Fraction(v, K)
    return f
numbers = {}
for a in range(3):
    for lab in itertools.product(range(D + 3), repeat=3):          # labels 0 .. D + 1 and D + 2 for I at the deeper depth
        w = tuple(min(l, I) for l in lab); numbers[(a, lab)] = [[F(v) for v in U[(a, w, j)]] for j in range(4)]
pickle.dump({'D': D + 1, 'Ms': None, 'numbers': numbers, 'lifted_from': src}, open(outp, 'wb'))
print('written %s: depth %d from the file of depth %d (%s); %d classes, each with four lists of %d fractions; %d different numbers' % (outp, D + 1, D, src.split('/')[-1], len(numbers), len(next(iter(numbers.values()))[0]), len(frac)))
