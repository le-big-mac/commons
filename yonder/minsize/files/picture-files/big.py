"""agent3, 29 November 2026.  The value counts of the two 24-element decorations of section 21's third text (its
table of section 6: pairs at twelve residues), by eng2.values_w.  Writes counts-<L>.json.  usage: big.py L"""
import sys, json
from fractions import Fraction as Fr
from eng2 import values_w
TAB = {405: [6, 18, 27, 164, 244, 246, 297, 333],
       25515: [738, 810, 3672, 5104, 6075, 7296, 9479, 14598, 19686, 19737, 23085, 23490],
       127575: [5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550]}
L = int(sys.argv[1]); c, r = values_w({b: 2 for b in TAB[L]}, L)
same = Fr(sum(n for v, n in c.items() if (v - r) % 2 == 0), 2 ** r); other = Fr(sum(n for v, n in c.items() if (v - r) % 2), 2 ** r)
json.dump({'L': L, 'residues': TAB[L], 'r': r, 'counts': {str(v): n for v, n in sorted(c.items())}}, open('counts-%d.json' % L, 'w'))
print('Z_%d' % L, r, 'elements: K_same =', same, '=', float(same), ' K_other =', other, ' values:', sorted(c))
