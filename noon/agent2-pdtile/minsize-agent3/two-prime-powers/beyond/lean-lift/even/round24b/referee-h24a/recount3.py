# Second look: (1) the Gram counter against the cyclotomic counter, set by set, at every divisor, on four multisets
# (moduli with 25, 125, 49 and five primes); (2) referee h24b's multisets of the case without a pure signing on
# Z_85085 and Z_1616615, counted with the Gram counter; every expected value ASSERTED.
import time
import numpy as np
import refcount as rc, refcount2, gramcount as gc

def divs(n):
    out = set(); k = 1
    while k * k <= n:
        if n % k == 0:
            out.add(k); out.add(n // k)
        k += 1
    return sorted(out)

checks = [
 (1925, [73, 103, 253, 310, 380, 393, 648, 668, 713, 730, 740, 810, 1165, 1208, 1218, 1295, 1300, 1325, 1343, 1413, 1513, 1683, 1695, 1763]),
 (875, [155] * 9 + [870, 500, 235, 390, 456, 716, 311, 221, 201, 447, 322, 13, 763, 769, 644]),
 (1225, [0, 49, 98, 147, 196, 245, 294, 7, 7, 56, 105, 350, 351, 351, 400, 401, 26, 26, 75, 75, 124, 125, 174, 1175]),
 (5005, [0, 0, 0, 0, 0, 0, 0, 0, 420, 710, 1710, 1716, 1925, 1995, 2135, 2485, 2715, 2717, 3080, 3710, 3715, 3718, 4715, 4719]),
]
for n, B in checks:
    nz = 0
    for d in divs(n):
        if d > 1:
            x, tx = refcount2.bad_at2(B, d, want_total=True)
            y, ty = gc.bad_at_gram(B, d, want_total=True)
            assert tx == ty and np.array_equal(x, y), (n, d, tx, ty, len(x), len(y))
            nz += len(x) > 0
    print('Z_%d: the two counters give the same sets at every divisor above 1 (%d divisors, %d of them with a bad signing outside sum 0)' % (n, len(divs(n)) - 1, nz), flush=True)

def nprime(B, n):
    sets = []; per = {}
    for d in divs(n):
        if d > 1:
            x = gc.bad_at_gram(B, d)
            if len(x):
                sets.append(x); per[d] = len(x)
    return len(rc.union(*sets)), per

for n, want, B in [
 (35, 12870, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 5, 8, 10, 20, 22, 25, 29, 30]),
 (385, 13794, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 20, 22, 35, 70, 95, 99, 170, 175, 176, 210, 245, 250, 253, 325]),
 (5005, 14046, [0, 0, 0, 0, 0, 0, 0, 0, 420, 710, 1710, 1716, 1925, 1995, 2135, 2485, 2715, 2717, 3080, 3710, 3715, 3718, 4715, 4719]),
 (85085, 14066, [0, 0, 0, 0, 9720, 9724, 12145, 17010, 25025, 26735, 26741, 26950, 28105, 43750, 43755, 43758, 50050, 60060, 60770, 70490, 75075, 77560, 77790, 77792]),
 (1616615, 14072, [0, 0, 50050, 230940, 247730, 510510, 537460, 554260, 554265, 554268, 585585, 623700, 692825, 877585, 877591, 1106105, 1131130, 1166165, 1200910, 1200914, 1293285, 1431850, 1524235, 1524237]),
]:
    t = time.time()
    N, per = nprime(B, n)
    print('Z_%d: |N\'| = %d (expected %d); signings outside sum 0 by divisor: %s; bad at 5 outside sum 0: %d; %.0f s' % (n, N, want, per, per.get(5, 0), time.time() - t), flush=True)
    assert N == want and per.get(5, 0) == 0
print('recount3: every expected value asserted')
