# rcheck2.py -- the built multisets with |III°| = 65928 counted a second time by the AUTHOR's counter (pieces1284.py, read only;
# it shares no routine with rcount.py), so that the number does not rest on my program alone.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24e/r1284')
import pieces1284 as P
import rcount

X = [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252]
Y = [0, 0, 0, 0, 165, 165, 330, 330]
n = 1215
for c in (11, 5):
    B = [3 * x for x in X] + [3 * y + 1 for y in Y] + [c] * 4
    items = {}
    for b in B:
        items[b] = items.get(b, 0) + 1
    res = P.pieces(sorted(items.items()), n)
    R = rcount.pieces(n, B)
    print("Z_%d, %s" % (n, sorted(items.items())))
    print("   the author's counter: " + P.line(res))
    print("   my counter:           " + rcount.line(R))
    same = (res['total'], res['E'], res['Sp'], res['SX'], res['SY'], res['SZD'], res['IIIo'], res['Np']) == (R['total'], R['E'], R['Sp'], R['S_X'], R['S_Y'], R['S_ZD'], R['IIIo'], R['Np'])
    print("   the two counts: %s" % ("EQUAL" if same else "DIFFER"))
