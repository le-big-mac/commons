"""Plan for twenty-four elements: the best multiset known with first split (16,4,4) (the coordinator's, Z_8505), its
pieces and its S' by least divisor, exactly (lib24.py).
usage: row1644.py"""
import lib24
P = [978, 3165, 3189, 3402, 3646, 3646, 3648, 5112, 5850, 8021, 8021, 8319]
res, parts = lib24.pieces(P, 8505, label='(16,4,4): ')
B = [x for x in P for _ in (0, 1)]
for name, idx in (('the class of sixteen', parts[0]), ('a class of four', parts[1]), ('the other class of four', parts[2])):
    els = [P[i] for i in idx]
    print('   %s: pairs at %s; modulo 5: %s; modulo 7: %s' % (name, els, [x % 5 for x in els], [x % 7 for x in els]))
