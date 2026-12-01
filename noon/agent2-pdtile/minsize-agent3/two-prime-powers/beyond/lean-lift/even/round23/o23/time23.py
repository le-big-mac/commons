"""Role O23.  Timing and a recount: the brief's multiset of twenty-three elements on Z_111546435, counted exactly by
lib19 (a copy of T19's counter by slices, in integers), with the count by the least divisor; and reduced to the
moduli without 5, without 7, without 3 (multisets outside the setting M)."""
import time, lib19
B = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
n = 111546435
assert len(B) == 23
t0 = time.time(); tot, byd = lib19.count(B, n, detail=True); print('picture multiset on Z_%d: %d bad signings; by least divisor: %s; seconds %.1f' % (n, tot, byd, time.time() - t0), flush=True)
assert tot == 947100
for p in (5, 7, 3):
    n2 = n // p; B2 = [b % n2 for b in B]; t0 = time.time(); tot, byd = lib19.count(B2, n2, detail=True)
    print('reduced modulo %d (without the prime %d): %d; by least divisor: %s; seconds %.1f' % (n2, p, tot, byd, time.time() - t0), flush=True)
