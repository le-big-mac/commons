"""R884: a check of one sentence of the leads: in another row a signing of S' can be bad at 3^j0 * e'' with e'' prime to 15.
The multiset is the one my climb met for the classes (12,4,4) on Z_525 with |S'| = 144; (4,4,4,4,4) modulo 5."""
import numpy as np
from pieces import pieces
B = [0, 0, 54, 54, 109, 109, 177, 177, 213, 213, 288, 288, 300, 300, 326, 326, 347, 347, 451, 451]; n = 525
p, s = pieces(B, n, want_sets=True)
S = s['S']; bs = s['bs']
print('pieces', p)
for d in sorted(bs):
    if d % 3 == 0: print('   signings of S\' bad at %d: %d' % (d, 2 * int((S & bs[d]).sum())))
only = S.copy()
for d in bs:
    if d % 3 == 0 and d % 5 == 0: only &= ~bs[d]
print('signings of S\' bad at no d with 3 | d and 5 | d (so only at 3 * e\'\', e\'\' prime to 15): %d' % (2 * int(only.sum())))
