"""agent3, 16 Dec 2026.  HOME ONLY.  THIRD FORM (extrap_c.py), for the corner box steps: a list of numbers that is the
SAME in A and in B (the classes with a label I, which the corner steps keep as they are, exact) is copied from B
untouched, so it stays exact; extrap_b.py would have rounded it to a multiple of 2^-40, and the faces' and the
sides' terms of the file would no longer be exactly nought.  The other lists as in extrap_b.py:
numbers B + clip(BETA (B - A)), no number laid further than CLIP from B's, rounded to multiples of 2^-40.
usage: extrap_c.py A.pickle B.pickle BETA OUT.pickle CLIP"""
import sys, os, pickle
from fractions import Fraction
a = pickle.load(open(sys.argv[1], 'rb')); b = pickle.load(open(sys.argv[2], 'rb')); beta = Fraction(sys.argv[3]); outp = sys.argv[4]; CLIP = Fraction(sys.argv[5]); assert CLIP > 0; assert not os.path.exists(outp) and a['D'] == b['D'] and sorted(a['numbers']) == sorted(b['numbers'])
S = 1 << 40; numbers = {}; big = Fraction(0); same = 0; moved = 0
for k in sorted(b['numbers']):
    numbers[k] = []
    for la, lb in zip(a['numbers'][k], b['numbers'][k]):
        if la == lb: numbers[k].append(lb); same += 1; continue
        row = [Fraction(int(round((y + max(-CLIP, min(CLIP, beta * (y - x)))) * S)), S) for x, y in zip(la, lb)]; numbers[k].append(row); moved += 1; big = max(big, max(abs(y - x) for x, y in zip(la, lb)))
pickle.dump({'D': b['D'], 'Ms': b['Ms'], 'numbers': numbers, 'approximate': True, 'after': '%s + clip(%s (%s - %s), %s)' % (sys.argv[2], sys.argv[3], sys.argv[2], sys.argv[1], sys.argv[5])}, open(outp, 'wb'))
print('written %s: %s + clip(%s (%s - %s), %s); lists copied untouched (the same in both): %d; lists laid ahead: %d; the largest move from the first file to the second: %.6f' % (outp, sys.argv[2], sys.argv[3], sys.argv[2], sys.argv[1], sys.argv[5], same, moved, float(big)))
