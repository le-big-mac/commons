"""R884, ADDED AFTER THE REPORT (the referee's E5; the multisets are the referee's, this count is mine): two multisets of OTHER rows on
Z_14175 = Z_(81*25*7), counted by pieces.py (fast20.bad_sets) and again by lib20.count; ASSERTED equal to each other and to the
referee's numbers."""
import lib20
from pieces import pieces
n = 14175
M = [('first split (10,6,4)', [656, 656, 777, 777, 1061, 1061, 7321, 7321, 7503, 7503, 7779, 7779, 8100, 8100, 9076, 9076, 9327, 9327, 9616, 9616], 218728),
     ('first split (8,6,6)', [1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877], 218824)]
for name, B, want in M:
    p = pieces(B, n)
    c2, det = lib20.count(B, n, detail=True)
    print('%s on Z_%d %s: classes mod 5 %s, mod 25 %s, mod 7 %s' % (name, n, B, lib20.classes(B, 5), lib20.classes(B, 25), lib20.classes(B, 7)))
    print('   pieces (fast20): split %s at level %s; E %d, S\' %d, III outside F_0 %d, N\' %d; bad outside F_0 %d; in all %d' % (sorted(p['split'], reverse=True), p['j0'], p['E'], p['S'], p['III'], p['Np'], p['bad'], p['total']))
    print('   second count (lib20.count): %d; by least divisor %s' % (c2, det))
    assert p['total'] == c2 == want and p['bad'] == p['E'] + p['S'] + p['III'] + p['Np'], (name, p, c2)
    print('   EQUAL (asserted): %d bad signings, %d below 219190; the four pieces are disjoint (their sum is the count outside F_0)' % (c2, 219190 - c2))
