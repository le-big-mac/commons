"""R886: the row's best multiset on Z_14175 lifted to Z_155925 = Z_(81*25*7*11) with the eleven pairs in the eleven classes modulo 11:
pieces with every clause asserted (lib886), and a second count (lib20.count)."""
import time
import lib886, lib20, gen886
P = [3, 1325, 1701, 5645, 6729, 10630, 11502, 12880, 13285, 13375, 14015]
Q = [gen886.crt([(b, 14175), (i, 11)]) for i, b in enumerate(P)]; n = 14175 * 11; B = sorted(Q + Q)
t0 = time.time(); r = lib886.analyse(B, n); print('pairs at %s on Z_%d' % (sorted(Q), n)); print('   ' + lib886.line(r)); print('   every clause asserted; %.0f s' % (time.time() - t0), flush=True)
t0 = time.time(); tot, det = lib20.count(B, n, detail=True)
print('   second program (lib20.count): %d bad signings; by least divisor: %s; %s; %.0f s' % (tot, det, 'EQUAL to the first count' if tot == r['bad'] else 'DIFFERENT', time.time() - t0), flush=True)
assert tot == r['bad']
