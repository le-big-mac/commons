"""agent3, 15 Dec 2026.  HOME ONLY.  Numbers B + BETA (B - A) from two files of numbers A and B (the classes and the
lists as in B), written as fractions with the denominator 2^40.  The box steps keep going the same way (four numbers
in five move in the direction of the step before), so a box laid round a point further along the last step may hold
a better point than a box round the last point itself; the box step is exact inside any box, wherever its middle is,
and with BETA at most 1 the box still holds the last point (if the two boxes have one size).  APPROXIMATE numbers.
usage: extrap.py A.pickle B.pickle BETA OUT.pickle"""
import sys, os, pickle
from fractions import Fraction
a = pickle.load(open(sys.argv[1], 'rb')); b = pickle.load(open(sys.argv[2], 'rb')); beta = Fraction(sys.argv[3]); outp = sys.argv[4]; assert not os.path.exists(outp) and a['D'] == b['D'] and sorted(a['numbers']) == sorted(b['numbers'])
S = 1 << 40; numbers = {}; big = Fraction(0)
for k in sorted(b['numbers']):
    numbers[k] = []
    for la, lb in zip(a['numbers'][k], b['numbers'][k]):
        row = [Fraction(int(round((y + beta * (y - x)) * S)), S) for x, y in zip(la, lb)]; numbers[k].append(row); big = max(big, max(abs(y - x) for x, y in zip(la, lb)))
pickle.dump({'D': b['D'], 'Ms': b['Ms'], 'Bs': b.get('Bs'), 'numbers': numbers, 'approximate': True, 'after': '%s + %s (%s - %s)' % (sys.argv[2], sys.argv[3], sys.argv[2], sys.argv[1])}, open(outp, 'wb'))
print('written %s: %s + %s (%s - %s); the largest move from the first file to the second: %.6f' % (outp, sys.argv[2], sys.argv[3], sys.argv[2], sys.argv[1], float(big)))
