"""Role O21.  Timing and a recount: the brief's multiset of twenty-one elements on Z_4849845, counted exactly by
lib19 (a copy of T19's counter by slices, in integers), with the count by the least divisor."""
import time, lib19
B = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
n = 4849845
t0 = time.time(); tot, byd = lib19.count(B, n, detail=True); print('picture multiset on Z_%d: %d bad signings; by least divisor: %s; seconds %.1f' % (n, tot, byd, time.time() - t0))
assert tot == 248462
for p in (5, 7, 3):
    n2 = n // p; B2 = [b % n2 for b in B]; t0 = time.time(); tot, byd = lib19.count(B2, n2, detail=True)
    print('reduced modulo %d (without the prime %d): %d; by least divisor: %s; seconds %.1f' % (n2, p, tot, byd, time.time() - t0))
