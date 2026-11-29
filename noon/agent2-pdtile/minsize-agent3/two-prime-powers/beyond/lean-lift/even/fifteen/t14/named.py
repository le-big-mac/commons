"""T14.  The named multisets: bad signings by count14.count and by eng.values (two programs of the brief), and the pieces of the
proof of the row (10,2,2) by t14lib.analyse: N', II outside F_0 and N' (420 + S), III outside F_0 and N'."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from count14 import count
from t14lib import analyse, live_levels
NAMED = [('the multiset of the brief', 135, [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110]),
         ('E1, found by the search (seven pairs)', 135, [19, 19, 28, 28, 51, 51, 56, 56, 112, 112, 115, 115, 118, 118]),
         ('E1b, found by the search (not all pairs)', 135, [10, 10, 25, 40, 73, 73, 82, 82, 99, 99, 104, 104, 106, 121]),
         ('E2, the record of the second search, which started from E1 spread to Z_945', 945, [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]),
         ('the best met for the 3-split (6,4,4)', 315, [1, 28, 35, 93, 123, 129, 144, 152, 188, 199, 222, 225, 226, 314]),
         ('the best met for the 3-split (6,6,2)', 135, [5, 33, 42, 46, 46, 59, 61, 78, 96, 103, 103, 114, 115, 132])]
for name, n, B in NAMED:
    c = count(B, n); vals, r = eng.values(B, n); a = analyse(B, n)
    print('%s: %s on Z_%d: count14.count %d, eng.values %d, t14lib %d: %s' % (name, B, n, c, vals.get(0, 0), a['total'], 'EQUAL' if c == vals.get(0, 0) == a['total'] else 'DIFFERENT'))
    print('   3-split %s at level %s; beyond F_0: %d; N\' %d; II outside F_0 and N\': %d; III outside F_0 and N\': %d; II outside F_0: %d; III outside F_0: %d' % (a['split'], a['j0'], a['beyond'], a['Np'], a['IIx'], a['IIIx'], a['II'], a['III']))
    print('   live levels of 5: %s; of 7: %s' % (live_levels(B, n, 5), live_levels(B, n, 7)))
